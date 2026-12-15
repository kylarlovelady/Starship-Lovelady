#!/usr/bin/env python3
"""HOME VOICE HEALTH CHECK (Kylar 2026-12-15: "the Starship needs to catch these things"). Called every 5 minutes by jarvis_watch.py (cron).
Checks that the voice assistant WORKS, not just that services are 'active': USB mic and speaker cards present and matching run-hub.sh, satellite not spamming mic errors,
no text-to-speech errors, wake word / speech / voice services answering, no wake-up in the last 10 minutes (Kylar's TV is on and nobody talks to Jarvis, so ANY trigger is a false one).
Writes memory/inbox/voice-health.md (Claude reads it) and ~/crew-web/voice-health.json. Never raises, never changes anything."""
import json, os, re, socket, subprocess, time
H = os.path.expanduser("~"); R = os.path.join(H, "starship")

def sh(c, t=15):
    try: return subprocess.run(c, shell=True, capture_output=True, text=True, timeout=t).stdout
    except Exception: return ""

def port(p):
    try:
        s = socket.create_connection(("127.0.0.1", p), 2); s.close(); return True
    except Exception: return False

def run():
    checks = []
    def add(name, ok, detail=""): checks.append({"name": name, "ok": bool(ok), "detail": detail})
    cards = open("/proc/asound/cards").read() if os.path.exists("/proc/asound/cards") else ""
    run_hub = ""
    try: run_hub = open(os.path.join(H, "wyoming-satellite", "run-hub.sh")).read()
    except Exception: pass
    add("microphone card present", "AC44" in cards, "AC-44 USB mic " + ("found" if "AC44" in cards else "NOT FOUND (unplugged or renamed)"))
    m = re.search(r"--snd-command '[^']*-D plughw:(\d+),0", run_hub); spk = re.search(r"^\s*(\d+) \[V3", cards, re.M)
    add("speaker card present", bool(spk), "Pebble speaker " + ("found" if spk else "NOT FOUND (unplugged, off, or renamed)"))
    if m and spk: add("speaker setting matches card", m.group(1) == spk.group(1), "run-hub.sh plays to card %s, the Pebble is card %s" % (m.group(1), spk.group(1)))
    add("mic setting uses the card name", "CARD=AC44" in run_hub, "run-hub.sh mic command: " + ("by name" if "CARD=AC44" in run_hub else "by NUMBER, will break when USB cards renumber"))
    add("satellite service running", sh("systemctl is-active hub-satellite").strip() == "active", sh("systemctl is-active hub-satellite").strip())
    lg = sh("journalctl -u hub-satellite --since '-6 min' --no-pager")
    n_mic = lg.count("Mic service disconnected"); add("mic stream connected", n_mic < 3, "%d 'Mic service disconnected' lines in 6 min" % n_mic)
    tts = [l for l in lg.splitlines() if "type='error'" in l]; add("no speech errors", not tts, (tts[-1][-260:] if tts else "none in 6 min"))
    for nm, pt in (("wake word", 10400), ("speech to text", 10300), ("piper voice", 10200), ("satellite", 10700)): add(nm + " service answering", port(pt), "port %d" % pt)
    try:
        import urllib.request
        h = json.load(urllib.request.urlopen("http://127.0.0.1:8096/health", timeout=3)); add("timer and alarm service (alarmd)", h.get("ok"), "%d timers/alarms saved, speaker %s" % (h.get("items", 0), h.get("speaker")))
    except Exception as e: add("timer and alarm service (alarmd)", False, "not answering on port 8096: %s" % str(e)[:80])
    wl = sh("journalctl -u hub-satellite --since '-10 min' --no-pager | grep -c 'Streaming audio'").strip()
    try: wl = int(wl)
    except ValueError: wl = 0
    add("no wake-ups (TV on, nobody talking)", wl == 0, "%d wake-up(s) in the last 10 minutes: each one is a FALSE trigger to tune" % wl if wl else "quiet")
    bad = [c for c in checks if not c["ok"]]; now = time.time()
    out = {"updated": now, "ok": not bad, "failed": [c["name"] for c in bad], "checks": checks}
    try:
        tmp = os.path.join(H, "crew-web", "voice-health.json.tmp"); json.dump(out, open(tmp, "w")); os.replace(tmp, os.path.join(H, "crew-web", "voice-health.json"))
    except Exception: pass
    md = ["# Home voice health (auto, every 5 minutes)", "", "Updated %s. **%s**" % (time.strftime("%a %d %H:%M"), "ALL OK" if not bad else "PROBLEM: " + "; ".join(out["failed"])), ""]
    md += ["- %s %s: %s" % ("OK  " if c["ok"] else "FAIL", c["name"], c["detail"]) for c in checks]
    try: open(os.path.join(R, "memory", "inbox", "voice-health.md"), "w").write("\n".join(md) + "\n")
    except Exception: pass
    return out

if __name__ == "__main__": print(json.dumps(run()["failed"]))
