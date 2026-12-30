"""Quantum equities collector — tracks cross-market speculative quantum regime."""
import json, os, sys, time, urllib.request

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/quantum-equity.lock'
OUT = f'{BASE}/quantum-equities.jsonl'
SYMS = ['IONQ','RGTI','QBTS','QUBT']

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


def fetch(sym):
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1d&range=1mo'
    d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=15).read())['chart']['result'][0]
    meta = d['meta']
    closes = [x for x in d['indicators']['quote'][0]['close'] if x is not None]
    out = {'px': meta.get('regularMarketPrice'), 'market_time': meta.get('regularMarketTime')}
    if len(closes) >= 2: out['r1d'] = closes[-1] / closes[-2] - 1
    if len(closes) >= 6: out['r5d'] = closes[-1] / closes[-6] - 1
    if len(closes) >= 21: out['r1mo'] = closes[-1] / closes[-21] - 1
    return out


def cycle():
    row = {'ts': int(time.time())}
    for sym in SYMS:
        try: row[sym] = fetch(sym)
        except Exception as e: row[sym] = {'error': repr(e)}
    with open(OUT, 'a') as f: f.write(json.dumps(row) + '\n')
    print('quantum equities', {s: row[s].get('px') for s in SYMS}, flush=True)


def main():
    while True:
        try: cycle()
        except Exception as e: print('quantum equity err', repr(e), flush=True)
        time.sleep(3600)


if __name__ == '__main__':
    main()
