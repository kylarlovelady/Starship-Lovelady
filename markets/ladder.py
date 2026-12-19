"""Kylar's multiplier LADDER strategy (2026-12-19), practice wallets and backtest.

Rules, as he gave them:
- Kalshi shows a multiplier on each side: 100 / price in cents (50c = 2.00x, 33c = 3.00x, 4c = 26x).
- After a round starts, the first side whose multiplier reaches 2.00x is the side we trade for the whole round.
- Every time that side's multiplier reaches the next whole step (2x, 3x, 4x ...) buy about $1 of it, until only 6 minutes are left.
  If the multiplier jumps past several steps in one move, buy every step it skipped, at the price available now.
- Get out when the money in is doubled. If momentum is strongly ours, do not sell at exactly 2x: a trailing exit holds on.
- Optional break-even cut: once it was clearly in profit and it falls back to the money put in, sell.
Nothing here places real orders. Wallets are practice money.
Prices are in cents. Side UP buys at yes_ask and sells at yes_bid. Side DOWN buys at 100-yes_bid and sells at 100-yes_ask.
"""
import json, math, os, time

START = 1000.0
STEP_USD = 1.0
MAX_LEVEL = 50          # no steps above 50x (2 cents)

VARIANTS = {
    "lad_fix2":      {"mode": "fix", "tp": 2.0, "trail": 0.0, "be_arm": 0.0, "stop_adding": 360},
    "lad_trail20":   {"mode": "trail", "tp": 2.0, "trail": 0.20, "be_arm": 0.0, "stop_adding": 360},
    "lad_trail20_be": {"mode": "trail", "tp": 2.0, "trail": 0.20, "be_arm": 1.5, "stop_adding": 360},
    "lad_trail35_be": {"mode": "trail", "tp": 2.0, "trail": 0.35, "be_arm": 1.5, "stop_adding": 360},
    "lad_hold":      {"mode": "hold", "tp": 0.0, "trail": 0.0, "be_arm": 0.0, "stop_adding": 360},
}


def fee(n, p):
    return math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100.0


def side_prices(side, bid, ask):
    """(buy_ask, sell_bid) in cents for the side."""
    return (ask, bid) if side == "UP" else (100.0 - bid, 100.0 - ask)


def new_wallet():
    return {"bal": START, "rounds": 0, "wins": 0, "losses": 0, "profit": 0.0, "invested": 0.0, "log": [], "r": None}


def _sell_value(n, sell_c):
    p = sell_c / 100.0
    return n * p - fee(n, p)


def step(w, P, t, ticker, close_ep, bid, ask):
    """One quote for one wallet. w: wallet dict (mutated). P: params. Returns list of event strings."""
    ev = []
    if bid is None or ask is None or not ticker:
        return ev
    r = w.get("r")
    if r and r["ticker"] != ticker:                     # a new round started and the old one was never settled by the caller
        return ev
    if r is None:
        if w.get("last_ticker") == ticker:               # already finished this round (sold or settled)
            return ev
        r = w["r"] = {"ticker": ticker, "close_ep": close_ep, "side": None, "n": 0, "cost": 0.0, "last": 1, "peak": 0.0, "steps": [], "open_t": close_ep - 900}
    left = close_ep - t
    if left <= 0 or r.get("sold"):
        return ev
    if r["side"] is None:
        if left > 900 or left <= P["stop_adding"]:
            return ev
        mu, md = 100.0 / max(ask, 0.1), 100.0 / max(100.0 - bid, 0.1)
        if max(mu, md) >= 2.0:
            r["side"] = "UP" if mu >= md else "DOWN"
        else:
            return ev
    buy_c, sell_c = side_prices(r["side"], bid, ask)
    if buy_c <= 0.0 or sell_c is None:
        return ev
    mult = 100.0 / buy_c
    # ladder buys
    if left > P["stop_adding"]:
        top = min(int(mult + 1e-9), MAX_LEVEL)
        while r["last"] < top and buy_c > 0.5:
            lvl = r["last"] + 1
            n = int(STEP_USD * 100.0 / buy_c)
            if n < 1:
                break
            p = buy_c / 100.0
            c = n * p + fee(n, p)
            if c > w["bal"]:
                break
            w["bal"] = round(w["bal"] - c, 4)
            r["n"] += n; r["cost"] += c; r["last"] = lvl
            r["steps"].append([int(t), lvl, round(buy_c, 1), n])
            ev.append("BUY level %dx %d at %.1fc" % (lvl, n, buy_c))
    # exits
    if r["n"] > 0 and r["cost"] > 0 and P["mode"] != "hold":
        val = _sell_value(r["n"], sell_c)
        ratio = val / r["cost"]
        r["peak"] = max(r["peak"], ratio)
        sell = None
        if P["mode"] == "fix" and ratio >= P["tp"]:
            sell = "take profit %.2fx" % ratio
        elif P["mode"] == "trail" and r["peak"] >= P["tp"] and ratio <= r["peak"] * (1 - P["trail"]):
            sell = "trailing exit %.2fx (peak %.2fx)" % (ratio, r["peak"])
        if sell is None and P.get("be_arm") and r["peak"] >= P["be_arm"] and ratio <= 1.0:
            sell = "break-even cut %.2fx (peak %.2fx)" % (ratio, r["peak"])
        if sell:
            w["bal"] = round(w["bal"] + val, 4)
            _finish(w, r, val, sell, t)
            ev.append("SELL " + sell)
    return ev


def _finish(w, r, got, why, t):
    pnl = round(got - r["cost"], 2)
    w["rounds"] += 1
    w["profit"] = round(w["profit"] + pnl, 2)
    w["invested"] = round(w["invested"] + r["cost"], 2)
    w["wins" if pnl > 0 else "losses"] += 1
    w["log"].insert(0, {"t": int(t), "ticker": r["ticker"], "side": r["side"], "levels": r["last"], "n": r["n"], "cost": round(r["cost"], 2), "got": round(got, 2), "pnl": pnl, "why": why})
    w["log"] = w["log"][:60]
    w["last_ticker"] = r["ticker"]
    w["r"] = None


def settle(w, result, t=None):
    """Round is over. result 'UP'/'DOWN'. Pays $1 per contract if the side won."""
    r = w.get("r")
    if not r:
        return
    if r["n"] == 0:
        w["last_ticker"] = r["ticker"]; w["r"] = None
        return
    won = (r["side"] == result)
    got = r["n"] * 1.0 if won else 0.0
    w["bal"] = round(w["bal"] + got, 4)
    _finish(w, r, got, "settled %s (%s)" % (result, "won" if won else "lost"), t or time.time())


def rollover(w):
    """New round began: park the old open position until Kalshi posts its result."""
    r = w.get("r")
    if r:
        if r["n"] == 0:
            w["last_ticker"] = r["ticker"]
        else:
            w.setdefault("pend", []).append(r)
        w["r"] = None


def settle_pending(w, get_result, now):
    keep = []
    for r in w.get("pend", []):
        if now < r["close_ep"] + 20:
            keep.append(r); continue
        res = get_result(r["ticker"])
        if res is None:
            keep.append(r); continue
        w["r"] = r
        settle(w, res, now)
    w["pend"] = keep


def load_state(path):
    try:
        with open(path) as f:
            d = json.load(f)
        for k in VARIANTS:
            d.setdefault(k, new_wallet())
        return d
    except Exception:
        return {k: new_wallet() for k in VARIANTS}


def save_state(path, st):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f)
    os.replace(tmp, path)


def summary(st):
    out = {}
    for k, w in st.items():
        rr = w["rounds"]
        out[k] = {"bal": round(w["bal"], 2), "rounds": rr, "wins": w["wins"], "profit": w["profit"], "invested": w["invested"],
                  "roi": round(100 * w["profit"] / w["invested"], 1) if w["invested"] else None, "open": bool(w.get("r") and w["r"]["n"]),
                  "last": (w["log"][0] if w["log"] else None)}
    return out
