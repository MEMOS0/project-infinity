import json, sys, datetime
sys.path.insert(0,'tools')
from scan import candles

def verdict():
    out = {}
    for pt in ('PT11','PT12'):
        d = json.load(open(f'09_PORTFOLIOS/Experimental/{pt}.json'))
        rows = []
        for p in d['positions']:
            if p.get('status') != 'open': continue
            cc = candles(p['sym'], '1m', 3)
            cur = cc[-1]['c']
            ret = (cur/p['entry'] - 1)*100
            rows.append({'sym': p['sym'], 'entry': p['entry'], 'cur': cur, 'ret': round(ret,2)})
        mean = sum(r['ret'] for r in rows)/len(rows) if rows else 0
        out[pt] = {'positions': rows, 'mean_ret': round(mean,2)}
    diff = out['PT11']['mean_ret'] - out['PT12']['mean_ret']
    res = {'computed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'pt11_mean': out['PT11']['mean_ret'], 'pt12_mean': out['PT12']['mean_ret'],
           'spread_pp': round(diff,2),
           'verdict': 'PT11 (fresh extreme funding) WINS' if diff>0 else 'PT12 (control) WINS — funding edge not confirmed',
           'detail': out}
    open('08_EXPERIMENTS/pt11-pt12-verdict.json','w').write(json.dumps(res, indent=1))
    print('PT11 mean:', out['PT11']['mean_ret'], '| PT12 mean:', out['PT12']['mean_ret'], '| spread:', round(diff,2), 'pp')
    print(res['verdict'])
if __name__=='__main__':
    verdict()
