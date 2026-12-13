"""Black-box recorder for the market agent. Runs in its own thread, once a second, and never touches trading.
It writes one line per second to ~/market-data/ticks-YYYYMMDD.jsonl so the agent (and Claude) can later see exactly what
Kalshi and Bitcoin were doing around every decision:
  - Kalshi best bid/ask and the size sitting at each, plus the top of the order book on both sides
  - Bitcoin price on Coinbase every second, other exchanges and recent trade flow every few seconds
  - the agent's signal readings and the position it holds at that moment
Every feed can fail on its own: a failed feed just records null and backs off, the rest keeps going."""
import gzip, json, os, shutil, threading, time, urllib.request

SHARED = {}          # filled by the collector each cycle: {"sigs": {...}, "pos": {...}, "mode": "practice"|"live", "ticker": ...}
KEEP_DAYS = 60


def _get(url, timeout=4):
    req = urllib.request.Request(url, headers={"User-Agent": "starship-market-agent/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


class Feed:
    """One data source with its own refresh rate and back-off after failures."""
    def __init__(self, name, every, fn):
        self.name, self.every, self.fn = name, every, fn
        self.next = 0.0
        self.fails = 0
        self.val = None
        self.err = None

    def poll(self, now):
        if now < self.next:
            return
        try:
            self.val = self.fn()
            self.fails = 0
            self.err = None
            self.next = now + self.every
        except Exception as e:
            self.fails += 1
            self.val = None
            self.err = (type(e).__name__ + ": " + str(e))[:140]
            self.next = now + min(300, self.every * (2 ** min(self.fails, 6)))


# ---------- feeds ----------
def f_coinbase():
    return float(_get("https://api.exchange.coinbase.com/products/BTC-USD/ticker")["price"])


def f_kraken():
    d = _get("https://api.kraken.com/0/public/Ticker?pair=XBTUSD")["result"]
    return float(list(d.values())[0]["c"][0])


def f_binanceus():
    return float(_get("https://api.binance.us/api/v3/ticker/price?symbol=BTCUSD")["price"])


def f_flow():
    """Coinbase trades of the last few seconds: dollars bought vs sold and trade count."""
    rows = _get("https://api.exchange.coinbase.com/products/BTC-USD/trades?limit=100")
    now = time.time()
    buy = sell = 0.0
    n = 0
    for r in rows:
        try:
            t = time.mktime(time.strptime(r["time"][:19], "%Y-%m-%dT%H:%M:%S")) - time.timezone
        except Exception:
            continue
        if now - t > 10:
            continue
        usd = float(r["size"]) * float(r["price"])
        n += 1
        if r.get("side") == "buy":      # coinbase reports the taker side of the maker's order, so "buy" here is a sell by the taker
            sell += usd
        else:
            buy += usd
    return {"n": n, "buy_usd": round(buy), "sell_usd": round(sell)}


def f_oi():
    """Open interest on a big futures venue (OKX). Forced liquidations are not public everywhere, so only OI for now."""
    d = _get("https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId=BTC-USD-SWAP")["data"][0]
    return {"oi": float(d["oi"]), "oi_usd": float(d.get("oiUsd") or 0)}


def f_cbbook():
    """Bitcoin order book on Coinbase: dollars waiting to buy vs to sell within 0.1% of the middle. Pressure shows up here before the price moves."""
    d = _get("https://api.exchange.coinbase.com/products/BTC-USD/book?level=2")
    bids = [(float(x[0]), float(x[1])) for x in d["bids"]]
    asks = [(float(x[0]), float(x[1])) for x in d["asks"]]
    mid = (bids[0][0] + asks[0][0]) / 2.0
    b = sum(p * q for p, q in bids if p >= mid * 0.999)
    a = sum(p * q for p, q in asks if p <= mid * 1.001)
    return {"bid_usd": round(b), "ask_usd": round(a)}


def f_funding():
    """OKX perpetual funding rate: how crowded the long or short side is."""
    d = _get("https://www.okx.com/api/v5/public/funding-rate?instId=BTC-USD-SWAP")["data"][0]
    return {"rate": float(d["fundingRate"]), "next": float(d.get("nextFundingRate") or 0)}


def f_liq():
    """Forced liquidations on OKX in the last minute: dollars of longs wiped out vs shorts wiped out. Often the end of a fast move."""
    d = _get("https://www.okx.com/api/v5/public/liquidation-orders?instType=SWAP&uly=BTC-USD&state=filled")["data"]
    now = time.time() * 1000
    lng = sht = 0.0
    for blk in d:
        for x in blk.get("details", []):
            if now - float(x["ts"]) > 60000:
                continue
            usd = float(x["sz"]) * 100.0           # BTC-USD swap: one contract is 100 dollars
            if x.get("posSide") == "long" or (x.get("side") == "sell" and x.get("posSide") in (None, "net", "")):
                lng += usd
            else:
                sht += usd
    return {"long_usd": round(lng), "short_usd": round(sht)}


def f_bybit():
    return float(_get("https://api.bybit.com/v5/market/tickers?category=linear&symbol=BTCUSDT")["result"]["list"][0]["lastPrice"])


# ---------- aggr.trade-style tape (added 2026-12-12) ----------
# aggr.trade merges every exchange's trades into one tape: dollars bought vs sold by market takers (CVD), liquidations, open interest, funding.
# Binance and Bybit block US addresses (probe 2026-12-12), so we merge what the Pi CAN reach: spot (Coinbase flow above, Bitstamp, Bitfinex, Kraken, Binance.US, OKX)
# and perpetuals (OKX USDT, Deribit, Kraken Futures, Hyperliquid). Each feed returns only trades NOT counted before, so the per-second rows add up to a true CVD.

def _tape(name, url, parse, body=None):
    """parse(json) -> list of (trade_id, taker_buy_bool, usd). Returns {"b": buy_usd, "s": sell_usd, "n": new trade count}; the first call only sets the baseline."""
    st = {"seen": set(), "order": [], "init": False}
    def go():
        d = _get(url, 4)
        buy = sell = 0.0; n = 0; fresh = []
        for tid, is_buy, usd in parse(d):
            if tid in st["seen"]:
                continue
            fresh.append(tid)
            if st["init"]:
                n += 1
                if is_buy: buy += usd
                else: sell += usd
        for tid in fresh:
            st["seen"].add(tid); st["order"].append(tid)
        while len(st["order"]) > 3000:
            st["seen"].discard(st["order"].pop(0))
        st["init"] = True
        return {"b": round(buy), "s": round(sell), "n": n}
    return go


def _p_okx_perp(d):
    return [(x["tradeId"], x["side"] == "buy", float(x["sz"]) * 0.01 * float(x["px"])) for x in d["data"]]          # BTC-USDT-SWAP: one contract = 0.01 BTC

def _p_okx_spot(d):
    return [(x["tradeId"], x["side"] == "buy", float(x["sz"]) * float(x["px"])) for x in d["data"]]

def _p_bfx(d):
    return [(x[0], x[2] > 0, abs(x[2]) * x[3]) for x in d]                                                           # amount > 0 = taker bought

def _p_krf(d):
    return [(x["uid"], x["side"] == "buy", float(x["size"]) * float(x["price"])) for x in d["history"]]

def _p_der(d):
    return [(x["trade_id"], x["direction"] == "buy", float(x["amount"])) for x in d["result"]["trades"]]          # BTC-PERPETUAL amount is already in dollars

def _p_bus(d):
    return [(x["a"], not x["m"], float(x["q"]) * float(x["p"])) for x in d]                                          # m = buyer was the maker, so the taker sold

def _p_bst(d):
    return [(x["tid"], x["type"] == "0", float(x["amount"]) * float(x["price"])) for x in d]


def f_liq_usdt():
    """OKX USDT-margined BTC perpetual liquidations in the last minute (the coin-margined ones are in f_liq): dollars of longs vs shorts wiped out."""
    d = _get("https://www.okx.com/api/v5/public/liquidation-orders?instType=SWAP&uly=BTC-USDT&state=filled")["data"]
    now = time.time() * 1000
    lng = sht = 0.0
    for blk in d:
        for x in blk.get("details", []):
            if now - float(x["ts"]) > 60000:
                continue
            usd = float(x["sz"]) * 0.01 * float(x.get("bkPx") or 0)
            if x.get("posSide") == "long" or (x.get("side") == "sell" and x.get("posSide") in (None, "net", "")):
                lng += usd
            else:
                sht += usd
    return {"long_usd": round(lng), "short_usd": round(sht)}


def f_oi2():
    """Open interest (dollars) and funding on the OKX USDT perpetual and on Hyperliquid. Falling OI with a price move = positions closing; rising OI = new leverage."""
    out = {}
    d = _get("https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId=BTC-USDT-SWAP")["data"][0]
    out["okx_usdt_oi"] = round(float(d["oiUsd"]))
    try:
        h = _get_post("https://api.hyperliquid.xyz/info", b'{"type":"metaAndAssetCtxs"}')
        ctx = h[1][0]                                                        # index 0 is BTC
        out["hl_oi"] = round(float(ctx["openInterest"]) * float(ctx["markPx"])); out["hl_fund"] = float(ctx["funding"]); out["hl_prem"] = float(ctx.get("premium") or 0)
    except Exception:
        pass
    return out


def f_lsr():
    """OKX long/short account ratio (5 minute buckets): how crowded retail is on one side."""
    d = _get("https://www.okx.com/api/v5/rubik/stat/contracts/long-short-account-ratio?ccy=BTC&period=5m")["data"]
    return {"lsr": float(d[0][1])}


def _get_post(url, body, timeout=4):
    req = urllib.request.Request(url, data=body, headers={"User-Agent": "starship-market-agent/1.0", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


TAPE = {   # feed name -> (every s, url, parser)
    "t_okxp": (2, "https://www.okx.com/api/v5/market/trades?instId=BTC-USDT-SWAP&limit=100", _p_okx_perp),
    "t_okxs": (2, "https://www.okx.com/api/v5/market/trades?instId=BTC-USDT&limit=100", _p_okx_spot),
    "t_bfx": (3, "https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist?limit=100", _p_bfx),
    "t_krf": (3, "https://futures.kraken.com/derivatives/api/v3/history?symbol=PF_XBTUSD", _p_krf),
    "t_der": (2, "https://www.deribit.com/api/v2/public/get_last_trades_by_instrument?instrument_name=BTC-PERPETUAL&count=100", _p_der),
    "t_bus": (3, "https://api.binance.us/api/v3/aggTrades?symbol=BTCUSDT&limit=500", _p_bus),
    "t_bst": (3, "https://www.bitstamp.net/api/v2/transactions/btcusd/?time=minute", _p_bst),
}


def f_ktrades(get_ticker):
    """Every trade on the open Kalshi market (public tape): price, size and which side was the aggressor. Only trades not seen before are kept.
    This is what lets us replay a resting order and ask whether it would have filled, and what the price did afterwards."""
    seen = set()
    def go():
        tk = get_ticker()
        if not tk:
            raise ValueError("no ticker")
        d = _get("https://api.elections.kalshi.com/trade-api/v2/markets/trades?ticker=%s&limit=100" % tk, 4)
        out = []
        for x in d.get("trades", []):
            tid = x.get("trade_id")
            if tid in seen:
                continue
            seen.add(tid)
            out.append({"id": tid, "ts": x.get("created_time"), "yes": x.get("yes_price_dollars") or x.get("yes_price"), "n": x.get("count_fp") or x.get("count"), "side": x.get("taker_side")})
        if len(seen) > 5000:
            seen.clear()
        return out or None
    return go


def f_kalshi(ticker_fn):
    """Best prices and the top of the order book for the market that is open now."""
    def go():
        d = _get("https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXBTC15M&status=open&limit=3", 4)
        ms = sorted(d.get("markets", []), key=lambda m: m.get("close_time", ""))
        if not ms:
            raise ValueError("no open market")
        m = ms[0]
        out = {k: m.get(k) for k in ("ticker", "close_time", "floor_strike", "yes_bid", "yes_ask", "yes_bid_dollars", "yes_ask_dollars",
                                     "yes_bid_size_fp", "yes_ask_size_fp", "last_price", "last_price_dollars", "volume", "volume_fp", "open_interest")
               if m.get(k) is not None}
        return out
    return go


def f_book(get_ticker):
    def go():
        tk = get_ticker()
        if not tk:
            raise ValueError("no ticker")
        d = _get("https://api.elections.kalshi.com/trade-api/v2/markets/%s/orderbook?depth=5" % tk, 4)
        ob = d.get("orderbook") or d.get("orderbook_fp") or d
        out = {}
        for side in ("yes", "no", "yes_dollars", "no_dollars"):
            v = ob.get(side)
            if v:
                out[side] = v[-5:]          # best prices are last
        if not out:
            raise ValueError("empty book")
        return out
    return go


def f_kstat(get_ticker):
    """STATUS of the current market AND of the one that just ended (kept for 120 s after it leaves the open list), straight from Kalshi's market record:
    status (open/closed/settled), close and expiration times, can_close_early and its condition, prices and result. Lets us see exactly when and why a round stops accepting orders."""
    state = {"cur": None, "prev": None, "prev_t": 0.0}
    KEYS = ("status", "close_time", "expiration_time", "expected_expiration_time", "latest_expiration_time", "can_close_early", "early_close_condition",
            "yes_bid_dollars", "yes_ask_dollars", "no_bid_dollars", "no_ask_dollars", "result", "last_price_dollars", "floor_strike", "volume_fp", "settlement_value_dollars")
    def one(tk):
        m = (_get("https://api.elections.kalshi.com/trade-api/v2/markets/%s" % tk, 3) or {}).get("market") or {}
        o = {k: m.get(k) for k in KEYS if m.get(k) is not None}
        o["tk"] = tk
        return o
    def go():
        tk = get_ticker(); now = time.time(); out = {}
        if tk and tk != state["cur"]:
            if state["cur"]:
                state["prev"], state["prev_t"] = state["cur"], now
            state["cur"] = tk
        if state["cur"]:
            out["cur"] = one(state["cur"])
        if state["prev"] and now - state["prev_t"] < 120:
            try:
                out["prev"] = one(state["prev"])
            except Exception:
                pass
        if not out:
            raise ValueError("no ticker")
        return out
    return go


# ---------- file handling ----------
def _path(d, day):
    return os.path.join(d, "ticks-%s.jsonl" % day)


def tidy(d, today):
    """Compress finished days, delete old ones."""
    try:
        for fn in os.listdir(d):
            if not fn.startswith("ticks-"):
                continue
            full = os.path.join(d, fn)
            day = fn[6:14]
            if fn.endswith(".jsonl") and day != today:
                with open(full, "rb") as src, gzip.open(full + ".gz", "wb") as dst:
                    shutil.copyfileobj(src, dst)
                os.remove(full)
            elif fn.endswith(".gz") and time.time() - os.path.getmtime(full) > KEEP_DAYS * 86400:
                os.remove(full)
    except OSError:
        pass


def build_row(now, feeds, shared):
    kal = feeds["kalshi"].val or {}
    row = {"t": round(now, 1), "px": feeds["coinbase"].val}
    if kal:
        row["k"] = kal
        try:
            from calendar import timegm
            ce = timegm(time.strptime(kal.get("close_time", "")[:19], "%Y-%m-%dT%H:%M:%S"))
            row["left"] = int(ce - now)
        except Exception:
            pass
    if feeds["book"].val:
        row["ob"] = feeds["book"].val
    if feeds.get("kstat") and feeds["kstat"].val:
        row["ks"] = feeds["kstat"].val
    x = {n: feeds[n].val for n in ("kraken", "bybit") if feeds[n].val is not None}
    if x:
        row["x"] = x
    if feeds["flow"].val:
        row["flow"] = feeds["flow"].val
    if feeds["oi"].val:
        row["oi"] = feeds["oi"].val
    if feeds["ktrades"].val:
        row["kt"] = feeds["ktrades"].val
    for n in ("cbbook", "funding", "liq"):
        if feeds[n].val:
            row[n] = feeds[n].val
    for n in ("liq2", "oi2", "lsr"):
        if feeds.get(n) and feeds[n].val:
            row[n] = feeds[n].val
    tp = {k[2:]: v.val for k, v in feeds.items() if k.startswith("t_") and v.val and v.val.get("n")}
    if tp:
        row["tape"] = {k: [v["b"], v["s"], v["n"]] for k, v in tp.items()}     # per exchange: [taker buy $, taker sell $, trades] since the last poll
    sg = shared.get("sigs")
    if sg:
        row["sig"] = sg
    for k in ("pos", "mode", "p_model", "score"):
        if shared.get(k) is not None:
            row[k] = shared[k]
    bad = {n: f.err for n, f in feeds.items() if f.err}
    if bad:
        row["err"] = bad
    return row


def run(d, stop=None):
    os.makedirs(d, exist_ok=True)
    holder = {"ticker": None}
    feeds = {
        "coinbase": Feed("coinbase", 1, f_coinbase),
        "kalshi": Feed("kalshi", 1, None),
        "book": Feed("book", 1, None),
        "kraken": Feed("kraken", 5, f_kraken),
        "bybit": Feed("bybit", 5, f_bybit),
        "ktrades": Feed("ktrades", 2, None),
        "cbbook": Feed("cbbook", 3, f_cbbook),
        "funding": Feed("funding", 60, f_funding),
        "liq": Feed("liq", 5, f_liq),
        "flow": Feed("flow", 3, f_flow),
        "oi": Feed("oi", 30, f_oi),
        "kstat": Feed("kstat", 1, None),
        "liq2": Feed("liq2", 5, f_liq_usdt),
        "oi2": Feed("oi2", 30, f_oi2),
        "lsr": Feed("lsr", 300, f_lsr),
    }
    for _k, (_ev, _u, _pf) in TAPE.items():
        feeds[_k] = Feed(_k, _ev, _tape(_k, _u, _pf))
    feeds["kstat"].fn = f_kstat(lambda: holder["ticker"])
    feeds["kalshi"].fn = f_kalshi(None)
    feeds["book"].fn = f_book(lambda: holder["ticker"])
    feeds["ktrades"].fn = f_ktrades(lambda: holder["ticker"])
    tidy_t = 0
    while not (stop and stop.is_set()):
        t0 = time.time()
        # fetch the slow feeds in worker threads so one slow site cannot stall the second
        ths = [threading.Thread(target=f.poll, args=(t0,), daemon=True) for f in feeds.values() if f.name not in ("book", "ktrades")]
        for th in ths:
            th.start()
        for th in ths:
            th.join(5)
        kv = feeds["kalshi"].val or {}
        holder["ticker"] = kv.get("ticker") or SHARED.get("ticker")
        feeds["book"].poll(t0)
        feeds["ktrades"].poll(t0)
        try:
            row = build_row(t0, feeds, SHARED)
            try:
                import sniper; sniper.hook(row)
            except Exception:
                pass
            day = time.strftime("%Y%m%d", time.localtime(t0))
            with open(_path(d, day), "a") as fh:
                fh.write(json.dumps(row, separators=(",", ":")) + "\n")
            if t0 - tidy_t > 3600:
                tidy_t = t0
                tidy(d, day)
        except Exception:
            pass
        time.sleep(max(0.05, 1.0 - (time.time() - t0)))


def start(d):
    try:
        import sniper; sniper.start()
    except Exception:
        pass
    th = threading.Thread(target=run, args=(d,), daemon=True, name="recorder")
    th.start()
    return th
