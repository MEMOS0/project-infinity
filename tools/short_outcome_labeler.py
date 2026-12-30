"""Short-horizon outcome labeler — accelerates measured learning.
Writes 1h/4h realized outcomes before full 24h labels exist.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

BASE = '03_MARKET_INTELLIGENCE/timeseries'
FEATURES = f'{BASE}/features.jsonl'
OUT = f'{BASE}/feature-short-labels.jsonl'
LOCK_PATH = f'{BASE}/short-outcome-labeler.lock'
SYMS = ['ETH', 'TAO', 'NEAR', 'ZEC', 'ALGO', 'STRK', 'VVV', 'CC', 'SUI', 'SOL', 'PEPE', 'XRP', 'DOGE', 'ADA', 'BCH', 'DOT', 'UNI']

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    _lock.write(b'0')
    _lock.flush()
    _lock.seek(0)
    try:
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        sys.exit(0)
    _lock.seek(0)
    _lock.truncate()
    _lock.write(str(os.getpid()).encode())
    _lock.flush()
except ImportError:
    pass


def load_jsonl(path):
    try:
        return [json.loads(l) for l in open(path) if l.strip()]
    except Exception:
        return []


def done_keys():
    return {(r.get('feature_ts'), r.get('sym')) for r in load_jsonl(OUT)}


def short_returns(sym, ts):
    # aligned pricing v2 (integrity phase-7 fix): entry and window ends use the close of the
    # last COMPLETED 5m candle at or before the target instant. Previously hourly candles were
    # keyed by OPEN time and paired with closes up to an hour misaligned with feature_ts —
    # entry prices were not the price at prediction time and windows were not the intended length.
    try:
        from candle_cache import hist
        ch = hist(sym, '5m', pages=3, max_age_sec=3600)
        cs = [(k / 1000.0, ch[k]) for k in sorted(ch)]  # (ts_seconds, candle) — hist values don't embed ts
    except Exception:
        cs = [(c['ts'] / 1000.0, c) for c in candles(sym, '5m', 100)]
    if not cs:
        return None
    def close_at_or_before(target_s, tol_s=600):
        cands = [(t, c) for (t, c) in cs if (t + 300) <= target_s]
        if not cands:
            return None
        t, c = cands[-1]
        if target_s - (t + 300) > tol_s:
            return None
        return c['c']
    entry = close_at_or_before(ts)
    if entry is None:
        return None
    e1 = close_at_or_before(ts + 3600)
    e4 = close_at_or_before(ts + 4 * 3600)
    if e1 is None or e4 is None:
        return None
    win = [c for (t, c) in cs if ts < (t + 300) <= ts + 4 * 3600]
    if len(win) < 40:
        return None
    return {
        'fwd_1h': e1 / entry - 1,
        'fwd_4h': e4 / entry - 1,
        'max_up_4h': max(x['h'] for x in win) / entry - 1,
        'max_down_4h': min(x['l'] for x in win) / entry - 1,
        'aligned_entry': entry,
        'label_version': 'aligned-5m-v2',
    }

def short_returns_LEGACY_BROKEN(sym, ts):
    cs = [c for c in candles(sym, '1H', 30) if c.get('confirm', 1) == 1]
    before = [c for c in cs if c['ts'] / 1000 <= ts]
    after = [c for c in cs if c['ts'] / 1000 > ts]
    if not before or len(after) < 4:
        return None
    entry = before[-1]['c']
    return {
        'fwd_1h': after[0]['c'] / entry - 1,
        'fwd_4h': after[3]['c'] / entry - 1,
        'max_up_4h': max(x['h'] for x in after[:4]) / entry - 1,
        'max_down_4h': min(x['l'] for x in after[:4]) / entry - 1,
    }


def cycle():
    rows = load_jsonl(FEATURES)
    done = done_keys()
    now = int(time.time())
    out = []
    for row in rows:
        ts = row.get('ts')
        if not ts or now - ts < 4 * 3600 or now - ts > 30 * 3600:
            continue
        btc_fw = short_returns('BTC', ts)
        for sym in SYMS:
            if (ts, sym) in done or sym not in row or not row[sym].get('px'):
                continue
            fw = short_returns(sym, ts)
            if fw:
                out.append({'feature_ts': ts, 'label_ts': now, 'sym': sym, 'features': row[sym], 'btc': {k: row.get(k) for k in ['btc_ret_1h', 'btc_ret_4h', 'btc_ret_24h']}, 'btc_fwd': btc_fw, **fw})
    if out:
        with open(OUT, 'a') as f:
            for r in out:
                f.write(json.dumps(r) + '\n')
    print('short labels written', len(out), flush=True)


if __name__ == '__main__':
    while True:
        try:
            cycle()
        except Exception as e:
            print('short labeler err', repr(e), flush=True)
        time.sleep(1800)
