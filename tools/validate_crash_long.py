"""Extended severe-crash validation over deeper hourly history.
Research utility; writes 02_RESEARCH/crash-excess-long-validation.json.
"""
import sys,statistics,json,os,time
sys.path.insert(0,os.path.dirname(__file__))
from scan import get
from candle_cache import hist as cached_hist
from scipy.stats import ttest_1samp
SYMS=['BTC','ETH','SOL','SUI','NEAR','TAO','ZEC','VVV','ALGO','STRK']
def fetch_hist(sym,pages=10,limit=300):
 out=[];after=None
 for _ in range(pages):
  url=f'https://www.okx.com/api/v5/market/history-candles?instId={sym}-USDT&bar=1H&limit={limit}'
  if after:url+='&after='+str(after)
  try:d=get(url).get('data',[])
  except Exception as e:
   print('fetch err',sym,e);break
  if not d:break
  out.extend(d);after=min(int(x[0]) for x in d)
 return {int(c[0]):{'c':float(c[4]),'h':float(c[2]),'l':float(c[3])} for c in out}
def run():
 px={s:cached_hist(s,'1H',pages=10,limit=300) for s in SYMS};print({s:len(px[s]) for s in SYMS})
 btc=px['BTC'];alts=[s for s in SYMS if s!='BTC']
 rows=[]
 for sym in alts:
  ts=sorted(px[sym])
  for t in ts:
   if t-24*3600000 in px[sym] and t+24*3600000 in px[sym] and t in btc and t+24*3600000 in btc:
    prior=(px[sym][t]['c']/px[sym][t-24*3600000]['c']-1)*100
    if prior<=-10:
     raw=(px[sym][t+24*3600000]['c']/px[sym][t]['c']-1)*100;bf=(btc[t+24*3600000]['c']/btc[t]['c']-1)*100
     rows.append({'sym':sym,'ts':t,'prior24_pct':prior,'raw_pct':raw,'btc_f24_pct':bf,'excess_pct':raw-bf})
 # same-asset cluster within24h, and cross-asset market clusters
 rows=sorted(rows,key=lambda r:(r['sym'],r['ts']))
 ac=[]
 for r in rows:
  if not ac or r['sym']!=ac[-1][0]['sym'] or r['ts']-ac[-1][-1]['ts']>24*3600000:ac.append([r])
  else:ac[-1].append(r)
 rows2=sorted(rows,key=lambda r:r['ts']);xc=[]
 for r in rows2:
  if not xc or r['ts']-xc[-1][-1]['ts']>24*3600000:xc.append([r])
  else:xc[-1].append(r)
 def st(vals):
  return {'n':len(vals),'mean':round(statistics.mean(vals),3),'med':round(statistics.median(vals),3),'win':round(sum(x>0 for x in vals)/len(vals),3),'t':round(float(ttest_1samp(vals,0).statistic),2),'p':round(float(ttest_1samp(vals,0).pvalue),5)} if vals else {'n':0}
 out={'raw':st([r['excess_pct'] for r in rows]),'asset_cluster_first':st([c[0]['excess_pct'] for c in ac]),'crossasset_cluster_avg':st([statistics.mean([r['excess_pct'] for r in c]) for c in xc]),'n_raw':len(rows),'n_asset_clusters':len(ac),'n_crossasset_clusters':len(xc),'asset_stats':{s:st([r['excess_pct'] for r in rows if r['sym']==s]) for s in alts},'rows':rows}
 json.dump(out,open('02_RESEARCH/crash-excess-long-validation.json','w'),indent=1)
 print(json.dumps({k:v for k,v in out.items() if k not in ['rows','asset_stats']},indent=1))
 print('asset stats',json.dumps(out['asset_stats'],indent=1))
if __name__=='__main__':run()
