"""Open-position excursion tracker — records MFE/MAE/time path for post-trade learning."""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import get

LEDGER = '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
OUT = '03_MARKET_INTELLIGENCE/timeseries/open-position-tracking.jsonl'
LOCK_PATH = '15_OPERATIONS/position-tracker.lock'
try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except (PermissionError, OSError):
        sys.exit(0)
except Exception:
    pass


def px(sym):
    return float(get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['last'])


def cycle():
    try:
        led = json.load(open(LEDGER))
    except Exception:
        return
    rows = []
    for p in led.get('positions', []):
        try:
            cur = px(p['sym'])
        except Exception:
            continue
        rows.append({
            'ts': datetime.now(timezone.utc).isoformat(), 'id': p.get('id'), 'sym': p['sym'],
            'entry': p['entry'], 'px': cur, 'ret_pct': (cur/p['entry']-1)*100,
            'invalidation': p.get('invalidation'), 't1': p.get('t1'), 't2': p.get('t2'),
            'age_min': (datetime.now(timezone.utc)-datetime.fromisoformat(p['opened_utc'].replace('Z','+00:00'))).total_seconds()/60 if p.get('opened_utc') else None,
        })
    if not rows:
        rows = [{'ts': datetime.now(timezone.utc).isoformat(), 'heartbeat': 'flat', 'positions': 0}]
    with open(OUT, 'a') as f:
        for r in rows:
            f.write(json.dumps(r)+chr(10))


if __name__ == '__main__':
    while True:
        try: cycle()
        except Exception as e: print('position tracker err', repr(e), flush=True)
        time.sleep(300)
