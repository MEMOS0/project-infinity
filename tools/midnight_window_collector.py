"""Collect BTC 1m closes through the midnight window for P-PUB1 — no reliance on lookback depth."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'midnight-window-dec29.jsonl')

seen = set()
if os.path.exists(OUT):
    for l in open(OUT, encoding='utf-8', errors='replace'):
        try:
            seen.add(json.loads(l)['ts'])
        except Exception:
            pass

import calendar
from datetime import datetime, timezone
end = calendar.timegm(datetime(2026, 12, 30, 2, 30, tzinfo=timezone.utc).timetuple())
while time.time() < end:
    try:
        c = candles('BTC', '1m', 3)
        for x in c:
            if x['ts'] not in seen:
                row = {'ts': x['ts'], 'o': x['o'], 'h': x['h'], 'l': x['l'], 'c': x['c'], 'vol': x.get('vol', 0)}
                with open(OUT, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(row) + '\n')
                seen.add(x['ts'])
    except Exception:
        pass
    time.sleep(55)
