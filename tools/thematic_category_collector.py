import json
import os
import time
from datetime import datetime, timezone

import requests

OUT = '03_MARKET_INTELLIGENCE/timeseries/thematic-categories.jsonl'
CATS = ['quantum-resistant', 'privacy-coins', 'zero-knowledge-zk', 'privacy-infrastructure']


def collect_once():
    rows = []
    for cat in CATS:
        try:
            d = requests.get(
                'https://api.coingecko.com/api/v3/coins/markets',
                params={
                    'vs_currency': 'usd',
                    'category': cat,
                    'order': 'market_cap_desc',
                    'per_page': 30,
                    'page': 1,
                    'price_change_percentage': '1h,24h,7d,30d',
                },
                timeout=25,
            ).json()
            if not isinstance(d, list):
                continue
            for x in d:
                rows.append({
                    'category': cat,
                    'sym': x.get('symbol', '').upper(),
                    'name': x.get('name'),
                    'rank': x.get('market_cap_rank'),
                    'px': x.get('current_price'),
                    'mcap': x.get('market_cap'),
                    'vol': x.get('total_volume'),
                    'r24h': x.get('price_change_percentage_24h_in_currency'),
                    'r7d': x.get('price_change_percentage_7d_in_currency'),
                    'r30d': x.get('price_change_percentage_30d_in_currency'),
                    'vol_mcap': (x.get('total_volume') or 0) / (x.get('market_cap') or 1),
                })
        except Exception:
            pass
    if rows:
        rec = {'ts': datetime.now(timezone.utc).isoformat(), 'rows': rows}
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, 'a') as f:
            f.write(json.dumps(rec) + '\n')
        return rec
    return None


if __name__ == '__main__':
    while True:
        try:
            rec = collect_once()
            print('thematic categories', len(rec['rows']) if rec else 0, flush=True)
        except Exception as e:
            print('thematic category err', repr(e), flush=True)
        time.sleep(3600)
