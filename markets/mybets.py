"""Cockpit page bets. PRACTICE by default (fake money). REAL orders only when Kylar arms Live money on the page (needs a working Kalshi key).
Actions: buy_up, buy_down, add (more of the side already held), sell_all.
Prices come from the market agent's latest Kalshi quote (market.json). Settles on Kalshi's official result.
State file: ~/market-data/mybets.json. Real orders go through kalshi_trade.Broker (immediate-or-cancel, priced from Kalshi's live book)."""
import json, math, os, threading, time
_LOCK = threading.RLock()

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


def tp_check(st, k):
    """Practice take-profit: sell when the sell price reaches the target."""
    pos = st.get("pos"); q = quote(k) if k else None
    if not pos or not q or not pos.get("tp"):
        return
    mark = q[1] if pos["side"] == "UP" else q[3]
    if mark >= pos["tp"]:
        got = round(pos["n"] * mark - fee(pos["n"], mark), 2)
        st["bal"] = round(st["bal"] + got, 2)
        st["log"].insert(0, {"t": int(time.time()), "a": "TAKE PROFIT", "side": pos["side"], "n": pos["n"], "px": round(mark, 2), "pnl": round(got - pos["cost"], 2)})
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
        out["pos"] = dict(pos, tp=pos.get("tp"), mark=mark, sell_now=sell_now, pnl_now=(round(sell_now - pos["cost"], 2) if sell_now is not None else None))
    return out


def act(path, body, k, get_result):
    with _LOCK:
        return _act(path, body, k, get_result)


def _act(path, body, k, get_result):
    """body: {action, dollars}. k: Kalshi quote dict from market.json. Returns the new view or {"error":..}."""
    st = _load(path)
    settle(st, k, get_result)
    tp_check(st, k)
    a = str(body.get("action") or "")
    if a == "tp":
        pos = st.get("pos")
        if not pos:
            return {"error": "No open bet."}
        c = body.get("cents")
        pos["tp"] = (float(c) / 100.0) if c else None
        _save(path, st)
        return view(st, k)
    if body.get("live"):
        _save(path, st)
        return {"error": "Use the live path."}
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


# ---------------- REAL MONEY (only when armed on the page) ----------------
ARM_MIN = 60


def armed(armpath):
    try:
        with open(armpath) as f:
            a = json.load(f)
        return bool(a.get("on")) and time.time() - a.get("t", 0) < ARM_MIN * 60
    except Exception:
        return False


def arm(armpath, on):
    tmp = armpath + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"on": bool(on), "t": int(time.time())}, f)
    os.replace(tmp, armpath)


def _oid(resp):
    try:
        return resp.get("order_id") or (resp.get("order") or {}).get("order_id")
    except Exception:
        return None


def live_view(st, k, bal, err=None):
    q = quote(k) if k else None
    pos = st.get("pos")
    out = {"live": True, "bal": bal, "log": st["log"][:8], "pos": None, "wins": 0, "losses": 0, "q": ({"up": q[0], "down": q[2]} if q else None)}
    if err:
        out["note"] = err
    if pos and q:
        mark = q[1] if pos["side"] == "UP" else q[3]
        sell_now = round(pos["n"] * mark - fee(pos["n"], mark), 2)
        out["pos"] = dict(pos, mark=mark, sell_now=sell_now, pnl_now=round(sell_now - pos["cost"], 2))
    return out


def act_live(path, body, k, broker, runjson):
    with _LOCK:
        return _act_live(path, body, k, broker, runjson)


def _act_live(path, body, k, broker, runjson):
    """Real orders. Everything here uses Kalshi's own live order book through the broker. Returns the view or {"error"}."""
    if runjson.get("live") and runjson.get("active"):
        return {"error": "The agent has a live session running. End it first."}
    if broker is None:
        return {"error": "Kalshi key is not working yet. Real orders are not possible."}
    st = _load(path.replace("mybets", "mylive"))
    lp = path.replace("mybets", "mylive")
    a = str(body.get("action") or "")
    bal = broker.balance(6)
    tk = (k or {}).get("ticker")
    pos = st.get("pos")
    if pos and tk and pos["ticker"] != tk:            # old round is over: Kalshi has paid out, forget it
        st["pos"] = pos = None
    if pos and tk:                                    # reconcile with Kalshi (a take-profit order may have filled)
        try:
            stt, d = broker.c.positions()
            if stt == 200:
                n = 0
                for mp in d.get("market_positions", []) or []:
                    if mp.get("ticker") == tk:
                        n = abs(int(float(mp.get("position_fp", mp.get("position", 0)) or 0)))
                if n < 1:
                    st["pos"] = pos = None
                elif n != pos["n"]:
                    pos["n"] = n
        except Exception:
            pass
    if a == "state":
        _save(lp, st)
        return live_view(st, k, bal)
    if not tk:
        return {"error": "No Kalshi market right now."}
    close_ep = (k or {}).get("close_ep") or 0
    if a in ("buy_up", "buy_down", "add"):
        side = "UP" if a == "buy_up" else "DOWN" if a == "buy_down" else (pos or {}).get("side")
        if side is None:
            return {"error": "Nothing to add to."}
        if pos and pos["side"] != side:
            return {"error": "Sell your open bet first."}
        if close_ep and close_ep - time.time() < 20:
            return {"error": "Round is about to close."}
        pr = broker.real_price(tk, side)
        if pr is None or not 0.02 <= pr <= 0.98:
            return {"error": "Could not read a good Kalshi price."}
        d = min(MAX_BET_LIVE, max(1.0, float(body.get("dollars") or 10)))
        n = int(d // pr)
        while n > 0 and n * pr + fee(n, pr) > d:
            n -= 1
        if n < 1 or bal is None or n * pr + fee(n, pr) > bal:
            return {"error": "Not enough money in the account for that."}
        ask_up = pr if side == "UP" else 1.0 - pr
        bid_up = 1.0 - pr if side == "DOWN" else pr
        got = broker.trade("buy", tk, side, n, ask_up, bid_up)
        if got < 1:
            return {"error": "Kalshi did not fill it. No money moved."}
        c = round(got * pr + fee(got, pr), 2)
        if pos:
            pos["n"] += got; pos["cost"] = round(pos["cost"] + c, 2)
        else:
            st["pos"] = pos = {"ticker": tk, "side": side, "n": got, "cost": c, "close_ep": close_ep, "oids": []}
        st["log"].insert(0, {"t": int(time.time()), "a": "ADD" if body.get("action") == "add" else "BUY", "side": side, "n": got, "px": round(pr, 2)})
    elif a == "sell_all":
        if not pos:
            return {"error": "No open bet."}
        for oid in pos.get("oids", []):
            try:
                broker.c.cancel(oid, tk)
            except Exception:
                pass
        pos["oids"] = []
        bk = broker.real_book(tk)
        if bk is None:
            return {"error": "Could not read Kalshi's book. Try again."}
        left = pos["n"]
        got = broker.trade("sell", tk, pos["side"], left, bk["ask"], bk["bid"])
        if got < 1:
            return {"error": "Nobody bought it yet. Try again."}
        st["log"].insert(0, {"t": int(time.time()), "a": "SELL", "side": pos["side"], "n": got, "px": round(bk["bid"] if pos["side"] == "UP" else 1.0 - bk["ask"], 2)})
        pos["n"] -= got
        pos["cost"] = round(pos["cost"] * (pos["n"] / (pos["n"] + got)), 2) if pos["n"] else 0
        if pos["n"] <= 0:
            st["pos"] = None
    elif a == "tp":
        if not pos:
            return {"error": "No open bet."}
        for oid in pos.get("oids", []):
            try:
                broker.c.cancel(oid, tk)
            except Exception:
                pass
        pos["oids"] = []
        c = body.get("cents")
        if c:
            p = min(0.99, max(0.02, float(c) / 100.0))
            ks, pr = ("ask", p) if pos["side"] == "UP" else ("bid", round(1.0 - p, 2))
            stt, resp = broker.c.order(tk, ks, pos["n"], pr, tif="good_till_canceled")
            if stt not in (200, 201):
                return {"error": "Kalshi would not take the take-profit order."}
            oid = _oid(resp)
            if oid:
                pos["oids"].append(oid)
            pos["tp"] = p
            st["log"].insert(0, {"t": int(time.time()), "a": "TP SET", "side": pos["side"], "n": pos["n"], "px": round(p, 2)})
        else:
            pos["tp"] = None
    else:
        return {"error": "unknown action"}
    st["log"] = st["log"][:40]
    _save(lp, st)
    return live_view(st, k, broker.balance(0))


MAX_BET_LIVE = 250.0
