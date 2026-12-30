"""Tape sentinel: continuous price monitor, logs only significant events."""
import requests, time, json, sys

SYMS = {'BTC':'BTC-USDT','ZEC':'ZEC-USDT','STRK':'STRK-USDT','NEAR':'NEAR-USDT','TAO':'TAO-USDT','ALGO':'ALGO-USDT'}
state = {}
events = []
def fetch():
    out = {}
    for s,inst in SYMS.items():
        try:
            r = requests.get(f'https://www.okx.com/api/v5/market/ticker?instId={inst}', timeout=8).json()
            out[s] = float(r['data'][0]['last'])
        except Exception:
            pass
    return out

def log(msg):
    ts = time.strftime('%H:%M:%S', time.gmtime())
    line = f'{ts} {msg}'
    print(line, flush=True)
    with open('03_MARKET_INTELLIGENCE/timeseries/tape-sentinel-events.jsonl','a') as f:
        f.write(json.dumps({'ts':time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()),'event':msg})+'\n')

p0 = fetch()
if not p0: sys.exit(1)
hi = dict(p0); lo = dict(p0); ref = dict(p0)
log(f'sentinel start BTC {p0.get("BTC")} ZEC {p0.get("ZEC")} STRK {p0.get("STRK")}')
lastbeat = time.time()
while True:
    time.sleep(4)
    p = fetch()
    if not p: continue
    for s,v in p.items():
        if s not in ref: continue
        if v > hi.get(s,0): hi[s] = v
        if lo.get(s,1e18) == 0 or v < lo.get(s,1e18): lo[s] = v
        # alert: 0.15% move from reference, new session extreme, or 1% swing reversal
        if abs(v/ref[s]-1) > 0.0015:
            log(f'{s} {ref[s]} -> {v} ({(v/ref[s]-1)*100:+.2f}%)')
            ref[s] = v
    if time.time()-lastbeat > 300:
        log(f'heartbeat BTC {p.get("BTC")} ZEC {p.get("ZEC")} STRK {p.get("STRK")} NEAR {p.get("NEAR")} TAO {p.get("TAO")} ALGO {p.get("ALGO")}')
        lastbeat = time.time()
