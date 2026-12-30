"""Broad liquid crash scanner — finds mean-reversion candidates early.
Alerts are research candidates, not automatic entries; catalyst/liquidity review still required.
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
from scan import scan24h
import exec_open

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = '15_OPERATIONS/crash-events.jsonl'
STATE = '15_OPERATIONS/crash-alert-state.json'
LOCK_PATH = f'{BASE}/crash-scanner.lock'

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


def cycle():
    rows = scan24h()
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    now = datetime.now(timezone.utc).isoformat()
    try:
        crash_scores=json.load(open('03_MARKET_INTELLIGENCE/crash-reversion-scores.json')).get('scores',{})
    except Exception:
        crash_scores={}
    for r in rows:
        sym = r['sym']
        if sym in ('USDC', 'USDT', 'USDG') or r['vol'] < 1e6:
            continue
        ch = r['chg'] / 100
        active = ch <= -0.08
        was = state.get(sym, False)
        state[sym] = active
        if active and not was:
            micro = exec_open.microstructure(sym)
            liquidity_ok = (micro.get('bid10_usd') or 0) >= 1000 and (micro.get('spread_bp') or 999) <= 10
            row = {'ts': now, 'event': 'CRASH_CANDIDATE', 'sym': sym, 'chg24_pct': ch * 100, 'price': r['price'], 'vol_usd': r['vol'], 'asset_crash_score_pct': crash_scores.get(sym), 'microstructure': micro, 'liquidity_ok': liquidity_ok, 'research_priority': 'candidate' if liquidity_ok else 'reject-extreme-illiquidity'}
            with open(OUT, 'a') as f:
                f.write(json.dumps(row) + '\n')
            print(row, flush=True)
    json.dump(state, open(STATE, 'w'), indent=1)


if __name__ == '__main__':
    while True:
        try:
            cycle()
            print('crash scan', int(time.time()), flush=True)
        except Exception as e:
            print('crash scanner err', repr(e), flush=True)
        time.sleep(300)
