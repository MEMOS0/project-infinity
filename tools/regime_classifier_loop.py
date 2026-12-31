"""Regime classifier — measurement instrumentation (no strategy impact).
Logs hourly regime state: cascade / churn / mixed, with component features.
Enables retroactive regime-splitting of all forward outcomes.
Validated Dec-31: edge lives in churn, absent in cascade."""
import json, os, sys, time, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'regime-state.jsonl')
SYMS = ['ETH','SOL','TAO','STRK','NEAR','ALGO','ZEC','ATOM']

def classify():
    data = {}
    for s in ['BTC'] + SYMS:
        try:
            data[s] = candles(s, '1h', 30)
        except Exception:
            return None
    rets4 = []; rets24 = []
    for s in SYMS:
        d = data.get(s)
        if not d or len(d) < 25:
            continue
        rets4.append(100 * (d[-1]['c'] / d[-5]['c'] - 1))
        rets24.append(100 * (d[-1]['c'] / d[-25]['c'] - 1))
    btc = data['BTC']
    btcr4 = 100 * (btc[-1]['c'] / btc[-5]['c'] - 1)
    if len(rets4) < 6 or len(rets24) < 6:
        return None
    disp24 = max(rets24) - min(rets24)
    agree = abs(sum(1 for r in rets4 if r > 0) / len(rets4) - 0.5) * 2
    if abs(btcr4) > 2 and agree > 0.7:
        regime = 'cascade'
    elif disp24 > 15:
        regime = 'churn'
    else:
        regime = 'mixed'
    return {
        'ts': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
        'regime': regime, 'btc_r4': round(btcr4, 2),
        'disp24': round(disp24, 2), 'agree': round(agree, 2),
    }

def run_once():
    row = classify()
    if row is None:
        print('insufficient data'); return
    # dedupe by hour
    hour_key = row['ts'][:13]
    if os.path.exists(OUT):
        for l in open(OUT, encoding='utf-8', errors='replace'):
            try:
                if json.loads(l)['ts'][:13] == hour_key:
                    print('already logged this hour'); return
            except Exception:
                pass
    with open(OUT, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row) + '\n')
    print('regime:', row['regime'], 'btc_r4', row['btc_r4'], 'disp24', row['disp24'], 'agree', row['agree'])

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'loop':
        while True:
            try:
                run_once()
            except Exception as e:
                print('regime err', repr(e), flush=True)
            time.sleep(1800)
    else:
        run_once()
