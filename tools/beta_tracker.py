"""Beta tracker — measurement instrumentation (no strategy impact).
Computes rolling per-asset beta vs BTC from hourly returns (200h window).
Jan-5 architecture input: hedge ratios must come from measured betas, not assumptions."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'beta-snapshots.jsonl')
SYMS = ['ETH','SOL','TAO','STRK','NEAR','ALGO','ZEC','ATOM','PEPE','FIL','ADA','AVAX','DOT','SUI','LINK','DOGE','XLM','UNI']

def compute_beta(sym, window=200):
    alt = candles(sym, '1h', window + 2)
    btc = candles('BTC', '1h', window + 2)
    if not alt or not btc or len(alt) < 50 or len(btc) < 50:
        return None
    bmap = {c['ts']: c['c'] for c in btc}
    pairs = []
    for i in range(1, len(alt)):
        ts = alt[i]['ts']
        if ts in bmap and alt[i-1]['ts'] in bmap:
            r_alt = alt[i]['c'] / alt[i-1]['c'] - 1
            r_btc = bmap[ts] / bmap[alt[i-1]['ts']] - 1
            pairs.append((r_btc, r_alt))
    if len(pairs) < 40:
        return None
    mb = sum(p[0] for p in pairs) / len(pairs)
    ma = sum(p[1] for p in pairs) / len(pairs)
    cov = sum((p[0]-mb)*(p[1]-ma) for p in pairs) / len(pairs)
    var = sum((p[0]-mb)**2 for p in pairs) / len(pairs)
    if var == 0:
        return None
    beta = cov / var
    # correlation for hedge-quality estimate
    sa = (sum((p[1]-ma)**2 for p in pairs) / len(pairs)) ** 0.5
    sb = var ** 0.5
    corr = cov / (sa * sb) if sa * sb else 0
    return round(beta, 3), round(corr, 3), len(pairs)

def run_once():
    row = {'ts': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), 'betas': {}}
    for s in SYMS:
        try:
            r = compute_beta(s)
            if r:
                row['betas'][s] = {'beta': r[0], 'corr': r[1], 'n': r[2]}
        except Exception:
            pass
    if not row['betas']:
        print('no betas computed'); return
    hour_key = row['ts'][:13]
    if os.path.exists(OUT):
        for l in open(OUT, encoding='utf-8', errors='replace'):
            try:
                if json.loads(l)['ts'][:13] == hour_key:
                    print('already logged'); return
            except Exception:
                pass
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row) + '\n')
    print('betas:', {k: v['beta'] for k, v in sorted(row['betas'].items())})

if __name__ == '__main__':
    run_once()
