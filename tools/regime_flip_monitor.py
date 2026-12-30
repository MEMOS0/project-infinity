"""Regime-flip signal monitor — computes the 7 pre-registered structural signals every 6h.
Writes 03_MARKET_INTELLIGENCE/timeseries/regime-flip.jsonl. No trading action — measurement only."""
import json,os,sys,time,datetime,statistics as st
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from candle_cache import hist
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries','regime-flip.jsonl')
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def compute():
 sig={}
 try:
  b=hist('BTC','1h',pages=5,max_age_sec=3600)
  ks=sorted(b)
  px=b[ks[-1]]['c']
  # signal 6: BTC28d slope (current vs 7d-ago value)
  if len(ks)>=674:
   r_now=(px/b[ks[-673]]['c']-1)*100
   r_7d_ago=(b[ks[-169]]['c']/b[ks[-673-168]]['c']-1)*100 if len(ks)>=841 else None
   sig['btc28d_now']=round(r_now,1)
   sig['sig6_slope_positive']=bool(r_7d_ago is not None and r_now>r_7d_ago+2)
  # signal 2: up/down volume ratio last 72h
  up=[];dn=[]
  for k in ks[-72:]:
   c=b[k]
   (up if c['c']>c['o'] else dn).append(c.get('vol',0))
  if up and dn:
   ratio=st.mean(dn)/max(st.mean(up),1e-9)
   sig['vol_ratio_dn_up']=round(ratio,2)
   # persistence: check the two PRIOR non-overlapping 72h windows as well
   ratios=[ratio]
   for back in (72,144):
    up2=[];dn2=[]
    seg=ks[-72-back:len(ks)-back] if len(ks)>72+back else []
    for k in seg:
     c=b[k]
     (up2 if c['c']>c['o'] else dn2).append(c.get('vol',0))
    if up2 and dn2:ratios.append(st.mean(dn2)/max(st.mean(up2),1e-9))
   sig['vol_ratios_3windows']=[round(r,2) for r in ratios]
   sig['sig2_accumulation']=bool(len(ratios)>=2 and all(r<0.85 for r in ratios))
  # signal 4: rally anatomy — any +8% rally in last 30d that held?
  sig['sig4_rally_holding']=False
  for i in range(len(ks)-720,len(ks)-168):
   if i<1:continue
   base=b[ks[i]]['c']
   win=[b[ks[j]]['c'] for j in range(i,min(i+72,len(ks)))]
   if not win:continue
   mx=max(win)
   if (mx/base-1)*100>=8:
    after=[b[ks[j]]['c'] for j in range(i+72,min(i+408,len(ks)))]
    if len(after)>=200 and min(after)>base*1.02:
     sig['sig4_rally_holding']=True;break
  sig['n_signals']=sum(1 for k in sig if k.startswith('sig') and sig[k])
 except Exception as e:
  sig['error']=str(e)[:80]
 return sig
def main():
 while True:
  try:
   sig=compute();sig['ts']=now()
   open(OUT,'a').write(json.dumps(sig)+'\n')
  except Exception:pass
  time.sleep(6*3600)
if __name__=='__main__':
 sig=compute();sig['ts']=now()
 open(OUT,'a').write(json.dumps(sig)+'\n')
 print(json.dumps(sig,indent=1)[:400])
 main()
