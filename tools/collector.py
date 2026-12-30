# continuous background data collector — polls universe every 5min, logs JSONL
# accumulates institutional memory even while main loop does research
# singleton-protected: only one collector process may hold collector.lock
import json, time, urllib.request, os, sys
sys.path.insert(0, 'tools')

LOCK_PATH = '03_MARKET_INTELLIGENCE/timeseries/collector.lock'
OUT = '03_MARKET_INTELLIGENCE/timeseries/ticks.jsonl'
os.makedirs('03_MARKET_INTELLIGENCE/timeseries', exist_ok=True)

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

UNI = ['BTC','ETH','SOL','TAO','ZEC','NEAR','SUI','ALGO','STRK','VVV','CC']
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=10).read())
while True:
    try:
        ts = int(time.time())
        rows = {}
        for sym in UNI:
            try:
                d = get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]
                bid = float(d.get('bidPx') or 0)
                ask = float(d.get('askPx') or 0)
                last = float(d['last'])
                rows[sym] = {
                    'last': last,
                    'vol24': float(d['volCcy24h']),
                    'bid': bid,
                    'ask': ask,
                    'spread_bp': ((ask-bid)/last*10000) if bid and ask and last else None,
                }
            except: pass
        try:
            fg = get('https://api.alternative.me/fng/')['data'][0]['value']
        except: fg = None
        with open(OUT, 'a') as f:
            f.write(json.dumps({'ts': ts, 'fg': fg, 'px': rows}) + '\n')
    except Exception as e:
        print('tick err', e, flush=True)
    time.sleep(300)
