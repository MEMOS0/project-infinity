"""VVV/Venice fundamentals collector — DefiLlama fee/burn series every 6h."""
import json, os, sys, time, urllib.request

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/vvv-fundamentals.lock'
OUT = f'{BASE}/vvv-fundamentals.jsonl'
URL = 'https://api.llama.fi/summary/fees/venice?dataType=dailyFees'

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


def cycle():
    d = json.loads(urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read())
    vals = [v for t, v in d.get('totalDataChart', [])]
    row = {
        'ts': int(time.time()),
        'fees_24h': d.get('total24h'),
        'fees_7d': d.get('total7d'),
        'fees_30d': d.get('total30d'),
        'recent7_vs_prior7_pct': ((sum(vals[-7:]) / sum(vals[-14:-7]) - 1) * 100) if len(vals) >= 14 and sum(vals[-14:-7]) else None,
        'recent30_vs_prior30_pct': ((sum(vals[-30:]) / sum(vals[-60:-30]) - 1) * 100) if len(vals) >= 60 and sum(vals[-60:-30]) else None,
    }
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('vvv fundamentals', row['fees_30d'], row['recent7_vs_prior7_pct'], flush=True)


def main():
    while True:
        try: cycle()
        except Exception as e: print('vvv fundamentals err', repr(e), flush=True)
        time.sleep(6 * 3600)


if __name__ == '__main__':
    main()
