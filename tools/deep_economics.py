"""Deep-history hedged-pair economics — correct xs-space path analysis.
The hedged construction lives/dies by xs excursion, not raw price excursion."""
import json, os, statistics

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'candle-cache-deep')
STUDY = os.path.join(DIR, '02_RESEARCH', 'deep-history-violence-study.json')

def load(sym):
    return {c['ts']: c for c in json.load(open(os.path.join(CACHE, f'{sym}-1H-deep.json')))}

def run():
    d = json.load(open(STUDY))
    eps = d['episodes']
    btc = load('BTC')
    series = {}
    LEV = 5
    COST = 1.8  # % of margin per roundtrip (4 legs + slippage)
    results = {}
    for catstop in [None, -10, -6]:
        rets = []
        stopped = 0
        liq = 0
        for e in eps:
            if e['h24_xs'] is None:
                continue
            sym = e['sym']
            if sym not in series:
                series[sym] = load(sym)
            rows = series[sym]
            # xs path hour by hour for 24h after print close
            xspath = []
            t0 = e['ts']
            base_alt = None; base_btc = None
            for k in range(0, 25):
                ts = t0 + k*3600*1000
                a = rows.get(ts); b = btc.get(ts)
                if not a or not b:
                    continue
                if base_alt is None:
                    base_alt = a['c']; base_btc = b['c']
                # use lows for adverse excursion of the long leg, btc high for adverse of hedge — crude: use closes for ratio
                xspath.append((a['c']/base_alt) / (b['c']/base_btc) - 1)
            if len(xspath) < 20:
                continue
            minxs = min(xspath) * 100
            finalxs = xspath[-1] * 100
            if catstop is not None and minxs <= catstop:
                r = catstop * LEV - COST
                stopped += 1
            else:
                r = finalxs * LEV - COST
            # pair liquidation approximation: xs move against us by 100/LEV percent wipes margin
            if minxs <= -100/LEV:
                liq += 1
            rets.append(r)
        n = len(rets)
        lbl = f'catstop {catstop}' if catstop else 'no-stop'
        results[lbl] = dict(n=n, mean=round(statistics.mean(rets),2), median=round(statistics.median(rets),2), win=round(sum(1 for x in rets if x>0)/n*100), stopped=stopped, liq=liq)
        print(lbl, results[lbl])
    json.dump(results, open(os.path.join(DIR,'02_RESEARCH','deep-economics.json'),'w'), indent=1)

if __name__ == '__main__':
    run()
