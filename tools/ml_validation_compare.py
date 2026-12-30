"""Compare quarantined vs aligned ML-001 validation — measures how much of the
negative IC was label-misalignment artifact vs genuine model failure. Run when
ml001-validation.jsonl repopulates with aligned-5m-v2 rows."""
import json, statistics, os
BASE = '03_MARKET_INTELLIGENCE/timeseries'
def rows(p):
    try: return [json.loads(l) for l in open(p) if l.strip()]
    except Exception: return []
q = rows(f'{BASE}/ml001-validation.QUARANTINED-misaligned-labels.jsonl')
a = rows(f'{BASE}/ml001-validation.jsonl')
def summ(rs, name):
    if not rs:
        print(name, 'no rows'); return
    corrs = [r['corr'] for r in rs if r.get('corr') is not None]
    spreads = [r['top2_bottom2_pp'] for r in rs if r.get('top2_bottom2_pp') is not None]
    eff = max(1, len(rs) // 16)
    print(f'{name}: rows {len(rs)} (effective ~{eff} after overlap thinning), mean corr {statistics.mean(corrs):+.4f}, mean spread {statistics.mean(spreads):+.3f}pp')
summ(q, 'QUARANTINED-misaligned')
summ(a, 'aligned-5m-v2')
if q and a:
    print('interpretation: if aligned mean corr is materially less negative, part of ML-001 inversion was measurement artifact; if equally negative, model failure confirmed on clean data')
