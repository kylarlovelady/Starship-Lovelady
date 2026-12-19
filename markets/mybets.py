"""Kylar's own practice bets from the Cockpit page (fake money, never touches Kalshi orders).
Actions: buy_up, buy_down, add (more of the side already held), sell_all.
Prices come from the market agent's latest Kalshi quote (market.json). Settles on Kalshi's official result.
State file: ~/market-data/mybets.json. Real orders are NOT possible here: live needs a fresh Kalshi key and Kylar's go."""
import json, math, os, time

START = 1000.0
MAX_BET = 250.0


def fee(n, p):
    """Kalshi taker fee, rounded up to the cent: 0.07 * contracts * p * (1-p)."""
    return math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100.0


def _load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return {"bal": START, "pos": None, "log": [], "wins": 0, "losses": 0}


def _save(path, st):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f)
    os.replace(tmp, path)


def quote(k):
    """(up_ask, up_bid, down_ask, down_bid) in dollars, or None."""
    try:
        ya, yb = float(k["yes_ask"]) / 100.0, float(k["yes_bid"]) / 100.0
        return ya, yb, 1.0 - yb, 1.0 - ya
    except Exception:
        return None


def settle(st, k, get_result):
    pos = st.get("pos")
    if not pos:
        return
    now = time.time()
    if now < pos.get("close_ep", 0) + 20:
        return
    res = get_result(pos["ticker"])
    if res is None:
        return
    won = (res == "UP") == (pos["side"] == "UP")
    pay = pos["n"] * 1.0 if won else 0.0
    st["bal"] = round(st["bal"] + pay, 2)
    pnl = round(pay - pos["cost"], 2)
    st["wins" if won else "losses"] = st.get("wins" if won else "losses", 0) + 1
    st["log"].insert(0, {"t": int(now), "a": "SETTLE", "side": pos["side"], "n": pos["n"], "pnl": pnl, "res": res})
    st["log"] = st["log"][:40]
    st["pos"] = None


def view(st, k):
    q = quote(k) if k else None
    pos = st.get("pos")
    out = {"bal": st["bal"], "wins": st.get("wins", 0), "losses": st.get("losses", 0), "log": st["log"][:8], "pos": None, "live": False,
           "q": ({"up": q[0], "down": q[2]} if q else None)}
    if pos:
        mark = None
        if q:
            mark = (q[1] if pos["side"] == "UP" else q[3])
        sell_now = round(pos["n"] * mark - fee(pos["n"], mark), 2) if mark is not None else None
        out["pos"] = dict(pos, mark=mark, sell_now=sell_now, pnl_now=(round(sell_now - pos["cost"], 2) if sell_now is not None else None))
    return out


def act(path, body, k, get_result):
    """body: {action, dollars}. k: Kalshi quote dict from market.json. Returns the new view or {"error":..}."""
    st = _load(path)
    settle(st, k, get_result)
    a = str(body.get("action") or "")
    if body.get("live"):
        _save(path, st)
        return {"error": "Live orders are off. Practice money only until Kylar says go and a new Kalshi key is set."}
    if a == "state":
        _save(path, st)
        return view(st, k)
    q = quote(k) if k else None
    if not q or not k.get("ticker"):
        _save(path, st)
        return {"error": "No Kalshi price right now."}
    close_ep = k.get("close_ep") or 0
    if a in ("buy_up", "buy_down", "add"):
        pos = st.get("pos")
        side = "UP" if a == "buy_up" else "DOWN" if a == "buy_down" else (pos or {}).get("side")
        if side is None:
            return {"error": "Nothing to add to. Buy Up or Down first."}
        if pos and (pos["ticker"] != k["ticker"] or pos["side"] != side):
            return {"error": "Sell your open bet first."}
        if close_ep and close_ep - time.time() < 20:
            return {"error": "Round is about to close. Wait for the next one."}
        px = q[0] if side == "UP" else q[2]
        if not 0.02 <= px <= 0.98:
            return {"error": "Price is too extreme to buy."}
        d = min(MAX_BET, max(1.0, float(body.get("dollars") or 10)))
        n = int(d // px)
        while n > 0 and n * px + fee(n, px) > d:
            n -= 1
        if n < 1 or n * px + fee(n, px) > st["bal"]:
            return {"error": "Not enough practice money for that."}
        cost = round(n * px + fee(n, px), 2)
        st["bal"] = round(st["bal"] - cost, 2)
        if pos:
            pos["n"] += n; pos["cost"] = round(pos["cost"] + cost, 2)
        else:
            st["pos"] = {"ticker": k["ticker"], "side": side, "n": n, "cost": cost, "close_ep": close_ep}
        st["log"].insert(0, {"t": int(time.time()), "a": "ADD" if pos else "BUY", "side": side, "n": n, "px": round(px, 2)})
    elif a == "sell_all":
        pos = st.get("pos")
        if not pos:
            return {"error": "No open bet."}
        bid = q[1] if pos["side"] == "UP" else q[3]
        if bid <= 0.0:
            return {"error": "No buyer right now."}
        got = round(pos["n"] * bid - fee(pos["n"], bid), 2)
        st["bal"] = round(st["bal"] + got, 2)
        st["log"].insert(0, {"t": int(time.time()), "a": "SELL", "side": pos["side"], "n": pos["n"], "px": round(bid, 2), "pnl": round(got - pos["cost"], 2)})
        st["pos"] = None
    else:
        return {"error": "unknown action"}
    st["log"] = st["log"][:40]
    _save(path, st)
    return view(st, k)
