#!/bin/bash
# QUEUE-OK
# Ladder backtest again, now reading the compressed older tick files too.
cd ~/starship/markets && timeout 280 python3 ladder_backtest.py 10 2>&1 | tail -15
