"""Data freshness health monitor — distinguishes silence from collector failure."""
import json
import os
import sys
import time
from datetime import datetime, timezone

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = '15_OPERATIONS/data-health.json'
LOCK_PATH = f'{BASE}/data-health.lock'

THRESHOLDS_MIN = {
    'features.jsonl': 25,
    'derivatives.jsonl': 25,
    'ticks.jsonl': 10,
    'orderflow.jsonl': 20,
    'multi-venue-flow.jsonl': 20,
    'portfolio-performance.jsonl': 25,
    'intuition-scores.jsonl': 25,
    'intents-health.jsonl': 30,
    'intents-flow.jsonl': 10,
    'nearstats.jsonl': 90,
    'venicestats.jsonl': 90,
    'zec-shielded.jsonl': 90,
    'zec-etf-flows.jsonl': 90,
    'thematic-categories.jsonl': 90,
    'vvv-fundamentals.jsonl': 400,
    'near-revenue.jsonl': 400,
    'quantum-equities.jsonl': 90,
    'news-heartbeat.json': 20,
    'structure-levels.jsonl': 90,
    'open-position-tracking.jsonl': 12,
    'intuition-shadow-v02.jsonl': 75,
    'intuition-shadow-v03.jsonl': 75,
    'intuition-shadow-v04.jsonl': 75,
    'intuition-shadow-v05.jsonl': 75,
    'microstructure-shadow-v02.jsonl': 40,
    'priced-in-labels.jsonl': 75,
    'regime-labels.jsonl': 40,
    'regime-performance.json': 40,
    'mfe-shadow-events.jsonl': 4320,
    'microstructure-validation.json': 40,
    'sentiment.jsonl': 120,
    'tao-burn.jsonl': 1440,
    'miner-health.jsonl': 130,
    'market-scanner.jsonl': 75,
    'opportunity-scan.jsonl': 40,
    'highvol-dump-shadow.jsonl': 75,
    'severe-crash-shadow.jsonl': 75,
    'intuition-shadow-v06.jsonl': 75,
    'tao-lending.jsonl': 30,
    'tao-lending-flow-shadow.jsonl': 75,
    'eth-supply.jsonl': 75,
    'specialist-state.jsonl': 30,
    'impulse-shadow.jsonl': 10,
    'coinbase-premium.jsonl': 10,
    'catalyst-health.json': 10,
    'lookonchain-health.json': 10,
    'lookonchain-outcomes.jsonl': 40,
    'whale-addresses.jsonl': 10,
    'funding-freshness.jsonl': 40,
    'intents-spike-shadow.jsonl': 75,
}

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except (PermissionError, OSError):
        sys.exit(0)
except Exception:
    pass


def cycle():
    now = time.time()
    rows = {}
    bad = []
    for name, thresh in THRESHOLDS_MIN.items():
        p = os.path.join(BASE, name)
        if not os.path.exists(p):
            rows[name] = {'ok': False, 'reason': 'missing'}
            bad.append(name)
            continue
        age = (now - os.stat(p).st_mtime) / 60
        ok = age <= thresh
        rows[name] = {'ok': ok, 'age_min': round(age, 1), 'threshold_min': thresh}
        if not ok:
            bad.append(name)
    rec = {'ts': datetime.now(timezone.utc).isoformat(), 'ok': not bad, 'stale': bad, 'files': rows}
    json.dump(rec, open(OUT, 'w'), indent=1)
    print('data health', 'ok' if not bad else 'stale:' + ','.join(bad), flush=True)


if __name__ == '__main__':
    while True:
        try:
            cycle()
        except Exception as e:
            print('data health err', repr(e), flush=True)
        time.sleep(300)
