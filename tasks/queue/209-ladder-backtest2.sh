#!/bin/bash
# QUEUE-OK
# Ladder backtest again, now reading the compressed older tick files too.
cd ~/starship/markets && timeout 285 python3 ladder_backtest.py 2>&1 | tail -15
