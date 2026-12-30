"""Orderflow collector — snapshots spread/depth/trade aggression every 15 minutes.
Builds the execution + absorption dataset needed for measured microstructure learning.
Singleton-protected.
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from scan import get

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/flow-collector.lock'
OUT = f'{BASE}/orderflow.jsonl'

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

UNI = ['TAO','NEAR','ZEC','BTC','ETH','STRK','VVV','CC','SUI','SOL','PEPE','XRP','DOGE','ADA','BCH','DOT','UNI']


def depth(rows, mid, bp, isbid):
    lim = mid * (1 - bp/10000) if isbid else mid * (1 + bp/10000)
    total = 0.0
    for p, q, *_ in rows:
        p = float(p); q = float(q)
        if (isbid and p >= lim) or ((not isbid) and p <= lim):
            total += p*q
    return total


def probe(sym):
    book = get(f'https://www.okx.com/api/v5/market/books?instId={sym}-USDT&sz=100')['data'][0]
    bid = float(book['bids'][0][0]); ask = float(book['asks'][0][0]); mid = (bid+ask)/2
    trades = get(f'https://www.okx.com/api/v5/market/trades?instId={sym}-USDT&sz=100')['data']
    buy = sum(float(t['px'])*float(t['sz']) for t in trades if t['side'] == 'buy')
    sell = sum(float(t['px'])*float(t['sz']) for t in trades if t['side'] == 'sell')
    return {
        'spread_bp': (ask-bid)/mid*10000,
        'bid10': depth(book['bids'], mid, 10, True),
        'ask10': depth(book['asks'], mid, 10, False),
        'bid25': depth(book['bids'], mid, 25, True),
        'ask25': depth(book['asks'], mid, 25, False),
        'last100_buy': buy,
        'last100_sell': sell,
        'last100_buy_share': buy/(buy+sell) if buy+sell else None,
        'trade_notional': buy+sell,
        'last100_span_sec': (max(int(t['ts']) for t in trades)-min(int(t['ts']) for t in trades))/1000 if trades else None,
        'last100_notional_per_sec': (buy+sell)/max((max(int(t['ts']) for t in trades)-min(int(t['ts']) for t in trades))/1000,1e-9) if trades else None,
        'aggression_reliable': bool(trades and (max(int(t['ts']) for t in trades)-min(int(t['ts']) for t in trades))/1000 >= 30),
    }


def cycle():
    row = {'ts': int(time.time()), 'flow': {}}
    for sym in UNI:
        try:
            row['flow'][sym] = probe(sym)
        except Exception as e:
            row['flow'][sym] = {'error': repr(e)}
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('flow err', repr(e), flush=True)
        time.sleep(900)


if __name__ == '__main__':
    main()
