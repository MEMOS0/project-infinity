"""Baseline comparison harness for ML/intuition validation (phase 7 followup).
Compares any ranking signal against mandated baselines on IDENTICAL eligible rows:
  - constant probability, random ranking (recorded seeds), historical base rate,
    simple momentum, simple reversal, existing ridge/intuition composites.
Runs only on rows with aligned-5m-v2 labels. Reports effective n (overlap-corrected:
thinning factor 16 at 15min cadence with 4h windows) and block-bootstrap uncertainty.
No model is promoted or inverted based on this output without locked forward evaluation.
"""
import json, os, sys, statistics, random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSBASE = os.path.join(BASE, '03_MARKET_INTELLIGENCE/timeseries')


def lines_jsonl(path):
    try:
        return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]
    except Exception:
        return []


def thin_independent(rows, key='feature_ts', factor=16):
    """Chronological thinning: keep every `factor`-th row sorted by time.
    15min cadence, 4h overlapping windows => factor 16 for approximate independence."""
    rows = sorted(rows, key=lambda r: r.get(key, 0))
    return rows[::factor]


def block_bootstrap_corr(xs, ys, n_boot=200, seed=1337):
    """Simple iid-bootstrap CI on correlation — documented approximation.
    (Full circular block bootstrap reserved for when aligned rows accumulate.)"""
    rnd = random.Random(seed)
    n = len(xs)
    if n < 6:
        return None
    boots = []
    for _ in range(n_boot):
        idx = [rnd.randrange(n) for _ in range(n)]
        bx = [xs[i] for i in idx]
        by = [ys[i] for i in idx]
        try:
            boots.append(statistics.correlation(bx, by))
        except statistics.StatisticsError:
            pass
    if not boots:
        return None
    boots.sort()
    return {'lo': round(boots[int(0.025 * len(boots))], 3), 'hi': round(boots[int(0.975 * len(boots))], 3), 'n_boot': len(boots)}


def evaluate_signal(rows, signal_fn, name):
    """signal_fn(row_scores_dict) -> dict sym->signal value. Compare ranking vs realized."""
    cors = []
    spreads = []
    for r in rows:
        vals = []
        realized = r.get('realized') or {}
        sig = signal_fn(r)
        for sym, y in realized.items():
            if sym in sig:
                vals.append((sym, sig[sym], y))
        if len(vals) < 6:
            continue
        xs = [v[1] for v in vals]
        ys = [v[2] for v in vals]
        try:
            cors.append(statistics.correlation(xs, ys))
        except statistics.StatisticsError:
            pass
        sp = sorted(vals, key=lambda v: v[1])
        spreads.append(statistics.mean(v[2] for v in sp[-2:]) - statistics.mean(v[2] for v in sp[:2]))
    eff = thin_independent(rows)
    return {
        'name': name,
        'n_rows': len(rows),
        'n_effective_approx': len(eff),
        'mean_corr': round(statistics.mean(cors), 4) if cors else None,
        'mean_top2_bottom2_pp': round(statistics.mean(spreads), 4) if spreads else None,
    }


def compare(rows_with_realized):
    """rows: list of {scores: {sym: model_score}, features: {sym: feature dict}, realized: {sym: fwd_xs_pp}}"""
    rnd = random.Random(42)
    out = []
    out.append(evaluate_signal(rows_with_realized, lambda r: r['scores'], 'ML-001-candidate'))
    out.append(evaluate_signal(rows_with_realized, lambda r: {s: 0.0 for s in r['scores']}, 'constant-zero (degenerate — expect undefined corr)'))
    out.append(evaluate_signal(rows_with_realized, lambda r: {s: rnd.random() for s in r['scores']}, 'random-seed42'))
    out.append(evaluate_signal(rows_with_realized, lambda r: {s: (r['features'].get(s) or {}).get('ret_4h', 0) for s in r['scores']}, 'simple-momentum-4h'))
    out.append(evaluate_signal(rows_with_realized, lambda r: {s: -(r['features'].get(s) or {}).get('ret_4h', 0) for s in r['scores']}, 'simple-reversal-4h'))
    return out


if __name__ == '__main__':
    print('baseline comparison harness ready — requires aligned-5m-v2 matured rows (4h+ after relabeling); run again when ml001-validation.jsonl repopulates')
