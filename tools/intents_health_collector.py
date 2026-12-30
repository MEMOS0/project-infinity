"""NEAR Intents operational-health collector — snapshots public Intents Desk metrics every 30min.
Tracks denominator-based operational risk rather than anecdotal complaints. Singleton-protected.
"""
import json, os, sys, time, urllib.request
BASE_DIR = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE_DIR, exist_ok=True)
LOCK_PATH = f'{BASE_DIR}/intents-health.lock'
OUT = f'{BASE_DIR}/intents-health.jsonl'
BASE = 'https://intents.datablock.pro'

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


def get(ep):
    req = urllib.request.Request(BASE+ep, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=15).read())


def cycle():
    hourly = get('/api/hourly')
    stuck = get('/api/stuck')
    overdue = get('/api/overdue')
    incidents = get('/api/incidents').get('incidents', [])
    summary = get('/api/summary')
    latest = hourly[-2] if len(hourly) >= 2 else (hourly[-1] if hourly else None)
    try:
        from datetime import datetime as _dt
        first = _dt.fromisoformat(summary['first'].replace('Z', '+00:00'))
        last = _dt.fromisoformat(summary['last'].replace('Z', '+00:00'))
        span_h = max((last-first).total_seconds()/3600, 0.01)
    except Exception:
        span_h = None
    status_map = {x[0]: x[1] for x in summary.get('status', [])}
    row = {
        'ts': int(time.time()),
        'swaps_24h_sample': sum(x[1] for x in hourly),
        'avg_refund_pct_24h': sum(x[2] for x in hourly)/len(hourly) if hourly else None,
        'latest_complete_hour': latest,
        'recent1000_span_h': span_h,
        'recent1000_usd_in': summary.get('usd_in'),
        'recent1000_usd_per_hour': (summary.get('usd_in') or 0)/span_h if span_h else None,
        'recent1000_success_pct': 100*status_map.get('SUCCESS', 0)/sum(status_map.values()) if status_map else None,
        'recent1000_processing_pct': 100*status_map.get('PROCESSING', 0)/sum(status_map.values()) if status_map else None,
        'recent1000_refunded_pct': 100*status_map.get('REFUNDED', 0)/sum(status_map.values()) if status_map else None,
        'stuck_count': stuck.get('count'),
        'stuck_nonzero_count': sum(1 for x in stuck.get('swaps', []) if (x.get('usd_in') or 0) > 0),
        'stuck_usd': sum((x.get('usd_in') or 0) for x in stuck.get('swaps', [])),
        'stuck_oldest_min': stuck.get('oldest_min'),
        'overdue_cases': overdue.get('totals',{}).get('cases'),
        'overdue_usd': overdue.get('totals',{}).get('usd'),
        'overdue_oldest_hours': overdue.get('totals',{}).get('oldest_hours'),
        'incident_count': len(incidents),
        'latest_incidents': [
            {'started_at': x.get('started_at'), 'referral': x.get('referral'), 'swaps': x.get('swaps'), 'bad_pct': x.get('bad_pct'), 'reason': x.get('top_reason'), 'usd_in': x.get('usd_in')}
            for x in incidents[:3]
        ],
    }
    with open(OUT, 'a') as f:
        f.write(json.dumps(row)+'\n')


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('intents health err', repr(e), flush=True)
        time.sleep(1800)


if __name__ == '__main__':
    main()
