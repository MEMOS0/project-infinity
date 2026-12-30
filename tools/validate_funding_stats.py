"""Validate asset-specific funding forward returns with explicit sample/window/significance.
Uses OKX hourly history and funding-rate history. Reports all overlapping events and a non-overlapping daily subset.
"""
import sys, math, statistics, requests
sys.path.insert(0, 'tools')
from scan import get


def hist_candles(sym, bar='1H', pages=4, limit=300):
    out = []
    after = None
    for _ in range(pages):
        url = f'https://www.okx.com/api/v5/market/history-candles?instId={sym}-USDT&bar={bar}&limit={limit}'
        if after:
            url += '&after=' + str(after)
        try:
            d = get(url).get('data', [])
        except Exception:
            break
        if not d:
            break
        out.extend(d)
        after = min(int(x[0]) for x in d)
    rows = {}
    for c in out:
        rows[int(c[0])] = {'o': float(c[1]), 'h': float(c[2]), 'l': float(c[3]), 'c': float(c[4])}
    return rows


def funding_events(sym, limit=100):
    d = requests.get(f'https://www.okx.com/api/v5/public/funding-rate-history?instId={sym}-USDT-SWAP&limit={limit}', timeout=15).json().get('data', [])
    rows = []
    for x in d:
        try:
            rows.append({'ts': int(x['fundingTime']), 'rate_bp': float(x.get('realizedRate') or x['fundingRate']) * 1e4})
        except Exception:
            pass
    return sorted(rows, key=lambda r: r['ts'])


def stats(vals):
    if not vals:
        return {'n': 0}
    mean = sum(vals) / len(vals)
    med = statistics.median(vals)
    win = sum(1 for x in vals if x > 0) / len(vals)
    sd = statistics.stdev(vals) if len(vals) > 1 else 0
    t = mean / (sd / math.sqrt(len(vals))) if sd and len(vals) > 1 else None
    return {'n': len(vals), 'mean_pp': round(mean, 3), 'median_pp': round(med, 3), 'win': round(win, 3), 't': round(t, 2) if t is not None else None}


def candle_close(rows, ts):
    return rows.get(ts, {}).get('c')


def analyze(sym):
    px = hist_candles(sym)
    btc = hist_candles('BTC')
    ev = funding_events(sym)
    rows = []
    H = 3600000
    for e in ev:
        base_ts = e['ts'] - H
        fwd_ts = e['ts'] + 23 * H
        a0 = candle_close(px, base_ts); a1 = candle_close(px, fwd_ts)
        b0 = candle_close(btc, base_ts); b1 = candle_close(btc, fwd_ts)
        if not all(x is not None for x in [a0, a1, b0, b1]):
            continue
        ar = (a1 / a0 - 1) * 100
        br = (b1 / b0 - 1) * 100
        rows.append({'ts': e['ts'], 'rate_bp': e['rate_bp'], 'asset_ret': ar, 'excess_vs_btc': ar - br, 'hour': (e['ts'] // H) % 24})
    return rows


def summarize(rows):
    out = {}
    for label, filt in {
        'negative': lambda r: r['rate_bp'] < 0,
        'extreme_negative': lambda r: r['rate_bp'] < -0.5,
        'positive': lambda r: r['rate_bp'] > 0,
    }.items():
        subset = [r for r in rows if filt(r)]
        daily = [r for r in subset if r['hour'] == 0]
        out[label] = {
            'all_overlapping_excess': stats([r['excess_vs_btc'] for r in subset]),
            'daily_nonoverlap_excess': stats([r['excess_vs_btc'] for r in daily]),
            'all_overlapping_raw': stats([r['asset_ret'] for r in subset]),
        }
    return out


if __name__ == '__main__':
    result = {}
    for sym in sys.argv[1:] or ['SUI', 'ALGO', 'STRK']:
        rows = analyze(sym)
        if rows:
            result[sym] = {
                'window_utc': [rows[0]['ts'], rows[-1]['ts']],
                'events_with_price_overlap': len(rows),
                'summary': summarize(rows),
            }
    print(__import__('json').dumps(result, indent=1))
