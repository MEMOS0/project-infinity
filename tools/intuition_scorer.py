"""Intuition prototype v0 — pre-registered composite feature scores.
Scores are hypotheses, not validated edges. Outcomes are labeled later; weights must not be treated as learned until measured.
"""
import json
import math
import os
import sys
import time
from datetime import datetime, timezone

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = f'{BASE}/intuition-scores.jsonl'
LOCK_PATH = f'{BASE}/intuition-scorer.lock'
SYMS = ['ETH', 'TAO', 'NEAR', 'ZEC', 'ALGO', 'STRK', 'VVV', 'CC', 'SUI', 'SOL']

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


def clamp(x, lo=-2, hi=2):
    return max(lo, min(hi, x))


def score_asset(x):
    r1 = x.get('ret_1h', 0) or 0
    r4 = x.get('ret_4h', 0) or 0
    r24 = x.get('ret_24h', 0) or 0
    rel24 = x.get('rel_btc_24h', 0) or 0
    volz = x.get('volume_z_24h', 0) or 0
    depth = x.get('depth10_significant_mean', 0) or 0
    depth_usd = x.get('depth10_total_usd', 0) or 0
    funding = x.get('funding_bp', 0) or 0
    settled_funding = x.get('settled_funding_bp')
    if settled_funding is None:
        settled_funding = funding
    spread = x.get('spread_bp', 0) or 0
    buy = (x.get('buy_share_100', 0.5) or 0.5) - 0.5

    # hypothesis weights, frozen v0: flow/depth and liquidity matter most; raw breakout momentum is deliberately small/negative.
    momentum = clamp(8*r1 + 4*r4 + 1.5*rel24)
    flow = clamp(2.5*depth + 1.5*buy)
    volume = clamp(volz * (1 if r4 >= 0 else -1))
    squeeze = (-min(settled_funding, 0) / 2.0) if r24 < 0 else (-min(settled_funding, 0) / 6.0)
    crowded = max(settled_funding - 1.0, 0) / 2.0
    funding_edge = clamp(squeeze - crowded)
    liquidity = clamp(math.log10(max(depth_usd, 1) / 10000)) - clamp(spread / 8)
    overextension = -clamp(max(r24 - 0.08, 0) * 10)

    total = 0.25*momentum + 0.30*flow + 0.15*volume + 0.10*funding_edge + 0.15*liquidity + 0.05*overextension
    return {
        'score': round(total, 4),
        'components': {
            'momentum': round(momentum, 3),
            'flow': round(flow, 3),
            'volume': round(volume, 3),
            'funding_edge': round(funding_edge, 3),
            'liquidity': round(liquidity, 3),
            'overextension': round(overextension, 3),
        },
    }


def cycle():
    lines = open(f'{BASE}/features.jsonl').read().strip().splitlines()
    if not lines:
        return None
    feat = json.loads(lines[-1])
    rows = {}
    for sym in SYMS:
        if sym in feat:
            s = score_asset(feat[sym])
            s['px'] = feat[sym].get('px')
            rows[sym] = s
    rec = {'ts': datetime.now(timezone.utc).isoformat(), 'feature_ts': feat.get('ts'), 'model': 'intuition-v0.1-settled-funding-hypothesis', 'scores': rows}
    with open(OUT, 'a') as f:
        f.write(json.dumps(rec) + '\n')
    return rec


if __name__ == '__main__':
    while True:
        try:
            rec = cycle()
            print('intuition scores', rec['ts'] if rec else None, flush=True)
        except Exception as e:
            print('intuition scorer err', repr(e), flush=True)
        time.sleep(900)
