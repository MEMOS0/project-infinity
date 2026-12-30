import csv
import json
import os
import time
from datetime import datetime, timezone
from io import StringIO

import requests

OUT = '03_MARKET_INTELLIGENCE/timeseries/zec-etf-flows.jsonl'
URL = 'https://zeczcash.com/etf/zcsh/export.csv'


def collect_once():
    r = requests.get(URL, timeout=20, headers={'User-Agent': 'Mozilla/5.0'})
    r.raise_for_status()
    rows = list(csv.DictReader(StringIO(r.text)))
    if not rows:
        return None
    latest = rows[-1]
    prior = rows[-2] if len(rows) > 1 else {}
    row = {
        'ts': datetime.now(timezone.utc).isoformat(),
        'settlement_date': latest.get('settlement_date'),
        'net_inflow_usd': float(latest.get('net_inflow_usd') or 0),
        'cumulative_net_inflow_usd': float(latest.get('cumulative_net_inflow_usd') or 0),
        'net_assets_usd': float(latest.get('net_assets_usd') or 0),
        'prior_settlement_date': prior.get('settlement_date'),
        'prior_net_inflow_usd': float(prior.get('net_inflow_usd') or 0),
        'rows': len(rows),
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    return row


if __name__ == '__main__':
    while True:
        try:
            row = collect_once()
            print('zec etf', row, flush=True)
        except Exception as e:
            print('zec etf err', repr(e), flush=True)
        time.sleep(3600)
