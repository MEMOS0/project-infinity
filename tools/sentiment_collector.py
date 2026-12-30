"""Crypto Fear & Greed collector — Alternative.me snapshot every 6h."""
import json, os, sys, time, urllib.request

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/sentiment.lock'
OUT = f'{BASE}/sentiment.jsonl'
URL = 'https://api.alternative.me/fng/?limit=10'

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    try:
        _lock.write(b'0')
        _lock.flush()
        _lock.seek(0)
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except (PermissionError, OSError):
        sys.exit(0)
    _lock.seek(0)
    _lock.truncate()
    _lock.write(str(os.getpid()).encode())
    _lock.flush()
except ImportError:
    pass


def cycle():
    d = json.loads(urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=15).read())['data']
    row = {
        'ts': int(time.time()),
        'value': int(d[0]['value']),
        'classification': d[0]['value_classification'],
        'source_ts': int(d[0]['timestamp']),
        'prior_5d': [(int(x['timestamp']), int(x['value'])) for x in d[1:6]],
    }
    try:
        last = json.loads(open(OUT).read().strip().splitlines()[-1])
        if last.get('source_ts') == row['source_ts'] and last.get('value') == row['value']:
            return
    except Exception:
        pass
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('sentiment snapshot', row['value'], row['classification'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('sentiment err', repr(e), flush=True)
        time.sleep(6 * 3600)


if __name__ == '__main__':
    main()
