"""21:00 measurement cluster."""
import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles
now=datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S')
print(now, '=== 21:00 CLUSTER ===')
# STRK h4 vs print close
strk=candles('STRK','1m',2)[-1]['c']
print('STRK h4 official-ish:', round((strk/0.07123-1)*100,2),'% vs print close 0.07123')
# ALGO h1
algo=candles('ALGO','1m',2)[-1]['c']
print('ALGO h1 official-ish:', round((algo/0.11638-1)*100,2),'% vs print close 0.11638')
# BTC context for xs
print('BTC', candles('BTC','1m',2)[-1]['c'])
