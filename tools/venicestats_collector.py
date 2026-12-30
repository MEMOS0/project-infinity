import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

BASE_DIR = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE_DIR, exist_ok=True)
LOCK_PATH = f'{BASE_DIR}/venicestats.lock'
OUT = f'{BASE_DIR}/venicestats.jsonl'
BASE = 'https://venicestats.com'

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


def fetch(ep):
    r = requests.get(BASE + ep, timeout=25, headers={'User-Agent': 'Mozilla/5.0'})
    r.raise_for_status()
    return r.json()


def collect_once():
    charts = fetch('/api/charts?period=90d')
    ath = fetch('/api/ath')

    burns = charts.get('burns', [])
    complete = burns[:-1] if len(burns) > 1 else burns
    recent7 = complete[-7:]
    prior7 = complete[-14:-7]

    def avg(rows, key):
        vals = [(x.get(key) or 0) for x in rows]
        return sum(vals) / len(vals) if vals else 0

    credit7 = avg(recent7, 'programmaticCountCredits')
    credit_prev7 = avg(prior7, 'programmaticCountCredits')
    buyback7 = avg(recent7, 'programmaticUsd')
    buyback_prev7 = avg(prior7, 'programmaticUsd')
    burn_vvv7 = avg(recent7, 'programmatic')
    burn_vvv_prev7 = avg(prior7, 'programmatic')
    flow7 = sum((x.get('net') or 0) for x in charts.get('stakingFlow', [])[-8:-1])

    latest_burn = complete[-1] if complete else {}
    row = {
        'ts': datetime.now(timezone.utc).isoformat(),
        'vvv_price': (charts.get('vvvPrice') or [{}])[-1].get('v'),
        'staking_ratio': (charts.get('stakingRatio') or [{}])[-1].get('v'),
        'total_staked': (charts.get('totalStaked') or [{}])[-1].get('v'),
        'cooldown_wave_vvv': (charts.get('cooldownWave') or [{}])[-1].get('v'),
        'diem_stake_ratio': (charts.get('diemStakeRatio') or [{}])[-1].get('v'),
        'diem_supply': (charts.get('diemSupply') or [{}])[-1].get('v'),
        'emissions_annualized': (charts.get('emissionsTimeline') or [{}])[-1].get('v'),
        'latest_complete_day': latest_burn.get('t'),
        'credits_per_day_recent7': credit7,
        'credits_per_day_prior7': credit_prev7,
        'credits_recent_vs_prior_pct': (credit7 / credit_prev7 - 1) * 100 if credit_prev7 else None,
        'buyback_usd_per_day_recent7': buyback7,
        'buyback_usd_per_day_prior7': buyback_prev7,
        'buyback_recent_vs_prior_pct': (buyback7 / buyback_prev7 - 1) * 100 if buyback_prev7 else None,
        'burn_vvv_per_day_recent7': burn_vvv7,
        'burn_vvv_per_day_prior7': burn_vvv_prev7,
        'burn_recent_vs_prior_pct': (burn_vvv7 / burn_vvv_prev7 - 1) * 100 if burn_vvv_prev7 else None,
        'annualized_burn_vvv_recent7': burn_vvv7 * 365,
        'burn_coverage_of_current_emissions_pct': ((burn_vvv7 * 365) / ((charts.get('emissionsTimeline') or [{}])[-1].get('v') or 1)) * 100,
        'net_emission_vvv_per_year_at_recent_burn': ((charts.get('emissionsTimeline') or [{}])[-1].get('v') or 0) - burn_vvv7 * 365,
        'staking_net_flow_7d_vvv': flow7,
        'monthly_burns': (charts.get('burnsMonthly') or [{}])[-1],
        'ath_distance_pct': (ath.get('vvv') or {}).get('distancePct'),
        'ath_price': ((ath.get('vvv') or {}).get('ath') or {}).get('price'),
    }
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    return row


if __name__ == '__main__':
    while True:
        try:
            row = collect_once()
            print('venicestats', row, flush=True)
        except Exception as e:
            print('venicestats err', repr(e), flush=True)
        time.sleep(3600)
