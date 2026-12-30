"""Non-overlapping validation of cross-sectional 5d relative-strength leadership.
Research utility only; output is written to 02_RESEARCH/relative-strength-nonoverlap-validation.json.
"""
import sys,statistics,json,os
sys.path.insert(0, os.path.dirname(__file__))
from scan import get
from scipy.stats import ttest_1samp,ttest_rel
SYMS=['BTC','ETH','SOL','SUI','NEAR','TAO','ZEC','VVV','ALGO','STRK']
def hist(sym,pages=3,limit=300):
 out=[];after=None
 for _ in range(pages):
  url=f'https://www.okx.com/api/v5/market/history-candles?instId={sym}-USDT&bar=1D&limit={limit}'
  if after:url+='&after='+str(after)
  try:d=get(url).get('data',[])
  except Exception:break
  if not d:break
  out.extend(d);after=min(int(x[0]) for x in d)
 return {int(c[0]):{'c':float(c[4])} for c in out}
def run():
 px={s:hist(s) for s in SYMS};common=set.intersection(*[set(v) for v in px.values()]);ts=sorted(common)
 rows=[];last_i=-999;alts=[s for s in SYMS if s!='BTC']
 for i,t in enumerate(ts):
  if i<5 or i+3>=len(ts) or i-last_i<3:continue
  rets=[]
  for s in alts:
   r5=px[s][ts[i]]['c']/px[s][ts[i-5]]['c']-1;f3=px[s][ts[i+3]]['c']/px[s][ts[i]]['c']-1;rets.append((s,r5,f3))
  btf3=px['BTC'][ts[i+3]]['c']/px['BTC'][ts[i]]['c']-1;rets.sort(key=lambda x:x[1],reverse=True)
  top=rets[:2];bot=rets[-2:];mid=rets[2:-2]
  rows.append({'t':t,'top_excess':statistics.mean(x[2] for x in top)*100-btf3*100,'bot_excess':statistics.mean(x[2] for x in bot)*100-btf3*100,'mid_excess':statistics.mean(x[2] for x in mid)*100-btf3*100 if mid else 0,'top_syms':[x[0] for x in top]})
  last_i=i
 def st(v):return {'n':len(v),'mean':round(statistics.mean(v),3),'med':round(statistics.median(v),3),'win':round(sum(x>0 for x in v)/len(v),3)} if v else {'n':0}
 v=[r['top_excess'] for r in rows];m=[r['mid_excess'] for r in rows];b=[r['bot_excess'] for r in rows]
 half=len(rows)//2
 out={'rows':rows,'stats':{k:st([r[k] for r in rows]) for k in ['top_excess','mid_excess','bot_excess']},'half_split_top':{'first':st(v[:half]),'second':st(v[half:])},'ttests':{'top_vs_zero':{'t':float(ttest_1samp(v,0).statistic),'p':float(ttest_1samp(v,0).pvalue)},'top_vs_mid_paired':{'t':float(ttest_rel(v,m).statistic),'p':float(ttest_rel(v,m).pvalue)},'top_vs_bot_paired':{'t':float(ttest_rel(v,b).statistic),'p':float(ttest_rel(v,b).pvalue)}}}
 return out
if __name__=='__main__':
 out=run();print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=1));json.dump(out,open('02_RESEARCH/relative-strength-nonoverlap-validation.json','w'),indent=1)
