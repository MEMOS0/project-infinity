"""Parallel portfolio performance audit — immutable values for active-vs-passive learning."""
import json
import os
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import portfolios

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = f'{BASE}/portfolio-performance.jsonl'
LOCK_PATH = f'{BASE}/performance-audit.lock'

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


def pt1_value():
    led = json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
    total = led.get('cash_usd', 0)
    for p in led.get('positions', []):
        if p.get('status', 'open') == 'open':
            total += p['qty'] * portfolios.px(p['sym'])
    return total


def experimental_ledger_value(pid):
    try:
        led = json.load(open(f'09_PORTFOLIOS/Paper_Trading/{pid}-ledger.json'))
    except Exception:
        return None
    total = led.get('cash_usd', led.get('cash', 0))
    for p in led.get('positions', []):
        if p.get('status') in (None, 'open'):
            entry = p.get('entry')
            size = p.get('size')
            if entry and size:
                cur = portfolios.px(p['sym'])
                if cur:
                    total += size * cur / entry
    return total


def cycle():
    portfolios.init_all()
    row = {'ts': datetime.now(timezone.utc).isoformat(), 'PT1': pt1_value()}
    for pid in ['PT2', 'PT3', 'PT4', 'PT5', 'PT6', 'PT7', 'PT8', 'PT9', 'PT10', 'PT11', 'PT12', 'PT13']:
        pf = portfolios.load(pid)
        if pf:
            row[pid] = portfolios.eval_value(pf)
    for pid in ('PT14', 'PT15'):
        v = experimental_ledger_value(pid)
        if v is not None:
            row[pid] = v
    row['active_minus_btc'] = row['PT1'] - row.get('PT2', row['PT1'])
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('performance audit', row, flush=True)


if __name__ == '__main__':
    while True:
        try:
            cycle()
        except Exception as e:
            print('performance audit err', repr(e), flush=True)
        time.sleep(900)
