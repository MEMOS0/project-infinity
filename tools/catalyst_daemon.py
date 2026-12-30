"""Continuous catalyst watcher — scans expanded primary/high-signal sources every 15min.
Writes relevant new items to JSONL for institutional memory. Singleton-protected.
"""
import json, os, sys, time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
sys.path.insert(0, os.path.dirname(__file__))
import catalyst_watch

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/catalyst-daemon.lock'
OUT = f'{BASE}/catalyst-events.jsonl'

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

def published_ms(dt):
    if not dt:
        return None
    try:
        if isinstance(dt, str) and len(dt) >= 10 and dt[4] == '-':
            x = datetime.fromisoformat(dt.replace('Z', '+00:00'))
        else:
            x = parsedate_to_datetime(dt)
        if x.tzinfo is None:
            x = x.replace(tzinfo=timezone.utc)
        return int(x.timestamp() * 1000)
    except Exception:
        return None


def cycle():
    items = catalyst_watch.scan()
    if items:
        with open(OUT, 'a') as f:
            for src, title, link, dt in items:
                f.write(json.dumps({'ts': int(time.time()), 'detected_ts': int(time.time()), 'source': src, 'title': title, 'link': link, 'date': dt, 'published_ts': published_ms(dt), 'detection_delay_h': ((int(time.time()*1000)-(published_ms(dt) or int(time.time()*1000)))/3600000)})+'\n')
        print('new catalyst items', len(items), flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('catalyst daemon err', repr(e), flush=True)
        time.sleep(900)


if __name__ == '__main__':
    main()
