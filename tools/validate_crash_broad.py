"""Broad-universe severe-crash validation to reduce asset-selection bias."""
import sys,statistics,json,os
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist as cached_hist
from scipy.stats import ttest_1samp
SYMS=['BTC','ETH','SOL','XRP','DOGE','ADA','LINK','LTC','BCH','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI']
def run():
 px={s:cached_hist(s,'1H',pages=10,limit=300) for s in SYMS};print({s:len(px[s]) for s in SYMS})
 btc=px['BTC'];alts=[s for s in SYMS if s!='BTC'];rows=[]
 for sym in alts:
  for t in sorted(px[sym]):
   if t-24*3600000 in px[sym] and t+24*3600000 in px[sym] and t in btc and t+24*3600000 in btc and t-28*24*3600000 in btc:
    prior=(px[sym][t]['c']/px[sym][t-24*3600000]['c']-1)*100
    if prior<=-10:
     raw=(px[sym][t+24*3600000]['c']/px[sym][t]['c']-1)*100;bf=(btc[t+24*3600000]['c']/btc[t]['c']-1)*100
     btc28=(btc[t]['c']/btc[t-28*24*3600000]['c']-1)*100
     rows.append({'sym':sym,'ts':t,'prior24_pct':prior,'raw_pct':raw,'btc_f24_pct':bf,'excess_pct':raw-bf,'btc28':btc28})
 # crossasset clusters
 rows2=sorted(rows,key=lambda r:r['ts']);xc=[]
 for r in rows2:
  if not xc or r['ts']-xc[-1][-1]['ts']>24*3600000:xc.append([r])
  else:xc[-1].append(r)
 def st(vals):return {'n':len(vals),'mean':round(statistics.mean(vals),3),'med':round(statistics.median(vals),3),'win':round(sum(x>0 for x in vals)/len(vals),3),'t':round(float(ttest_1samp(vals,0).statistic),2),'p':round(float(ttest_1samp(vals,0).pvalue),5)} if vals else {'n':0}
 bear=[r for r in rows if r['btc28']<0];bull=[r for r in rows if r['btc28']>=0]
 # cluster by regime
 def clusters(rs):
  cl=[]
  for r in sorted(rs,key=lambda z:z['ts']):
   if not cl or r['ts']-cl[-1][-1]['ts']>24*3600000:cl.append([r])
   else:cl[-1].append(r)
  return [statistics.mean([z['excess_pct'] for z in c]) for c in cl]
 out={'n_raw':len(rows),'raw':st([r['excess_pct'] for r in rows]),'bear_raw':st([r['excess_pct'] for r in bear]),'bull_raw':st([r['excess_pct'] for r in bull]),'bear_crossasset_clusters':st(clusters(bear)),'bull_crossasset_clusters':st(clusters(bull)),'asset_stats':{s:st([r['excess_pct'] for r in bear if r['sym']==s]) for s in alts},'rows':rows}
 json.dump(out,open('02_RESEARCH/crash-excess-broad-validation.json','w'),indent=1)
 print(json.dumps({k:v for k,v in out.items() if k not in ['rows','asset_stats']},indent=1));print(json.dumps(out['asset_stats'],indent=1))
if __name__=='__main__':run()
