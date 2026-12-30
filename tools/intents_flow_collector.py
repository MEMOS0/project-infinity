# NEAR Intents route/partner composition collector: distinguishes generic stablecoin bridging from ZEC/privacy or SOL/ETH rotation flow
import json,os,sys,time,urllib.request,collections
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/intents-flow.jsonl';LOCK=f'{BASE}/intents-flow.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
URL='https://intents.datablock.pro/api/swaps?limit=200'
def get():
 req=urllib.request.Request(URL,headers={'User-Agent':'Mozilla/5.0'})
 return json.loads(urllib.request.urlopen(req,timeout=15).read())
def cycle():
 rows=get();total=sum(x.get('usd_in') or 0 for x in rows)
 routes=collections.Counter();rusd=collections.Counter();partners=collections.Counter();pusd=collections.Counter()
 chainin=collections.Counter();chainout=collections.Counter()
 for x in rows:
  rt=x.get('route') or '';usd=x.get('usd_in') or 0;routes[rt]+=1;rusd[rt]+=usd
  p=x.get('partner') or '(none)';partners[p]+=1;pusd[p]+=usd
  if '→' in rt:
   a,b=rt.split('→',1);chainin[a.strip()]+=usd;chainout[b.strip()]+=usd
 rec={'ts':datetime.now(timezone.utc).isoformat(),'n':len(rows),'total_usd':total,'success_pct':100*sum(x.get('status')=='SUCCESS' for x in rows)/len(rows) if rows else None,
      'route_count':dict(routes.most_common(15)),'route_usd':dict(rusd.most_common(15)),'partner_usd':dict(pusd.most_common(12)),
      'chain_in_usd':dict(chainin.most_common()),'chain_out_usd':dict(chainout.most_common()),
      'zec_in_usd':chainin.get('zec',0),'zec_out_usd':chainout.get('zec',0),'span_start':rows[-1].get('created_at') if rows else None,'span_end':rows[0].get('created_at') if rows else None,
      'top_swaps':sorted([{'usd':x.get('usd_in') or 0,'route':x.get('route'),'partner':x.get('partner'),'status':x.get('status'),'created_at':x.get('created_at')} for x in rows],key=lambda z:z['usd'],reverse=True)[:8]}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('intents flow',len(rows),round(total/1000,1),'k',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('intents flow err',repr(e),flush=True)
  time.sleep(300)
