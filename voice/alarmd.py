#!/usr/bin/env python3
"""ALARMD: timers and alarms for the home Jarvis (Kylar 2026-12-15: "that whole system needs to be bulletproof and reliable").
Runs in its own Docker container (restart unless-stopped, so it survives reboots and crashes) and does NOT depend on the AI brain, the internet or Home Assistant to ring.
 - Saves every timer/alarm to a JSON file the moment it is set, reloads it on start (a timer or alarm set before a restart still rings; an alarm up to 30 minutes late still rings).
 - Rings through the USB speaker with a loud beep pattern until someone says "stop" (or 5 min alarms / 2 min timers).
 - POST /say {"text": "...", "room": "main"} : understands the spoken request, answers {"handled": bool, "reply": "..."}. The Jarvis conversation agent in Home Assistant calls this FIRST, so timers never go through the language model.
 - GET /list, GET /health. Port 8096, localhost only. Rooms: each alarm remembers the room it was set in (satellites come later).
Time zone America/Chicago. No keys, nothing leaves the Pi."""
import json, math, os, re, struct, subprocess, sys, threading, time, wave
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from zoneinfo import ZoneInfo

TZ = ZoneInfo(os.environ.get("TZ_NAME", "America/Chicago"))
DATA = os.environ.get("ALARM_DATA", "/data")
STATE = os.path.join(DATA, "alarms.json")
SPK = os.environ.get("ALARM_SPEAKER", "plughw:CARD=V3,DEV=0")
PORT = int(os.environ.get("ALARM_PORT", "8096"))
LATE_OK = 30 * 60
LOCK = threading.RLock()
ITEMS = []          # {id, kind, due, label, days, hhmm, room, on}
RING = {"item": None, "stop": threading.Event()}
LOG = []
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

def log(*a):
    s = "%s %s" % (datetime.now(TZ).strftime("%m-%d %H:%M:%S"), " ".join(str(x) for x in a)); print(s, flush=True); LOG.append(s); del LOG[:-60]

def now(): return time.time()

def save():
    os.makedirs(DATA, exist_ok=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f: json.dump({"items": ITEMS}, f); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, STATE)

def load():
    global ITEMS
    try: ITEMS = json.load(open(STATE)).get("items", [])
    except Exception: ITEMS = []

# ---------- parsing ----------
ONES = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
        "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19, "a": 1, "an": 1}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fourty": 40, "fifty": 50, "sixty": 60, "ninety": 90, "eighty": 80, "seventy": 70}

def words_to_digits(t):
    """'forty five' -> '45', 'one hundred twenty' -> '120' (enough for clocks and timers)."""
    toks = re.findall(r"[a-z]+|\d+|[:.']|[^\sa-z\d]", t.lower()); out = []; i = 0
    while i < len(toks):
        w = toks[i]
        if w in TENS or (w in ONES and w not in ("a", "an")):
            val = 0; j = i; last = None
            while j < len(toks):
                x = toks[j]
                if x in TENS and last in (None, "hundred"): val += TENS[x]; last = "tens"; j += 1
                elif x in ONES and x not in ("a", "an") and last in (None, "tens", "hundred") and not (last == "tens" and ONES[x] > 9): val += ONES[x]; last = "ones"; j += 1
                elif x == "hundred" and last in ("ones", "tens"): val = (val or 1) * 100; last = "hundred"; j += 1
                elif x == "and" and last == "hundred" and j + 1 < len(toks) and (toks[j + 1] in TENS or toks[j + 1] in ONES): j += 1
                else: break
            out.append(str(val)); i = j
        else: out.append(w); i += 1
    s = " ".join(out); s = re.sub(r"\s*:\s*", ":", s)
    return s

def norm(t):
    t = t.lower().replace("’", "'").replace("-", " ")
    t = re.sub(r"\b(a\.m\.|a m|am)\b", "am", t); t = re.sub(r"\b(p\.m\.|p m|pm)\b", "pm", t)
    t = re.sub(r"[,.?!]", " ", t) if not re.search(r"\d[.:]\d", t) else re.sub(r"[,?!]", " ", t)
    t = re.sub(r"\bo'?clock\b", "oclock", t)
    t = re.sub(r"\b(oh|o) (\d)\b", r"0\2", t)       # "six oh five"
    t = words_to_digits(t)
    t = re.sub(r"\bhalf (an|a) hour\b", "30 minutes", t); t = re.sub(r"\ban hour and a half\b", "90 minutes", t)
    t = re.sub(r"\b(an|a) (hour|minute|second)", r"1 \2", t)
    return re.sub(r"\s+", " ", t).strip()

def parse_duration(t):
    secs = 0; found = False
    for n, u in re.findall(r"(\d+(?:\.\d+)?)\s*(hours?|hrs?|minutes?|mins?|seconds?|secs?)\b", t):
        found = True; n = float(n); secs += n * (3600 if u.startswith("h") else 60 if u.startswith("m") else 1)
    return int(round(secs)) if found else None

def parse_clock(t):
    """-> (hour24 or None-if-ambiguous, minute, ampm_given, hour12) from 'for 5 am', '4:30', '530 pm', '6 oclock', 'noon'"""
    if re.search(r"\bnoon\b", t): return 12, 0, True
    if re.search(r"\bmidnight\b", t): return 0, 0, True
    m = re.search(r"\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)?\b", t.replace("oclock", "").replace("o clock", ""))
    for m in re.finditer(r"\b(\d{1,2})(?::(\d{2})|\s(\d{2}))?\s*(am|pm)?\b", t.replace("oclock", "")):
        h = int(m.group(1)); mi = int(m.group(2) or m.group(3) or 0); ap = m.group(4)
        if h > 23 or mi > 59: continue
        if re.match(r"\d{3,4}$", m.group(0).strip()): continue
        if ap == "pm" and h < 12: h += 12
        if ap == "am" and h == 12: h = 0
        return h, mi, bool(ap)
    m = re.search(r"\b(\d{3,4})\s*(am|pm)\b", t)
    if m:
        v = m.group(1); h, mi = int(v[:-2]), int(v[-2:]); ap = m.group(2)
        if ap == "pm" and h < 12: h += 12
        if ap == "am" and h == 12: h = 0
        return h, mi, True
    return None

def parse_days(t):
    if re.search(r"\bweek ?days?\b|\bmonday (through|to|thru) friday\b|\bwork (days|mornings|week)\b", t): return [0, 1, 2, 3, 4]
    if re.search(r"\bweekends?\b", t): return [5, 6]
    if re.search(r"\bevery ?day\b|\bdaily\b|\bevery (morning|night)\b", t): return [0, 1, 2, 3, 4, 5, 6]
    ds = [i for i, d in enumerate(DAYS) if re.search(r"\b%s?s?\b" % d[:3] + r"[a-z]*", t) and re.search(r"\b%s\b" % d, t)]
    return ds or None

def next_due(hh, mm, days=None, after=None, force_tomorrow=False):
    base = datetime.fromtimestamp(after or now(), TZ)
    for add in range(0, 9):
        d = (base + timedelta(days=add)).replace(hour=hh, minute=mm, second=0, microsecond=0)
        if d.timestamp() <= (after or now()) + 1: continue
        if force_tomorrow and add == 0: continue
        if days is not None and d.weekday() not in days: continue
        return d.timestamp()
    return None

def say_time(ts):
    d = datetime.fromtimestamp(ts, TZ); t = d.strftime("%-I:%M %p").replace(":00 ", " ")
    today = datetime.now(TZ).date(); delta = (d.date() - today).days
    when = "today" if delta == 0 else "tomorrow" if delta == 1 else d.strftime("%A")
    return "%s %s" % (t, when)

def say_dur(s):
    s = int(round(s)); h, r = divmod(s, 3600); m, sec = divmod(r, 60); p = []
    if h: p.append("%d hour%s" % (h, "" if h == 1 else "s"))
    if m: p.append("%d minute%s" % (m, "" if m == 1 else "s"))
    if sec and not h: p.append("%d second%s" % (sec, "" if sec == 1 else "s"))
    return " and ".join(p) if p else "0 seconds"

def say_days(days):
    if days == [0, 1, 2, 3, 4]: return "weekdays"
    if days == [5, 6]: return "weekends"
    if days == list(range(7)): return "every day"
    return ", ".join(DAYS[i].capitalize() for i in days)

def add_item(kind, due, label="", days=None, hhmm=None, room="main"):
    with LOCK:
        iid = max([i["id"] for i in ITEMS] + [0]) + 1
        ITEMS.append({"id": iid, "kind": kind, "due": due, "label": label, "days": days, "hhmm": hhmm, "room": room, "on": True}); save()
    log("added", kind, iid, say_time(due), label, room); return iid

def handle(text, room="main"):
    raw = text; t = norm(text); t = re.sub(r"^(hey |ok |okay )?jarvis\s*", "", t).strip()
    t = re.sub(r"^(can|could|would|will) you (please )?", "", t); t = re.sub(r"^please ", "", t); t = re.sub(r"( please| for me| now)$", "", t)
    ringing = RING["item"] is not None and not RING["stop"].is_set()
    if re.fullmatch(r"(stop|stop it|stop the (alarm|timer|ringing|beeping|noise)|dismiss( it| the alarm)?|silence|quiet|shut up|turn (it|that|the alarm|the timer) off|that's enough|ok stop|okay stop|enough)", t) or re.search(r"\b(stop|silence|dismiss) (the |that |this )?(alarm|timer)s?\b", t) and ringing:
        if ringing: stop_ring(); return True, "Okay, stopped."
        if re.search(r"alarm|timer", t): return handle("cancel " + t.split("stop")[-1], room)
        return False, ""
    m = re.search(r"\bsnooze\b(?: for)? ?(\d+)? ?(minutes?|mins?)?", t)
    if m and (ringing or "snooze" in t):
        mins = int(m.group(1) or 9); stop_ring(); add_item("alarm", now() + mins * 60, "snooze", room=room); return True, "Snoozed for %d minutes." % mins
    if re.search(r"\b(cancel|delete|remove|clear|turn off|get rid of|stop)\b", t) and re.search(r"\b(alarms?|timers?)\b", t):
        kind = "alarm" if "alarm" in t else "timer"
        with LOCK:
            mine = [i for i in ITEMS if i["kind"] == kind and (i["room"] == room or re.search(r"\ball\b|\bevery\b", t))]
            if re.search(r"\b(all|every)\b", t) or len(mine) == 1: gone = mine
            elif not mine: return True, "You don't have any %ss set." % kind
            else:
                n = re.search(r"\b(\d+) (minute|second|hour)", t); c = parse_clock(t) if kind == "alarm" else None
                gone = [i for i in mine if (i["label"] and i["label"] in t) or (n and abs(i["due"] - now() - (parse_duration(t) or 0)) < 90) or (c and i.get("hhmm") == [c[0], c[1]])]
                if not gone: return True, "You have %d %ss. Say cancel all %ss, or cancel the one with its time." % (len(mine), kind, kind)
            for i in gone: ITEMS.remove(i)
            save()
        if RING["item"] and RING["item"].get("kind") == kind: stop_ring()
        if not gone: return True, "Nothing to cancel."
        return True, ("Cancelled all %ss." % kind) if len(gone) > 1 else ("Cancelled the %s." % kind)
    if re.search(r"\b(how (much|long)|time (is )?left|remaining|what timers|any timers|which timers)\b", t) and re.search(r"\btimers?\b|\bleft\b|\bremaining\b", t):
        tm = sorted([i for i in ITEMS if i["kind"] == "timer" and i["room"] == room], key=lambda i: i["due"])
        if not tm: return True, "No timers are running."
        return True, "; ".join("%s left on the %s" % (say_dur(i["due"] - now()), i["label"] + " timer" if i["label"] else "timer") for i in tm) + "."
    if re.search(r"\b(what|which|any|list|do i have|how many)\b.*\balarms?\b|\balarms? (do i have|are set)\b", t):
        al = sorted([i for i in ITEMS if i["kind"] == "alarm" and i.get("label") != "snooze" and i["on"]], key=lambda i: i["due"])
        if not al: return True, "No alarms are set."
        return True, "You have %d: " % len(al) + "; ".join("%s%s%s" % (say_time(i["due"]), (", " + say_days(i["days"])) if i["days"] else "", (" in the " + i["room"] + " room") if i["room"] != "main" else "") for i in al) + "."
    if re.search(r"\b(set|start|make|create|add|put|give me|run)\b.*\btimer\b|\btimer (for|of)\b|\b(\d+ (minutes?|seconds?|hours?)) timer\b", t) or re.fullmatch(r"(a )?timer.*", t):
        d = parse_duration(t)
        if not d: return True, "For how long should the timer be?"
        if d < 1 or d > 86400: return True, "I can set timers from one second to 24 hours."
        lab = ""; lm = re.search(r"\b(?:called|named|for the|for my|for) ([a-z ]{3,20}?)(?: timer)?(?: for \d+.*)?$", t)
        w = re.search(r"\b([a-z]+) timer\b", t)
        if w and w.group(1) not in ("a", "the", "my", "new", "another", "one", "minute", "second", "hour", "minutes", "seconds", "hours", "set", "start", "make") and not w.group(1).isdigit(): lab = w.group(1)
        add_item("timer", now() + d, lab, room=room); return True, "%s set for %s." % ((lab.capitalize() + " timer") if lab else "Timer", say_dur(d))
    if re.search(r"\b(set|make|create|add|wake me|wake us|schedule|put)\b.*\b(alarm|up)\b|\balarm (for|at)\b|\bwake (me|us) up\b|\bwake up (at|call)\b", t):
        c = parse_clock(t); days = parse_days(t)
        if not c: return True, "What time should the alarm be?"
        h, mi, ap = c
        if not ap and h < 12 and not re.search(r"\b(tonight|this evening|afternoon)\b", t):
            if 1 <= h <= 11 and h >= 1: pass            # assume the sooner of am/pm below
        cands = [(h, mi)] if (ap or h >= 12) else [(h, mi), ((h + 12) % 24, mi)]
        tomorrow = bool(re.search(r"\btomorrow\b", t)); best = None
        for hh, mm in cands:
            d = next_due(hh, mm, days, force_tomorrow=tomorrow)
            if d and (best is None or d < best[0]): best = (d, hh, mm)
        if not ap and h < 12 and 3 <= h <= 11 and not re.search(r"\btonight|evening|afternoon|pm\b", t):   # "wake me at 5" means morning
            d = next_due(h, mi, days, force_tomorrow=tomorrow); best = (d, h, mi)
        if not best: return True, "I couldn't work out that time."
        d, hh, mm = best; add_item("alarm", d, "", days, [hh, mm], room)
        return True, "Alarm set for %s%s." % (say_time(d), (", repeating " + say_days(days)) if days else "")
    return False, ""

# ---------- ringing ----------
def make_beep(path):
    sr = 22050; frames = bytearray()
    def tone(f, secs, amp=0.8):
        for n in range(int(sr * secs)):
            env = min(1.0, n / 200.0, (int(sr * secs) - n) / 200.0)
            frames.extend(struct.pack("<h", int(32767 * amp * env * math.sin(2 * math.pi * f * n / sr))))
    def gap(secs): frames.extend(bytes(2 * int(sr * secs)))
    for _ in range(4): tone(1175, 0.14); gap(0.07)
    gap(0.5)
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(bytes(frames)); w.close()

def stop_ring():
    RING["stop"].set(); log("ring stopped")

def ring(item):
    path = os.path.join(DATA, "beep.wav")
    if not os.path.exists(path): make_beep(path)
    RING["item"] = item; RING["stop"].clear(); limit = now() + (300 if item["kind"] == "alarm" else 120); fails = 0; log("RINGING", item["kind"], item["id"])
    while not RING["stop"].is_set() and now() < limit:
        r = subprocess.run(["aplay", "-q", "-D", SPK, path], capture_output=True, text=True)
        if r.returncode != 0:
            fails += 1; log("aplay failed", r.stderr.strip()[:120]); time.sleep(1.0)
            if fails in (3, 10): log("speaker problem: trying default device"); subprocess.run(["aplay", "-q", path], capture_output=True)
        else: fails = 0
    RING["item"] = None; log("ring ended", item["id"])

def loop():
    while True:
        try:
            with LOCK:
                due = [i for i in ITEMS if i["on"] and i["due"] <= now()]
            for it in due:
                with LOCK:
                    if it not in ITEMS: continue
                    late = now() - it["due"]
                    if it["days"] and it["hhmm"]:
                        it["due"] = next_due(it["hhmm"][0], it["hhmm"][1], it["days"], after=now() + 60)
                    else: ITEMS.remove(it)
                    save()
                if late > LATE_OK and it["kind"] == "alarm": log("skipped, too late", it["id"], int(late)); continue
                t = threading.Thread(target=ring, args=(dict(it),), daemon=True); t.start(); t.join()
        except Exception as e: log("loop error", e)
        time.sleep(0.5)

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, o, code=200):
        b = json.dumps(o).encode(); self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/health": return self._send({"ok": True, "items": len(ITEMS), "ringing": RING["item"] is not None, "time": datetime.now(TZ).isoformat(), "speaker": SPK, "log": LOG[-8:]})
        if self.path == "/list": return self._send({"items": ITEMS})
        self._send({"error": "not found"}, 404)
    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length") or 0); d = json.loads(self.rfile.read(n) or b"{}")
            if self.path == "/say":
                ok, reply = handle(d.get("text", ""), d.get("room", "main")); log("say", repr(d.get("text", ""))[:80], "->", ok, reply); return self._send({"handled": ok, "reply": reply})
            if self.path == "/test_ring": threading.Thread(target=ring, args=({"kind": "timer", "id": 0},), daemon=True).start(); return self._send({"ok": True})
            if self.path == "/stop": stop_ring(); return self._send({"ok": True})
        except Exception as e: return self._send({"error": str(e)}, 500)
        self._send({"error": "not found"}, 404)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        DATA = "/tmp/alarmd-test"; STATE = DATA + "/alarms.json"; os.makedirs(DATA, exist_ok=True); ITEMS = []
        for q in sys.argv[2:]: print(repr(q), "->", handle(q))
        sys.exit(0)
    load(); log("alarmd start, %d saved items" % len(ITEMS))
    threading.Thread(target=loop, daemon=True).start()
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
