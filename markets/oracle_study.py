#!/usr/bin/env python3
"""ORACLE + POINT-OF-CONTROL STUDY (read-only, practice, fees in). Kylar 2026-12-15: learn to read the trend and scalp the 15-minute rounds, using what the free "oracle" chart tools show:
  ORACLE   spot price vs the round's target (strike), time left, and recent volatility -> chance the round ends UP: P = Phi((spot - strike) / (sigma * sqrt(seconds left))).
           If P is well above what Kalshi asks for YES (or 1-P above the NO ask), Kalshi is 'lagging'. We buy that side at the real ask and either hold to the end or SCALP (sell when the bid is +5c / +10c / +20% higher).
  POC      point of control = the price level where the most dollars traded in the last 15 or 60 minutes (volume profile; volume = merged exchange tape when recorded, else Coinbase flow).
           Signals: price stretched above POC (bet back down) or below (bet back up) = 'revert'; and the same signal followed = 'follow'; where POC sits against the target.
  COMBO    oracle edge and POC revert agreeing.
Moments: 12, 10, 8, 6, 4, 2.5 and 1.5 minutes left. One buy per round-moment at the real Kalshi ask. Quotes come from the order book (fresh every ~1 s); the old stored 'k' quote is up to 45 s stale and made the first run look far too good. Per-day extracts are cached in ~/market-data/oracle-cache so re-runs are fast.
    python3 oracle_study.py [days=14]      env ORACLE_BUDGET=seconds time box (run again to continue)"""
import glob, json, math, os, random, sys, time
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tape_study import _rows, day_ok
from hypothesis import fee
from wallet_curve import outcomes
D = os.environ.get("MARKET_DIR", os.path.join(os.path.expanduser("~"), "market-data"))
CPS = (720, 600, 480, 360, 240, 150, 90)

def phi(x): return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

def poc(win, px):
    b = max(5.0, px * 0.0004); h = {}
    for _, p, v in win: k = round(p / b); h[k] = h.get(k, 0.0) + v
    return max(h, key=h.get) * b if h else None

def extract(pth, cut):
    pxh = deque(); vol = deque(); state = {}; out = []; live = []
    for r in _rows(pth):
        t = r.get("t"); k = r.get("k") or {}; tk = k.get("ticker")
        if not t or t < cut or not tk or r.get("left") is None or not r.get("px"): continue
        px = float(r["px"]); left = r["left"]
        pxh.append((t, px))
        while pxh and t - pxh[0][0] > 330: pxh.popleft()
        v = 0.0
        for ex, a in (r.get("tape") or {}).items(): v += (a[0] or 0) + (a[1] or 0)
        if not v: fl = r.get("flow") or {}; v = (fl.get("buy_usd") or 0) + (fl.get("sell_usd") or 0)
        vol.append((t, px, v or 1.0))
        while vol and t - vol[0][0] > 3600: vol.popleft()
        try:                                              # FRESH quote from the order book (updates every ~1 s); the stored 'k' quote only changes every ~30 s
            ob = r.get("ob") or {}; yb = [float(p) for p, _ in (ob.get("yes_dollars") or [])]; nb = [float(p) for p, _ in (ob.get("no_dollars") or [])]
            ub = max(yb); ua = 1.0 - max(nb)
        except Exception: continue
        if ua < ub - 0.001: continue
        for m in live:                                    # path after each moment, for the scalp exits
            if m["tk"] == tk and left <= m["lastleft"] - 5 and left >= 8: m["path"].append((left, ub, ua)); m["lastleft"] = left
        st = state.setdefault(tk, set())
        for cp in CPS:
            if cp in st or left > cp or left < cp - 20: continue
            st.add(cp)
            try: strike = float(k["floor_strike"])
            except Exception: continue
            if not (0.02 < ua < 0.99 and 0.01 < ub < 0.98) or len(pxh) < 40: continue
            ps = list(pxh); sq = sum((ps[i + 1][1] - ps[i][1]) ** 2 for i in range(len(ps) - 1)); dt = ps[-1][0] - ps[0][0]
            if dt < 60 or sq <= 0: continue
            sig = math.sqrt(sq / dt)                      # dollars per sqrt(second)
            p15 = poc([w for w in vol if t - w[0] <= 900], px); p60 = poc(list(vol), px)
            m = {"tk": tk, "cp": cp, "t": t, "px": px, "strike": strike, "sig": sig, "ua": ua, "ub": ub, "p15": p15, "p60": p60, "left": left, "lastleft": left, "path": []}
            out.append(m); live.append(m)
        live = [m for m in live if m["tk"] == tk or m["lastleft"] > left]
        live = [m for m in live if m["lastleft"] > 8]
    for m in out: m.pop("lastleft", None)
    return out

def feats(m):
    d = m["px"] - m["strike"]; z = d / (m["sig"] * math.sqrt(max(m["left"], 1)))
    p = phi(max(-8, min(8, z))); f = {"p_up": p, "oracle_yes": p - m["ua"], "oracle_no": (1 - p) - (1 - m["ub"])}
    for nm, pc in (("poc15", m["p15"]), ("poc60", m["p60"])):
        if pc: f[nm + "_z"] = (m["px"] - pc) / (m["sig"] * math.sqrt(300.0)); f[nm + "_vs_strike"] = (pc - m["strike"]) / (m["sig"] * math.sqrt(max(m["left"], 1)))
    return f

DELAY = float(os.environ.get("ORACLE_DELAY", "0"))      # seconds between seeing the signal and getting filled (tests whether the 'edge' is just a stale Kalshi quote)

def settle(side, m, rs, exit_rule):
    """profit per contract (dollars) buying side at the ask; exit_rule None = hold, ('c', x) = sell when bid >= ask + x, ('p', x) = +x fraction"""
    cost = m["ua"] if side == "UP" else 1.0 - m["ub"]
    path = m["path"]
    if DELAY:
        nxt = [q for q in m["path"] if q[0] <= m["left"] - DELAY]
        if not nxt: return None
        cost = nxt[0][2] if side == "UP" else 1.0 - nxt[0][1]; path = nxt[1:]
    if cost < 0.03 or cost > 0.97: return None
    if exit_rule:
        kind, x = exit_rule; tgt = cost + x if kind == "c" else cost * (1 + x)
        for left, ub, ua in path:
            bid = ub if side == "UP" else 1.0 - ua
            if bid >= tgt: return bid - fee(bid) - cost - fee(cost), cost, 1.0
    w = 1.0 if rs == side else 0.0
    return w - cost - fee(cost), cost, w

def main():
    days = float(sys.argv[1]) if len(sys.argv) > 1 else 14
    budget = float(os.environ.get("ORACLE_BUDGET", "0")); t_start = time.time(); skipped = 0
    cut = time.time() - days * 86400; res = outcomes()
    cdir = os.path.join(D, "oracle-cache2"); os.makedirs(cdir, exist_ok=True); ms = []
    for pth in sorted(glob.glob(os.path.join(D, "ticks-*.jsonl*"))):
        if not day_ok(pth, cut): continue
        day = os.path.basename(pth).split("-")[1][:8]; cf = os.path.join(cdir, day + ".json"); rows = None
        if os.path.exists(cf) and time.strftime("%Y%m%d") != day:
            try: rows = json.load(open(cf))
            except Exception: rows = None
        if rows is None and budget and time.time() - t_start > budget: skipped += 1; continue
        if rows is None:
            rows = extract(pth, cut)
            if time.strftime("%Y%m%d") != day:
                try: json.dump(rows, open(cf, "w"))
                except OSError: pass
        ms += [m for m in rows if m["tk"] in res]; print("  read %s: %d moments" % (day, len(ms)), file=sys.stderr, flush=True)
    if skipped: print("PARTIAL RUN: %d days not read yet (time budget). Run again; finished days are cached." % skipped)
    ms.sort(key=lambda m: m["t"]); half = len(ms) // 2
    print("ORACLE + POC STUDY: %d round-moments from %d rounds, last %g days (practice, fees in)." % (len(ms), len({m["tk"] for m in ms}), days))
    F = [feats(m) for m in ms]
    def rules():
        for thr in (0.03, 0.06, 0.10, 0.15):
            yield "oracle>%.2f" % thr, lambda f, m, thr=thr: "UP" if f["oracle_yes"] > thr and f["oracle_yes"] >= f["oracle_no"] else "DOWN" if f["oracle_no"] > thr else None
        for w in ("poc15", "poc60"):
            for thr in (0.5, 1.0, 2.0):
                yield "%s revert z>%.1f" % (w, thr), lambda f, m, w=w, thr=thr: (("DOWN" if f[w + "_z"] > 0 else "UP") if abs(f.get(w + "_z", 0)) > thr else None)
                yield "%s follow z>%.1f" % (w, thr), lambda f, m, w=w, thr=thr: (("UP" if f[w + "_z"] > 0 else "DOWN") if abs(f.get(w + "_z", 0)) > thr else None)
            yield "%s above/below target" % w, lambda f, m, w=w: (("UP" if f[w + "_vs_strike"] > 0 else "DOWN") if w + "_vs_strike" in f and abs(f[w + "_vs_strike"]) > 0.5 else None)
        for thr in (0.03, 0.06):
            yield "oracle>%.2f + poc15 revert agree" % thr, lambda f, m, thr=thr: (lambda s, r: s if s and s == r else None)(("UP" if f["oracle_yes"] > thr and f["oracle_yes"] >= f["oracle_no"] else "DOWN" if f["oracle_no"] > thr else None), (("DOWN" if f["poc15_z"] > 0 else "UP") if abs(f.get("poc15_z", 0)) > 0.5 else None))
    exits = [("hold", None), ("scalp +5c", ("c", 0.05)), ("scalp +10c", ("c", 0.10)), ("scalp +20%", ("p", 0.20))]
    mean = lambda z: sum(z) / len(z) if z else 0.0
    print("\nEdge = profit per contract (dollars) after ask + fees. 1st/2nd half = first and second half of the period. FLIP = the same rule on the other side, held.")
    print("  %-34s %-10s %-5s %6s %6s %7s %8s %8s %8s %8s" % ("rule", "exit", "left", "n", "win%", "avg px", "edge", "1st", "2nd", "FLIP"))
    found = []; allr = []
    for rn, fn in rules():
        for cpset in ((720, 600), (480, 360), (240, 150, 90), CPS):
            for en, ex in exits:
                z = []; zf = []
                for i, (m, f) in enumerate(zip(ms, F)):
                    if m["cp"] not in cpset: continue
                    s = fn(f, m)
                    if not s: continue
                    x = settle(s, m, res[m["tk"]], ex)
                    if x: z.append((i, x))
                    if en == "hold":
                        o = settle("DOWN" if s == "UP" else "UP", m, res[m["tk"]], None)
                        if o: zf.append(o[0])
                if len(z) < 120: continue
                e = [x[1][0] for x in z]; a = [x[1][0] for x in z if x[0] < half]; b = [x[1][0] for x in z if x[0] >= half]
                w = 100.0 * mean([x[1][2] for x in z])
                row = (mean(e), rn, en, "/".join(str(c // 60) if c >= 150 else "1.5" if c == 90 else "2.5" for c in cpset), len(e), w, mean([x[1][1] for x in z]), mean(a), mean(b), mean(zf) if zf else float("nan"))
                allr.append(row)
                if mean(e) > 0 and mean(a) > 0 and mean(b) > 0 and len(a) >= 60 and len(b) >= 60: found.append(row)
    for r in sorted(allr, key=lambda r: -r[0])[:30]:
        print("  %-34s %-10s %-5s %6d %5.1f%% %7.2f %+8.3f %+8.3f %+8.3f %+8.3f" % (r[1], r[2], r[3], r[4], r[5], r[6], r[0], r[7], r[8], r[9]))
    print("\n%d rules/exits/time-groups tested. CANDIDATES (edge > 0 overall AND both halves, 120+ moments): %d" % (len(allr), len(found)))
    for r in sorted(found, reverse=True)[:15]: print("  %-34s %-10s left %-8s n %d edge %+.3f halves %+.3f / %+.3f" % (r[1], r[2], r[3], r[4], r[0], r[7], r[8]))
    rng = random.Random(5); hits = 0; tries = 8
    for _ in range(tries):
        sh = F[:]; rng.shuffle(sh); fnd = 0
        for rn, fn in rules():
            if not (rn.startswith("oracle>0.06") or rn.startswith("poc15 revert z>1")): continue
            for en, ex in exits[:2]:
                z = []
                for i, (m, f) in enumerate(zip(ms, sh)):
                    s = fn(f, m)
                    if s:
                        x = settle(s, m, res[m["tk"]], ex)
                        if x: z.append((i, x[0]))
                if len(z) >= 120:
                    a = [v for i, v in z if i < half]; b = [v for i, v in z if i >= half]
                    if mean([v for _, v in z]) > 0 and mean(a) > 0 and mean(b) > 0: fnd += 1
        hits += fnd
    print("SHUFFLE CHECK (features shuffled between rounds, 4 rule/exit combos x %d runs): %.2f 'candidates' per run by luck." % (tries, hits / float(tries)))
    pm = [(f["p_up"], res[m["tk"]] == "UP", m["ua"]) for m, f in zip(ms, F) if m["cp"] in (240, 150)]
    if pm:
        print("\nCALIBRATION at 4 and 2.5 minutes left: oracle chance vs how often UP really won, and what Kalshi's YES ask implied")
        for lo, hi in ((0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, .9), (.9, 1.01)):
            g = [x for x in pm if lo <= x[0] < hi]
            if g: print("  oracle %.0f-%.0f%%: n %d, UP won %.1f%%, oracle said %.1f%%, Kalshi ask %.1f%%" % (100 * lo, 100 * min(hi, 1), len(g), 100 * mean([1.0 if x[1] else 0.0 for x in g]), 100 * mean([x[0] for x in g]), 100 * mean([x[2] for x in g])))

if __name__ == "__main__":
    main()
