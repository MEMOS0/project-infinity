"""Intuition shadow model v0.2 — incorporates measured lessons without overwriting frozen v0.1.
Hypothesis only: relative-strength leadership + persistent negative funding + absorption should outperform raw breakout chasing.
"""
import json, math, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles, get
import requests

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = f'{BASE}/intuition-shadow-v02.jsonl'
SYMS = ['ETH','ZEC','TAO','NEAR','ALGO','STRK','VVV','SUI','SOL']
LOCK_PATH = f'{BASE}/intuition-shadow-v02.lock'
try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
except Exception:
    pass


def clamp(x, lo=-2, hi=2):
    return max(lo, min(hi, x))


def close5(sym):
    cs = [c for c in candles(sym, '1D', 8) if c.get('confirm', 1) == 1]
    if len(cs) < 6:
        return None
    return cs[-1]['c'] / cs[-6]['c'] - 1


def funding_streak(sym):
    try:
        d = requests.get(f'https://www.okx.com/api/v5/public/funding-rate-history?instId={sym}-USDT-SWAP&limit=12', timeout=10).json().get('data', [])
        vals = []
        for x in d:
            try: vals.append(float(x.get('realizedRate') or x['fundingRate']) * 1e4)
            except Exception: pass
        streak = 0
        for v in vals:
            if v < 0: streak += 1
            else: break
        cur = vals[0] if vals else 0
        return streak, cur
    except Exception:
        return 0, 0


def cycle():
    lines = open(f'{BASE}/features.jsonl').read().strip().splitlines()
    if not lines:
        return
    feat = json.loads(lines[-1])
    rel = {}
    try:
        btc5 = close5('BTC') or 0
    except Exception:
        btc5 = 0
    for s in SYMS:
        r = close5(s)
        if r is not None:
            rel[s] = r - btc5
    vals = sorted(rel.values())
    rows = {}
    for sym in SYMS:
        if sym not in feat or sym not in rel:
            continue
        x = feat[sym]
        # percentile rank of 5d excess return, centered at zero
        rank = (sum(v <= rel[sym] for v in vals) / len(vals) - 0.5) * 2 if vals else 0
        streak, curf = funding_streak(sym)
        depth = x.get('depth10_significant_mean', 0) or 0
        buy = (x.get('buy_share_100', 0.5) or 0.5)
        r4 = x.get('ret_4h', 0) or 0
        r24 = x.get('ret_24h', 0) or 0
        volz = x.get('volume_z_24h', 0) or 0
        spread = x.get('spread_bp', 0) or 0
        depth_usd = x.get('depth10_total_usd', 0) or 0
        absorption = clamp((1.5 if depth > 0 and buy < 0.35 and r4 >= 0 else 0) + depth - buy)
        funding_score = clamp(min(streak, 5) / 2.0 - max(curf - 1.0, 0) / 2.0)
        leadership = clamp(rank * 1.5)
        acceptance = clamp((r4 * 12) + min(volz, 2) * (0.5 if r4 >= 0 else -0.5))
        liquidity = clamp(math.log10(max(depth_usd, 1) / 10000)) - clamp(spread / 8)
        overextension = -clamp(max(r24 - 0.12, 0) * 8)
        total = 0.30*leadership + 0.25*funding_score + 0.20*absorption + 0.15*acceptance + 0.10*liquidity + 0.05*overextension
        rows[sym] = {'score_v02': round(total, 4), 'leadership': round(leadership, 3), 'funding_score': round(funding_score, 3), 'funding_streak': streak, 'absorption': round(absorption, 3), 'acceptance': round(acceptance, 3), 'liquidity': round(liquidity, 3), 'overextension': round(overextension, 3), 'px': x.get('px'), 'rel5d': round(rel[sym], 5)}
    rec = {'ts': datetime.now(timezone.utc).isoformat(), 'feature_ts': feat.get('ts'), 'model': 'intuition-v0.2-shadow-leadership-funding-absorption', 'scores': rows}
    with open(OUT, 'a') as f:
        f.write(json.dumps(rec)+'\n')
    print('intuition v0.2 shadow written', flush=True)


if __name__ == '__main__':
    while True:
        try: cycle()
        except Exception as e: print('intuition v02 err', repr(e), flush=True)
        time.sleep(3600)
