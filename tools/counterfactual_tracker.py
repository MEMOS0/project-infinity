"""Post-exit counterfactual tracker — user-mandated learning loop.
For every closed position, tracks what happened after exit and what alternative hold/stop choices would have done."""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

BASE = '15_OPERATIONS'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/counterfactual.lock'
PATH = '10_DECISIONS/counterfactuals.json'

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


def parse_ts(s):
    try:
        return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
    except Exception:
        return time.time()


def update_row(row):
    sym = row['sym']
    exit_ts = parse_ts(row.get('exit_ts', ''))
    exit_px = row['exit_px']
    try:
        cs = candles(sym, '1H', 200)
    except Exception:
        return False
    after = [c for c in cs if c['ts'] / 1000 >= exit_ts - 1800]
    if not after:
        return False
    cur = after[-1]['c']
    row['checks']['latest'] = {
        'ts': datetime.now(timezone.utc).isoformat(),
        'price': cur,
        'hold_ret_pct': (cur / exit_px - 1) * 100,
        'max_up_since_exit_pct': (max(c['h'] for c in after) / exit_px - 1) * 100,
        'max_down_since_exit_pct': (min(c['l'] for c in after) / exit_px - 1) * 100,
    }
    for hours in [1, 4, 24, 48, 72]:
        key = f'{hours}h'
        cutoff = exit_ts + hours * 3600
        done = [c for c in after if c['ts'] / 1000 <= cutoff]
        if time.time() >= cutoff and done:
            px = done[-1]['c']
            row['checks'][key] = {
                'price': px,
                'hold_ret_pct': (px / exit_px - 1) * 100,
                'max_up_pct': (max(c['h'] for c in done) / exit_px - 1) * 100,
                'max_down_pct': (min(c['l'] for c in done) / exit_px - 1) * 100,
            }
    # R-018 execution-delay shadow: measure whether waiting 15m/30m/1h/2h after the actual exit would have improved exit price.
    try:
        delays = {}
        cs5 = candles(sym, '5m', 300)
        for label, minutes in [('15m', 15), ('30m', 30), ('1h', 60), ('2h', 120), ('4h', 240)]:
            cutoff = exit_ts + minutes * 60
            done5 = [c for c in cs5 if c['ts'] / 1000 <= cutoff and c.get('confirm', 1) == 1]
            if time.time() >= cutoff and done5:
                px = done5[-1]['c']
                delays[label] = {'price': px, 'vs_actual_exit_pct': (px / exit_px - 1) * 100}
        if delays:
            row['checks']['delayed_exit_alternatives'] = delays
    except Exception:
        pass
    # R-018 shadow: if a hard wick stop is recorded, compare with waiting for a confirmed hourly close beyond the stop.
    if row.get('stop_px'):
        stop = float(row['stop_px'])
        confirmed = [c for c in after if c.get('confirm', 1) == 1 and c['c'] <= stop]
        alt = {'stop_px': stop}
        if confirmed:
            c = confirmed[0]
            alt.update({'close_confirmed_exit_px': c['c'], 'close_confirmed_exit_ts': c['ts'], 'close_exit_vs_wick_pct': (c['c'] / exit_px - 1) * 100})
        else:
            alt.update({'close_confirmed_exit_px': None, 'no_close_confirmation_yet': True, 'hold_vs_wick_latest_pct': (cur / exit_px - 1) * 100})
        row['checks']['close_confirmed_alternative'] = alt
    return True


def cycle():
    try:
        rows = json.load(open(PATH))
    except Exception:
        return
    changed = False
    for row in rows:
        changed = update_row(row) or changed
    if changed:
        json.dump(rows, open(PATH, 'w'), indent=1)
    print('counterfactual rows', len(rows), 'updated', changed, flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('counterfactual err', repr(e), flush=True)
        time.sleep(900)


if __name__ == '__main__':
    main()
