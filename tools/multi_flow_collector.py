"""Multi-venue microstructure collector — OKX + Coinbase + KuCoin.
OKX alone is only a small share of global volume; this measures whether orderflow is venue-specific or broad.
"""
import json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from scan import get

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/multi-flow.lock'
OUT = f'{BASE}/multi-venue-flow.jsonl'
SYMS = ['BTC','ETH','TAO','NEAR','ZEC','ALGO','STRK','VVV','CC','SUI','SOL','BIGTIME','PEPE','XRP','DOGE','ADA','BCH','DOT','UNI']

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


def urljson(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=15).read())


def depth_metrics(bids, asks):
    # bids/asks: [(price, qty)] sorted best-first
    if not bids or not asks:
        return {}
    b0, a0 = bids[0][0], asks[0][0]
    mid = (b0 + a0) / 2
    out = {'bid': b0, 'ask': a0, 'mid': mid, 'spread_bp': (a0-b0)/mid*10000}
    for bp in [10, 25, 50, 100]:
        lo, hi = mid*(1-bp/10000), mid*(1+bp/10000)
        out[f'bid{bp}'] = sum(p*q for p,q in bids if p >= lo)
        out[f'ask{bp}'] = sum(p*q for p,q in asks if p <= hi)
    return out


def okx(sym):
    d = get(f'https://www.okx.com/api/v5/market/books?instId={sym}-USDT&sz=100')['data'][0]
    bids = [(float(p),float(q)) for p,q,*_ in d['bids']]
    asks = [(float(p),float(q)) for p,q,*_ in d['asks']]
    return depth_metrics(bids, asks)


def coinbase(sym):
    d = urljson(f'https://api.exchange.coinbase.com/products/{sym}-USD/book?level=2')
    bids = sorted([(float(p),float(q)) for p,q,*_ in d.get('bids',[])], reverse=True)[:100]
    asks = sorted([(float(p),float(q)) for p,q,*_ in d.get('asks',[])])[:100]
    return depth_metrics(bids, asks)


def kucoin(sym):
    d = urljson(f'https://api.kucoin.com/api/v1/market/orderbook/level2_100?symbol={sym}-USDT')['data']
    bids = sorted([(float(p),float(q)) for p,q in d.get('bids',[])], reverse=True)
    asks = sorted([(float(p),float(q)) for p,q in d.get('asks',[])])
    return depth_metrics(bids, asks)


def snapshot():
    row = {'ts': int(time.time())}
    for sym in SYMS:
        venues = {}
        for name, fn in [('okx', okx), ('coinbase', coinbase), ('kucoin', kucoin)]:
            try:
                venues[name] = fn(sym)
            except Exception as e:
                venues[name] = {'error': repr(e)}
        mids = [v['mid'] for v in venues.values() if v.get('mid')]
        if len(mids) >= 2:
            venues['cross_venue_mid_dispersion_bp'] = (max(mids)-min(mids))/(sum(mids)/len(mids))*10000
        row[sym] = venues
    return row


def cycle():
    row = snapshot()
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('multi venue snapshot', row['ts'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('multi flow err', repr(e), flush=True)
        time.sleep(300)


if __name__ == '__main__':
    main()
