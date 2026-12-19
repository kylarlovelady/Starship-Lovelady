#!/bin/bash
# QUEUE-OK
# Replay Kylar's multiplier ladder on every recorded round (rough: ticks hold Kalshi's lagging market-list quotes).
cd ~/starship/markets && timeout 280 python3 ladder_backtest.py 2>&1 | tail -15
