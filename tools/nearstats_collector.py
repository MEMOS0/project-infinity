import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

BASE_DIR = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE_DIR, exist_ok=True)
LOCK_PATH = f'{BASE_DIR}/nearstats.lock'
OUT = f'{BASE_DIR}/nearstats.jsonl'
URL = 'https://nearstats.org/api/near/summary'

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


def collect_once():
    r = requests.get(URL, timeout=25, headers={'User-Agent': 'Mozilla/5.0'})
    r.raise_for_status()
    j = r.json()
    intents = j.get('intents', {})
    totals = intents.get('totals', {})
    breakdown = intents.get('totalsBreakdown', {})
    wow = breakdown.get('weekOverWeek', {})
    days = wow.get('days', [])
    latest_day = days[-1] if days else {}
    row = {
        'ts': datetime.now(timezone.utc).isoformat(),
        'generated_at': j.get('generatedAt'),
        'freshness': j.get('freshness'),
        'warnings': len(j.get('warnings', [])),
        'volume24h_usd': totals.get('volume24hUsd'),
        'volume7d_usd': totals.get('volume7dUsd'),
        'volume30d_usd': totals.get('volume30dUsd'),
        'all_time_usd': totals.get('allTimeUsd'),
        'as_of_date': breakdown.get('asOfDate'),
        'week_over_week_pct': wow.get('changePct'),
        'latest_day_date': latest_day.get('date'),
        'latest_day_volume_usd': latest_day.get('volumeUsd'),
        'max_day_usd': (breakdown.get('records') or {}).get('maxDayUsd'),
        'max_day_date': (breakdown.get('records') or {}).get('maxDayDate'),
        'confidential_24h_usd': ((breakdown.get('confidential') or {}).get('volume24hUsd')),
        'recent_volume_usd': intents.get('recentVolumeUsd'),
        'recent_swap_count': intents.get('recentSwapCount'),
        'success_count': intents.get('successCount'),
        'processing_count': intents.get('processingCount'),
        'sampled_unique_users': intents.get('sampledUniqueUsers'),
        'near_price': (j.get('price') or {}).get('currentUsd'),
        'source_health_bad': sum(1 for x in (j.get('sourceHealth') or {}).values() if isinstance(x, dict) and x.get('status') not in ('ok', 'healthy', 'pass', None)),
        'unique_users7d': (intents.get('protocolMetrics') or {}).get('uniqueUsers7d'),
        'confidential_tvl_usd': (intents.get('protocolMetrics') or {}).get('confidentialTvlUsd'),
        'privacy_top_asset': (intents.get('privacyRoutes') or {}).get('topPrivacyAsset'),
        'privacy_share_sampled_routes': (intents.get('privacyRoutes') or {}).get('shareOfSampledRoutes'),
        'live_observed_window': ((intents.get('timeframes') or {}).get('live') or {}).get('observedWindow'),
        'live_volume_usd': ((intents.get('timeframes') or {}).get('live') or {}).get('volumeUsd'),
        'live_unique_users': ((intents.get('timeframes') or {}).get('live') or {}).get('uniqueUsers'),
    }
    hist = (((intents.get('protocolMetrics') or {}).get('confidentialTvlObservation') or {}).get('history') or [])
    if hist:
        import datetime as _dt
        last = hist[-1]
        row['confidential_tvl_date'] = last.get('observedAt')
        for days in (7, 30, 90):
            try:
                cutoff = (_dt.date.fromisoformat(last['observedAt']) - _dt.timedelta(days=days)).isoformat()
                prior = max([x for x in hist if x.get('observedAt') <= cutoff], key=lambda x: x.get('observedAt'), default=None)
                if prior and prior.get('valueUsd'):
                    row[f'confidential_tvl_chg_{days}d_pct'] = (last.get('valueUsd') / prior.get('valueUsd') - 1) * 100
            except Exception:
                pass
    try:
        live = (intents.get('timeframes') or {}).get('live') or {}
        chains = live.get('chainFlows') or []
        zec = sum((x.get('volumeUsd') or 0) for x in chains if x.get('chain') == 'Zcash')
        total = sum((x.get('volumeUsd') or 0) for x in chains)
        row['live_zec_volume_usd'] = zec
        row['live_zec_share_pct'] = (zec / total * 100) if total else None
    except Exception:
        pass
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    return row


if __name__ == '__main__':
    while True:
        try:
            row = collect_once()
            print('nearstats', row, flush=True)
        except Exception as e:
            print('nearstats err', repr(e), flush=True)
        time.sleep(3600)
