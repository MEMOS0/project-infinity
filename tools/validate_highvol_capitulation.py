"""Reproducible R-017 systemic high-volume capitulation backtest. Hypothesis-generating only."""
import sys,statistics
sys.path.insert(0,'tools')
from candle_cache import hist
SYMS=['BTC','ETH','SOL','SUI','TAO','ZEC','NEAR','PEPE','STRK','ALGO','VVV','XRP','DOGE','ADA','BCH','DOT','UNI','LINK','LTC','AVAX']
allcm={}
for s in SYMS:
 try:allcm[s]=hist(s,'1H',pages=1)
 except:pass
btc=allcm['BTC'];H=3600000
rows=[]
for sym,cm in allcm.items():
 ts=sorted(cm)
 for t in ts:
  if t-24*H not in cm or t-4*H not in cm or t-672*H not in cm:continue
  c=cm[t];ret4=(c['c']/cm[t-4*H]['c']-1)*100
  if not(ret4<-1.5 and c['c']<c['o']):continue
  vols=[cm[x]['vol'] for x in ts if t-24*H<=x<t]
  if len(vols)<12:continue
  vz=(c['vol']-statistics.mean(vols))/(statistics.pstdev(vols) or 1e-12)
  if vz<0.5:continue
  btc28=(btc[t]['c']/btc[t-672*H]['c']-1)*100
  if btc28>=0:continue
  # stress breadth rolling24
  pri=[]
  for osym,om in allcm.items():
   if osym!=sym and t in om and t-24*H in om:pri.append((om[t]['c']/om[t-24*H]['c']-1)*100)
  stress=sum(p<=-5 for p in pri)
  if stress<8:continue
  row={'sym':sym,'ts':t,'stress':stress}
  ok=True
  for h in [1,2,4,8,12,18,24,36,48]:
   if t+h*H in cm and t+h*H in btc:
    row[f'x{h}']=(cm[t+h*H]['c']/c['c']-1)*100-(btc[t+h*H]['c']/btc[t]['c']-1)*100
   else:ok=False
  if ok:rows.append(row)
# thin per asset24h then cluster same hour
sel=[]
for sym in set(r['sym'] for r in rows):
 last=-10**18
 for r in sorted([x for x in rows if x['sym']==sym],key=lambda z:z['ts']):
  if r['ts']-last>=24*H:sel.append(r);last=r['ts']
cl={}
for r in sel:cl.setdefault(r['ts'],[]).append(r)
# 72h episode thinning
ordered=sorted(cl);chosen=[];last=-10**18
for t in ordered:
 if t-last>=72*H:chosen.append(t);last=t
print('episodes',len(chosen),'rows',sum(len(cl[t]) for t in chosen))
for h in [1,2,4,8,12,18,24,36,48]:
 vals=[statistics.mean([r[f'x{h}'] for r in cl[t]]) for t in chosen]
 print(h,'mean',round(statistics.mean(vals),2),'med',round(statistics.median(vals),2),'win',round(sum(v>0 for v in vals)/len(vals),2),'min',round(min(vals),2),'max',round(max(vals),2))
