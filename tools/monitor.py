"""Position monitor — checks open paper positions vs invalidation/targets, logs snapshot."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scan import scan24h, get
from datetime import datetime, timezone


import time as _time
def log_tick():
    try:
        rows = {}
        for sym in ['BTC','ETH','SOL','TAO','ZEC','NEAR','SUI','ALGO']:
            try:
                d = get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]
                rows[sym] = {'last': float(d['last']), 'vol24': float(d['volCcy24h'])}
            except: pass
        import os
        os.makedirs('03_MARKET_INTELLIGENCE/timeseries', exist_ok=True)
        with open('03_MARKET_INTELLIGENCE/timeseries/ticks.jsonl','a') as f:
            f.write(json.dumps({'ts': int(_time.time()), 'px': rows}) + chr(10))
    except: pass

def check(portfolio='PT1'):
    p = f'09_PORTFOLIOS/Paper_Trading/{portfolio}-ledger.json'
    l = json.load(open(p))
    rows = {r['sym']: r for r in scan24h()}
    now = datetime.now(timezone.utc)
    events = []
    total_val = l['cash_usd']
    for pos in l['positions']:
        if pos['status'] != 'open': continue
        px = rows.get(pos['sym'], {}).get('price')
        if not px: continue
        val = pos['qty'] * px
        total_val += val
        pnl = (px / pos['entry'] - 1) * 100
        pos['last_price'] = px
        pos['unrealized_pnl_pct'] = round(pnl, 2)
        if px <= pos['invalidation']:
            events.append(f"INVALIDATION HIT {pos['id']} {pos['sym']} at {px} (inv {pos['invalidation']})")
        elif px >= pos.get('t1', 1e18) and not pos.get('t1_taken'):
            events.append(f"TARGET1 REACHED {pos['id']} {pos['sym']} at {px} (t1 {pos['t1']})")
    snap = dict(ts=now.isoformat(), total_usd=round(total_val, 2), positions=[{k: p.get(k) for k in ('id','sym','last_price','unrealized_pnl_pct')} for p in l['positions'] if p['status']=='open'])
    json.dump(l, open(p, 'w'), indent=2)
    logp = '09_PORTFOLIOS/Portfolio_History/snapshots.jsonl'
    os.makedirs(os.path.dirname(logp), exist_ok=True)
    with open(logp, 'a') as f: f.write(json.dumps(snap) + '\n')
    print(f"[{now.strftime('%H:%M UTC')}] portfolio ${total_val:.2f} | " + " | ".join(f"{p.get('sym','?')} ${p.get('last_price',0):.2f} ({p.get('unrealized_pnl_pct',0):+.2f}%)" for p in l['positions'] if p['status']=='open'))
    for e in events: print(f"  *** {e} ***")
    return events

if __name__ == '__main__':
    log_tick()
    check()
