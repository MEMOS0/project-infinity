"""Parallel experimental portfolio daemon — runs PT2/PT3/PT4/PT5 rules every minute."""
import os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import portfolios

BASE = '15_OPERATIONS'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/portfolio-daemon.lock'

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    try:
        _lock.write(b'0')
        _lock.flush()
        _lock.seek(0)
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except (PermissionError, OSError):
        sys.exit(0)
    _lock.seek(0)
    _lock.truncate()
    _lock.write(str(os.getpid()).encode())
    _lock.flush()
except ImportError:
    pass


def main():
    portfolios.init_all()
    while True:
        try:
            portfolios.check_rules()
            print('portfolio cycle', int(time.time()), flush=True)
        except Exception as e:
            print('portfolio daemon err', repr(e), flush=True)
        time.sleep(60)


if __name__ == '__main__':
    main()
