"""Unified feature snapshot builder — foundation for measured intuition.
Combines price/volume, orderflow, derivatives positioning, and slow fundamentals into one row per asset every 15min.
Later modules will label these rows with forward returns and test which features actually predict outcomes.
"""
import json, math, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/feature-builder.lock'
OUT = f'{BASE}/features.jsonl'
SYMS = ['BTC','ETH','TAO','NEAR','ZEC','ALGO','STRK','VVV','CC','SUI','SOL','BIGTIME','PEPE','XRP','DOGE','ADA','BCH','DOT','UNI']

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


def last_jsonl(path):
    try:
        return json.loads(open(path).read().strip().splitlines()[-1])
    except Exception:
        return {}


def last_jsonl_rows(path, count=3):
    try:
        return [json.loads(x) for x in open(path).read().strip().splitlines()[-count:]]
    except Exception:
        return []


def pct(a, b):
    return (a / b - 1) if b else None


def zscore(vals, x):
    if len(vals) < 5:
        return None
    mu = sum(vals) / len(vals)
    var = sum((v - mu) ** 2 for v in vals) / len(vals)
    sd = math.sqrt(var)
    return (x - mu) / sd if sd else None


def historical_derivatives(sym, hours_back=1):
    rows = last_jsonl_rows(f'{BASE}/derivatives.jsonl', 40)
    if not rows:
        return {}
    cur = rows[-1]
    target = cur.get('ts', 0) - hours_back * 3600
    past = None
    for row in reversed(rows[:-1]):
        if row.get('ts', 10**18) <= target:
            past = row
            break
    if past is None:
        past = rows[0]
    out = {}
    try:
        c = cur.get(sym, {}); p = past.get(sym, {})
        if c.get('oi_usd') and p.get('oi_usd'):
            out['oi_chg_1h_pct'] = (c['oi_usd'] / p['oi_usd'] - 1) * 100
        if c.get('funding_bp_per8h') is not None and p.get('funding_bp_per8h') is not None:
            out['funding8_chg_1h_bp'] = c['funding_bp_per8h'] - p['funding_bp_per8h']
    except Exception:
        pass
    return out


def market_features(sym):
    h = candles(sym, '1H', 80)
    m15 = candles(sym, '15m', 80)
    if len(h) < 30 or len(m15) < 30:
        return {}
    close = h[-1]['c']
    rets1 = [h[i+1]['c'] / h[i]['c'] - 1 for i in range(len(h)-1)]
    vols = [x['vol'] for x in h[:-1]]
    trs=[]
    for i in range(1,len(h)):
        c=h[i];pc=h[i-1]['c']
        trs.append(max(c['h']-c['l'],abs(c['h']-pc),abs(c['l']-pc))/c['c'])
    atr24=trs[-24:] if len(trs)>=24 else []
    return {
        'px': close,
        'ret_15m': pct(m15[-1]['c'], m15[-2]['c']),
        'ret_1h': pct(h[-1]['c'], h[-2]['c']),
        'ret_4h': pct(h[-1]['c'], h[-5]['c']),
        'ret_24h': pct(h[-1]['c'], h[-25]['c']),
        'volatility_24h': (sum((r - sum(rets1[-24:])/24) ** 2 for r in rets1[-24:]) / 24) ** 0.5 if len(rets1) >= 24 else None,
        'atr1h_mean24_pct': (sum(atr24)/len(atr24)*100) if atr24 else None,
        'atr1h_p75_pct': (sorted(atr24)[int(len(atr24)*0.75)]*100) if atr24 else None,
        'volume_z_24h': zscore(vols[-24:], h[-1]['vol']),
        'high_24h_dist': pct(close, max(x['h'] for x in h[-24:])),
        'low_24h_dist': pct(close, min(x['l'] for x in h[-24:])),
    }


def catalyst_features(sym):
    try:
        data = json.load(open('03_MARKET_INTELLIGENCE/catalyst-calendar.json'))
    except Exception:
        return {}
    now = datetime.now(timezone.utc).date()
    out = {}
    event_vals = []
    for e in data.get('events', []):
        if e.get('sym') == sym:
            try:
                days = (datetime.fromisoformat(e['date']).date() - now).days
                if days >= 0:
                    event_vals.append((days, e.get('impact'), e.get('type'), e.get('direction')))
            except Exception:
                pass
    if event_vals:
        event_vals.sort()
        out['days_to_any_catalyst'] = event_vals[0][0]
        out['next_catalyst_impact'] = event_vals[0][1]
        out['next_catalyst_direction'] = event_vals[0][3]
    for direction in ['positive', 'negative']:
        vals = []
        for e in data.get('events', []):
            if e.get('sym') != sym or e.get('direction') != direction:
                continue
            try:
                days = (datetime.fromisoformat(e['date']).date() - now).days
            except Exception:
                continue
            if days >= 0:
                vals.append((days, e.get('impact'), e.get('type')))
        if vals:
            vals.sort()
            out[f'days_to_{direction}_catalyst'] = vals[0][0]
            out[f'next_{direction}_catalyst_impact'] = vals[0][1]
    return out


def snapshot():
    flow_rows = last_jsonl_rows(f'{BASE}/orderflow.jsonl', 3)
    flow = flow_rows[-1].get('flow', {}) if flow_rows else {}
    multi = last_jsonl(f'{BASE}/multi-venue-flow.jsonl')
    deriv = last_jsonl(f'{BASE}/derivatives.jsonl')
    sent = last_jsonl(f'{BASE}/sentiment.jsonl')
    btc = market_features('BTC')
    row = {'ts': int(time.time()), 'btc_ret_1h': btc.get('ret_1h'), 'btc_ret_4h': btc.get('ret_4h'), 'btc_ret_24h': btc.get('ret_24h'), 'fng_value': sent.get('value')}
    for sym in SYMS:
        feat = market_features(sym)
        feat.update(catalyst_features(sym))
        fl = flow.get(sym, {})
        dv = deriv.get(sym, {})
        if fl:
            buy_hist = []
            notionals = []
            for fr in flow_rows:
                sf = (fr.get('flow') or {}).get(sym, {})
                if sf.get('last100_buy_share') is not None:
                    buy_hist.append(sf.get('last100_buy_share'))
                if sf.get('trade_notional') is not None:
                    notionals.append(sf.get('trade_notional'))
            feat.update({
                'spread_bp': fl.get('spread_bp'),
                'depth10_imbalance': (fl.get('bid10') - fl.get('ask10')) / (fl.get('bid10') + fl.get('ask10')) if fl.get('bid10') is not None and fl.get('ask10') is not None and (fl.get('bid10') + fl.get('ask10')) else None,
                'depth25_imbalance': (fl.get('bid25') - fl.get('ask25')) / (fl.get('bid25') + fl.get('ask25')) if fl.get('bid25') is not None and fl.get('ask25') is not None and (fl.get('bid25') + fl.get('ask25')) else None,
                'buy_share_100': sum(buy_hist) / len(buy_hist) if buy_hist else fl.get('last100_buy_share'),
                'buy_share_100_latest': fl.get('last100_buy_share'),
                'trade_notional': sum(notionals) / len(notionals) if notionals else fl.get('trade_notional'),
            })
        mv = multi.get(sym, {}) if isinstance(multi, dict) else {}
        venue_imbs = []
        venue_spreads = []
        venue_depths = []
        significant_imbs = []
        for venue in ['okx','coinbase','kucoin']:
            vd = mv.get(venue, {})
            den = (vd.get('bid10') or 0) + (vd.get('ask10') or 0)
            if den:
                imb = ((vd.get('bid10') or 0) - (vd.get('ask10') or 0)) / den
                venue_imbs.append(imb)
                venue_depths.append(den)
                if den >= 10000:
                    significant_imbs.append(imb)
            for width in [50, 100]:
                denw = (vd.get(f'bid{width}') or 0) + (vd.get(f'ask{width}') or 0)
                if denw:
                    feat.setdefault(f'depth{width}_total_usd', 0)
                    feat[f'depth{width}_total_usd'] += denw
                    feat.setdefault(f'_imb{width}', []).append(((vd.get(f'bid{width}') or 0) - (vd.get(f'ask{width}') or 0)) / denw)
            if vd.get('spread_bp') is not None:
                venue_spreads.append(vd.get('spread_bp'))
        if venue_imbs:
            mean_imb = sum(venue_imbs) / len(venue_imbs)
            feat['depth10_multivenue_mean'] = mean_imb
            feat['depth10_agreement_count'] = sum(1 for x in venue_imbs if (x > 0) == (mean_imb > 0))
            feat['depth10_venue_count'] = len(venue_imbs)
            feat['depth10_total_usd'] = sum(venue_depths)
            if significant_imbs:
                sig_mean = sum(significant_imbs) / len(significant_imbs)
                feat['depth10_significant_mean'] = sig_mean
                feat['depth10_significant_agreement_count'] = sum(1 for x in significant_imbs if (x > 0) == (sig_mean > 0))
                feat['depth10_significant_venue_count'] = len(significant_imbs)
        for width in [50, 100]:
            vals = feat.pop(f'_imb{width}', [])
            if vals:
                feat[f'depth{width}_multivenue_mean'] = sum(vals) / len(vals)
        if venue_spreads:
            feat['spread_multivenue_median_bp'] = sorted(venue_spreads)[len(venue_spreads)//2]
        if mv.get('cross_venue_mid_dispersion_bp') is not None:
            feat['mid_dispersion_bp'] = mv.get('cross_venue_mid_dispersion_bp')
        if dv:
            feat.update({'funding_bp': dv.get('funding_bp'), 'funding_interval_h': dv.get('funding_interval_h'), 'funding_bp_per8h': dv.get('funding_bp_per8h'), 'settled_funding_bp': dv.get('settled_funding_bp'), 'premium_bp': dv.get('premium_bp'), 'oi_usd': dv.get('oi_usd')})
            feat.update(historical_derivatives(sym, 1))
        if btc.get('ret_1h') is not None and feat.get('ret_1h') is not None:
            feat['rel_btc_1h'] = feat['ret_1h'] - btc['ret_1h']
        if btc.get('ret_24h') is not None and feat.get('ret_24h') is not None:
            feat['rel_btc_24h'] = feat['ret_24h'] - btc['ret_24h']
        row[sym] = feat
    return row


def cycle():
    row = snapshot()
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print('feature snapshot', row['ts'], flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('feature builder err', repr(e), flush=True)
        time.sleep(300)


if __name__ == '__main__':
    main()
