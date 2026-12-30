"""ZEC shielded-supply collector — parses AtlasZEC public HTML every 6h.
Measures actual privacy-pool adoption instead of relying on narrative.
"""
import json, os, re, sys, time, urllib.request

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/zec-shielded.lock'
OUT = f'{BASE}/zec-shielded.jsonl'
URL = 'https://www.atlaszec.com/shielded.html'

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


def num(s):
    return float(s.replace(',', ''))


def fetch():
    txt = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'ignore')
    m = re.search(r'As of (.*?) \(block ([0-9,]+)\), ([0-9,]+) ZEC \(([0-9.]+)% of all ZEC\).*?Ironwood ([0-9,]+), Sapling ([0-9,]+), Orchard ([0-9,]+), Sprout ([0-9,]+) ZEC\. Change over the last 24 hours: ([+-][0-9,]+) ZEC', txt, re.S)
    if not m:
        raise ValueError('shielded page parse failed')
    return {
        'ts': int(time.time()),
        'obs_date': m.group(1),
        'block': int(m.group(2).replace(',', '')),
        'total_shielded': num(m.group(3)),
        'shielded_pct': float(m.group(4)),
        'ironwood': num(m.group(5)),
        'sapling': num(m.group(6)),
        'orchard': num(m.group(7)),
        'sprout': num(m.group(8)),
        'change_24h': num(m.group(9)),
    }


def cycle():
    row = fetch()
    # avoid duplicate snapshots for same observed block/page state
    try:
        last = json.loads(open(OUT).read().strip().splitlines()[-1])
        if all(last.get(k) == row[k] for k in ['total_shielded', 'ironwood', 'sapling', 'orchard', 'change_24h']):
            return
    except Exception:
        pass
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('zec shielded snapshot', row['total_shielded'], row['change_24h'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('zec shielded err', repr(e), flush=True)
        time.sleep(3600)


if __name__ == '__main__':
    main()
