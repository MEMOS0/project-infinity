"""Derivatives positioning collector — funding/open interest snapshot every 15min.
Stores raw OKX public data so positioning can be measured rather than narrated.
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from scan import get

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/derivatives-collector.lock'
OUT = f'{BASE}/derivatives.jsonl'
SYMS = ['TAO','NEAR','ZEC','ALGO','BTC','ETH','STRK','VVV','CC','SUI','SOL','BIGTIME','PEPE','XRP','DOGE','ADA','BCH','DOT','UNI']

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

_INTERVAL_CACHE = {}

def funding_interval_hours(inst):
    now = time.time()
    cached = _INTERVAL_CACHE.get(inst)
    if cached and now - cached[1] < 21600:
        return cached[0]
    interval = None
    try:
        h = get(f'https://www.okx.com/api/v5/public/funding-rate-history?instId={inst}&limit=2').get('data', [])
        if len(h) >= 2:
            interval = max(1, round((int(h[0]['fundingTime']) - int(h[1]['fundingTime'])) / 3600000))
    except Exception:
        pass
    _INTERVAL_CACHE[inst] = (interval, now)
    return interval


def snapshot():
    row = {'ts': int(time.time())}
    for sym in SYMS:
        inst = f'{sym}-USDT-SWAP'
        try:
            f = get(f'https://www.okx.com/api/v5/public/funding-rate?instId={inst}')['data'][0]
            oi = get(f'https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId={inst}')['data'][0]
            interval_h = funding_interval_hours(inst)
            raw_bp = float(f['fundingRate']) * 10000
            row[sym] = {
                'funding_bp': raw_bp,
                'funding_interval_h': interval_h,
                'funding_bp_per8h': raw_bp * 8 / interval_h if interval_h else None,
                'current_forecast_funding_bp': raw_bp,
                'settled_funding_bp': float(f.get('settFundingRate') or 0) * 10000,
                'premium_bp': float(f.get('premium') or 0) * 10000,
                'next_funding_bp': float(f.get('nextFundingRate') or 0) * 10000,
                'oi_contracts': float(oi.get('oi') or 0),
                'oi_ccy': float(oi.get('oiCcy') or 0),
                'oi_usd': float(oi.get('oiUsd') or 0) if oi.get('oiUsd') else None,
            }
        except Exception as e:
            row[sym] = {'error': repr(e)}
    return row


def cycle():
    row = snapshot()
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('derivatives snapshot', row['ts'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('derivatives collector err', repr(e), flush=True)
        time.sleep(300)


if __name__ == '__main__':
    main()
