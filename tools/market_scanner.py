"""Broad crypto market scanner — snapshots top-volume assets hourly.
Purpose: prevent narrative tunnel vision by continuously measuring where momentum/volume actually is."""
import json, os, sys, time, urllib.request, urllib.parse

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/market-scanner.lock'
OUT = f'{BASE}/market-scanner.jsonl'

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


def fetch(page):
    qs = urllib.parse.urlencode({
        'vs_currency': 'usd', 'order': 'volume_desc', 'per_page': 100, 'page': page,
        'price_change_percentage': '1h,24h,7d'
    })
    url = 'https://api.coingecko.com/api/v3/coins/markets?' + qs
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read())


def cycle():
    rows = []
    for page in [1, 2]:
        try:
            rows.extend(fetch(page))
        except Exception as e:
            print('market scanner page err', page, repr(e), flush=True)
        time.sleep(2)
    slim = []
    for x in rows:
        if x['symbol'].lower() in {'usdt','usdc','usde','dai','fdusd','wbtc','weth','steth'}:
            continue
        slim.append({
            'sym': x['symbol'].upper(), 'name': x['name'], 'rank': x.get('market_cap_rank'),
            'px': x.get('current_price'), 'mcap': x.get('market_cap'), 'vol': x.get('total_volume'),
            'r1h': x.get('price_change_percentage_1h_in_currency'),
            'r24h': x.get('price_change_percentage_24h_in_currency'),
            'r7d': x.get('price_change_percentage_7d_in_currency'),
            'vol_mcap': (x.get('total_volume') or 0) / (x.get('market_cap') or 1),
        })
    row = {'ts': int(time.time()), 'assets': slim}
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    gainers = sorted([x for x in slim if x.get('r24h') is not None], key=lambda x: x['r24h'], reverse=True)[:8]
    print('market scan', len(slim), 'top', [(x['sym'], round(x['r24h'],1)) for x in gainers], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('market scanner err', repr(e), flush=True)
        time.sleep(3600)


if __name__ == '__main__':
    main()
