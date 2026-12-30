"""Funding percentile map — current funding vs own 3-month distribution per symbol.
Quick positioning-extremes read using deep backfill. Run anytime.
"""
import json, sys
from collections import defaultdict

BASE = '03_MARKET_INTELLIGENCE/timeseries'

def main():
    rows = [json.loads(l) for l in open(f'{BASE}/funding-history-deep.jsonl', encoding='utf-8') if l.strip()]
    cur_rows = [json.loads(l) for l in open(f'{BASE}/derivatives.jsonl', encoding='utf-8', errors='replace') if l.strip()]
    cur = cur_rows[-1]
    by = defaultdict(list)
    for r in rows:
        by[r['sym']].append(r['fundingRate'])
    out = []
    for s in sorted(by):
        if s in cur:
            c = cur[s]['funding_bp_per8h'] / 10000
            v = sorted(by[s])
            pct = sum(1 for x in v if x <= c) / len(v) * 100
            out.append((s, round(pct), round(cur[s]['funding_bp_per8h'], 2)))
    print('funding percentiles (sym, pct, bp8h):')
    for s, p, f in sorted(out, key=lambda x: -x[1]):
        print(f'  {s}: p{p} ({f}bp)')

if __name__ == '__main__':
    main()
