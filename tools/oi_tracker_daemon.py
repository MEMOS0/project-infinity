"""Loop wrapper for oi_tracker — snapshots every 30 min."""
import time, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from oi_tracker import snapshot

while True:
    try:
        snapshot()
    except Exception as e:
        print('snapshot error:', str(e)[:80])
    time.sleep(1800)
