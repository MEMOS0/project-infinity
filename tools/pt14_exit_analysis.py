# run once after PT14 exits fire (~20:00:54 UTC Dec-28): full post-mortem
import sys,json,time
sys.path.insert(0,'tools')
from scan import candles
d=json.load(open('09_PORTFOLIOS/Paper_Trading/PT14-ledger.json'))
t0=time.mktime(time.strptime('2026-12-28T08:00:54','%Y-%m-%dT%H:%M:%S'))
out={'computed_at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
rows=[]
for t in d.get('trades',[]):
    sym=t['sym'];entry=t['entry'];ex=t.get('exit')
    if not ex:continue
    cs=[c for c in candles(sym,'1m',720) if c['ts']>=t0]
    bx=candles('BTC','1m',2)[-1]['c']
    hi=max(c['h'] for c in cs);lo=min(c['l'] for c in cs)
    mfe=(hi/entry-1)*100;mae=(lo/entry-1)*100
    # counterfactual exits: 6h mark price
    t6=t0+6*3600
    c6=[c for c in cs if c['ts']<=t6]
    p6=c6[-1]['c'] if c6 else None
    abs_pct=(ex/entry-1)*100
    xs=abs_pct-(bx/t['btc_entry']-1)*100 if t.get('btc_entry') else None
    r={'sym':sym,'entry':entry,'exit':ex,'abs_pct':round(abs_pct,2),'xs_pp':round(xs,2) if xs is not None else None,
       'mfe_pct':round(mfe,2),'mae_pct':round(mae,2),'exit_reason':t.get('reason',''),
       'cf6h_pct':round((p6/entry-1)*100,2) if p6 else None,'n_min_candles':len(cs)}
    rows.append(r)
    print(sym,'abs',r['abs_pct'],'xs',r['xs_pp'],'MFE',r['mfe_pct'],'MAE',r['mae_pct'],'cf6h',r['cf6h_pct'],t.get('reason',''))
out['rows']=rows
json.dump(out,open('08_EXPERIMENTS/pt14-first-exit-analysis.json','w'),indent=1)
print('saved 08_EXPERIMENTS/pt14-first-exit-analysis.json')
