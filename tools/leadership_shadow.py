"""Cross-sectional leadership shadow logger.
Logs top-2 5d relative-strength leaders hourly and later labels forward 3d BTC-adjusted outcomes.
Telemetry only; overlapping observations are not independent evidence.
"""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles, get
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/leadership-shadow.jsonl'
LOCK_PATH=f'{BASE}/leadership-shadow.lock'
SYMS=['ETH','SOL','SUI','NEAR','TAO','ZEC','VVV','STRK','PEPE','ALGO']
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def cmap(sym):
 try:
  out=[];after=None
  for _ in range(2):
   url=f'https://www.okx.com/api/v5/market/history-candles?instId={sym}-USDT&bar=1H&limit=200'
   if after:url+='&after='+str(after)
   d=get(url).get('data',[])
   if not d:break
   out.extend(d);after=min(int(x[0]) for x in d)
  return {int(c[0])//1000:{'c':float(c[4])} for c in out}
 except Exception:return {}
def load():
 try:return [json.loads(l) for l in open(OUT) if l.strip()]
 except:return []
def cycle():
 rows=load();btc=cmap('BTC')
 # label matured rows after 1h/4h/24h/3d
 for r in rows:
  sym=r['sym'];cm=cmap(sym)
  for hh in [1,4,24,72]:
   key=f'fwd{hh}h_btc_adj_pct' if hh!=72 else 'fwd3d_btc_adj_pct'
   rawkey=f'fwd{hh}h_raw_pct' if hh!=72 else 'fwd3d_raw_pct'
   if key in r:continue
   target=r['ts_epoch']+hh*3600
   if target in cm and r['ts_epoch'] in cm and target in btc and r['ts_epoch'] in btc:
    raw=(cm[target]['c']/cm[r['ts_epoch']]['c']-1)*100
    bf=(btc[target]['c']/btc[r['ts_epoch']]['c']-1)*100
    r[rawkey]=raw;r[key]=raw-bf
  if 'fwd3d_btc_adj_pct' in r:r['status']='matured'
 # emit one row per asset per UTC hour if it is top2
 cms={s:cmap(s) for s in SYMS};rets={}
 if btc:
  latest=max(btc);start=latest-120*3600
  if start in btc and not any(r.get('ts_epoch')==latest for r in rows):
   br=(btc[latest]['c']/btc[start]['c']-1)*100
   for s,cm in cms.items():
    if latest in cm and start in cm:rets[s]=(cm[latest]['c']/cm[start]['c']-1)*100-br
   if len(rets)>=5:
    top=sorted(rets,key=rets.get,reverse=True)[:2]
    for s in top:
     rows.append({'ts':datetime.now(timezone.utc).isoformat(),'ts_epoch':latest,'sym':s,'rel5d_pct':rets[s],'price':cms[s][latest]['c'],'rank':top.index(s)+1,'status':'open-shadow','note':'top2 cross-sectional 5d leader; overlapping hourly telemetry'})
 with open(OUT,'w') as f:
  for r in rows:f.write(json.dumps(r)+'\n')
 print('leadership shadow rows',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('leadership shadow err',repr(e),flush=True)
  time.sleep(1800)
