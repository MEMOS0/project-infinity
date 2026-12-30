"""NEAR Intents fees/revenue collector — DefiLlama snapshots every 6h.
Tracks value capture rather than headline gross volume.
"""
import json, os, sys, time, urllib.request

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/near-revenue.lock'
OUT = f'{BASE}/near-revenue.jsonl'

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


def llama(dtype):
    url = 'https://api.llama.fi/summary/fees/near-intents?dataType=' + dtype
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read())


def snapshot():
    fees = llama('dailyFees')
    rev = llama('dailyRevenue')
    return {
        'ts': int(time.time()),
        'fees_24h': fees.get('total24h'),
        'fees_7d': fees.get('total7d'),
        'fees_30d': fees.get('total30d'),
        'revenue_24h': rev.get('total24h'),
        'revenue_7d': rev.get('total7d'),
        'revenue_30d': rev.get('total30d'),
        'capture_rate_30d': (rev.get('total30d') or 0) / (fees.get('total30d') or 1),
    }


def cycle():
    row = snapshot()
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('near revenue snapshot', row['revenue_30d'], row['capture_rate_30d'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('near revenue err', repr(e), flush=True)
        time.sleep(6 * 3600)


if __name__ == '__main__':
    main()
