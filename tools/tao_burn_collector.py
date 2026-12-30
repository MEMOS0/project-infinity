"""TAO burn collector — parses Swarm public burn tracker every 6h.
Measures realized supply reduction instead of trusting narrative claims.
"""
import json, os, re, sys, time, urllib.request

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/tao-burn.lock'
OUT = f'{BASE}/tao-burn.jsonl'
URL = 'https://www.joinswarm.ai/burns'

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


def clean(x):
    return float(re.sub(r'[^0-9.]', '', x))


def fetch():
    txt = urllib.request.urlopen(urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'ignore')
    block = re.search(r'Block <span class="num">([0-9,]+)</span>', txt)
    total = re.search(r'<p class="bh-n".*?<span class="bh-int">([0-9,]+)</span><span class="bh-dec">(\.[0-9]+)</span>', txt, re.S)
    perday = re.search(r'<dt>Burned a day</dt><dd>([0-9,]+)', txt)
    share = re.search(r'<dt>Of new TAO</dt><dd>([0-9.]+)%</dd>', txt)
    added = re.search(r'Added to supply <b class="num">([0-9,]+)', txt)
    if not all([block, total, perday, share, added]):
        raise ValueError('TAO burn page parse failed')
    return {
        'ts': int(time.time()),
        'block': int(block.group(1).replace(',', '')),
        'total_burned': clean(total.group(1) + total.group(2)),
        'burned_per_day': clean(perday.group(1)),
        'share_new_issuance_pct': float(share.group(1)),
        'net_added_supply_day': clean(added.group(1)),
    }


def fetch_taoburn():
    txt = urllib.request.urlopen(urllib.request.Request('https://taoburn.live/', headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'ignore')
    def num(name):
        m = re.search(r'<span data-v="%s"[^>]*>(.*?)</span>' % re.escape(name), txt, re.S)
        if not m: raise ValueError('missing '+name)
        inner = re.sub(r'<[^>]+>', '', m.group(1))
        return clean(inner)
    bm = re.search(r'block #([0-9,]+)', txt)
    return {
        'ts': int(time.time()), 'source': 'taoburn.live',
        'block': int(bm.group(1).replace(',', '')) if bm else None,
        'total_burned': num('burned'),
        'actual_existence_tao': num('issuance'),
        'burned_today_utc': num('today'),
        'max_supply_after_burn': num('max'),
    }


def cycle():
    try:
        row = fetch_taoburn()
    except Exception:
        row = fetch()
    try:
        last = json.loads(open(OUT).read().strip().splitlines()[-1])
        if last.get('block') == row.get('block') and abs((last.get('total_burned') or 0)-(row.get('total_burned') or 0)) < 0.0001:
            return
    except Exception:
        pass
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('tao burn snapshot', row['block'], row['burned_per_day'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('tao burn err', repr(e), flush=True)
        time.sleep(3600)


if __name__ == '__main__':
    main()
