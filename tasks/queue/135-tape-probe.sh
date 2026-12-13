#!/bin/bash
# QUEUE-OK
# Read-only probe: which public exchange data feeds (the ones aggr.trade aggregates) can the Pi reach, and what do recent trades look like. Writes memory/inbox/tape-probe.md. No keys, no trading.
cd ~/starship/markets || exit 1
OUT=~/starship/memory/inbox/tape-probe.md
{ echo "# Tape probe (queue 135, $(date '+%a %d %H:%M'))"; echo '```'
python3 - <<'PY'
import json, urllib.request, time
T = [
 ("binance futures trades", "https://fapi.binance.com/fapi/v1/aggTrades?symbol=BTCUSDT&limit=5", None),
 ("binance futures OI", "https://fapi.binance.com/fapi/v1/openInterest?symbol=BTCUSDT", None),
 ("binance futures funding", "https://fapi.binance.com/fapi/v1/premiumIndex?symbol=BTCUSDT", None),
 ("binance spot trades", "https://api.binance.com/api/v3/aggTrades?symbol=BTCUSDT&limit=5", None),
 ("binance.us spot trades", "https://api.binance.us/api/v3/aggTrades?symbol=BTCUSDT&limit=5", None),
 ("bybit perp trades", "https://api.bybit.com/v5/market/recent-trade?category=linear&symbol=BTCUSDT&limit=5", None),
 ("bybit spot trades", "https://api.bybit.com/v5/market/recent-trade?category=spot&symbol=BTCUSDT&limit=5", None),
 ("bybit OI", "https://api.bybit.com/v5/market/open-interest?category=linear&symbol=BTCUSDT&intervalTime=5min&limit=2", None),
 ("bybit long/short", "https://api.bybit.com/v5/market/account-ratio?category=linear&symbol=BTCUSDT&period=5min&limit=1", None),
 ("okx perp USDT trades", "https://www.okx.com/api/v5/market/trades?instId=BTC-USDT-SWAP&limit=5", None),
 ("okx spot trades", "https://www.okx.com/api/v5/market/trades?instId=BTC-USDT&limit=5", None),
 ("okx OI USDT swap", "https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId=BTC-USDT-SWAP", None),
 ("okx long/short ratio", "https://www.okx.com/api/v5/rubik/stat/contracts/long-short-account-ratio?ccy=BTC&period=5m", None),
 ("bitfinex trades", "https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist?limit=5", None),
 ("kraken futures trades", "https://futures.kraken.com/derivatives/api/v3/history?symbol=PF_XBTUSD", None),
 ("deribit trades", "https://www.deribit.com/api/v2/public/get_last_trades_by_instrument?instrument_name=BTC-PERPETUAL&count=5", None),
 ("hyperliquid meta", "https://api.hyperliquid.xyz/info", b'{"type":"metaAndAssetCtxs"}'),
 ("coinbase trades", "https://api.exchange.coinbase.com/products/BTC-USD/trades?limit=3", None),
 ("bitstamp trades", "https://www.bitstamp.net/api/v2/transactions/btcusd/?time=minute", None),
]
for name, url, body in T:
    t = time.time()
    try:
        req = urllib.request.Request(url, data=body, headers={"User-Agent": "starship-market-agent/1.0", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=6) as r:
            s = r.read().decode("utf-8", "replace")
        print("OK   %-26s %4.0f ms  %s" % (name, 1000 * (time.time() - t), s[:170].replace("\n", " ")))
    except Exception as e:
        print("FAIL %-26s %s" % (name, str(e)[:110]))
PY
echo '```'; } > "$OUT" 2>&1
echo "wrote $OUT"
