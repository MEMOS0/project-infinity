"""Outcome labeler for unified feature rows.
After enough time passes, labels each feature snapshot with realized forward returns.
This is the measurement layer required for actual learning rather than narrative memory.
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

BASE = '03_MARKET_INTELLIGENCE/timeseries'
FEATURES = f'{BASE}/features.jsonl'
OUT = f'{BASE}/feature-labels.jsonl'
LOCK_PATH = f'{BASE}/outcome-labeler.lock'
SYMS = ['ETH','TAO','NEAR','ZEC','ALGO','STRK','VVV','CC','SUI','SOL']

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


def labeled_keys():
    return {(r.get('feature_ts'), r.get('sym')) for r in load_jsonl(OUT)}


def forward_returns(sym, ts):
    # enough candles for 24h after ts plus small buffer
    cs = candles(sym, '1H', 80)
    before = [c for c in cs if c['ts'] / 1000 <= ts]
    after = [c for c in cs if c['ts'] / 1000 > ts]
    if not before or len(after) < 24:
        return None
    entry = before[-1]['c']
    return {
        'fwd_1h': after[0]['c'] / entry - 1,
        'fwd_4h': after[3]['c'] / entry - 1,
        'fwd_24h': after[23]['c'] / entry - 1,
        'max_up_24h': max(x['h'] for x in after[:24]) / entry - 1,
        'max_down_24h': min(x['l'] for x in after[:24]) / entry - 1,
    }


def cycle():
    rows = load_jsonl(FEATURES)
    done = labeled_keys()
    now = int(time.time())
    out = []
    for row in rows:
        ts = row.get('ts')
        if not ts or now - ts < 24 * 3600:
            continue
        for sym in SYMS:
            if (ts, sym) in done or sym not in row or not row[sym].get('px'):
                continue
            fw = forward_returns(sym, ts)
            if fw:
                out.append({'feature_ts': ts, 'label_ts': now, 'sym': sym, 'features': row[sym], 'btc': {k: row.get(k) for k in ['btc_ret_1h','btc_ret_4h','btc_ret_24h']}, **fw})
    if out:
        with open(OUT, 'a') as f:
            for r in out:
                f.write(json.dumps(r) + '\n')
    print('labels written', len(out), flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('labeler err', repr(e), flush=True)
        time.sleep(1800)


if __name__ == '__main__':
    main()
