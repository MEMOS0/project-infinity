"""Snapshot accurate Taoswap open lending positions by side/netuid/duration.
Open-interest evidence is cleaner than raw openings because atomic churn is excluded by status=open.
"""
import json,os,sys,time,urllib.request,collections
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-lending-open-interest.jsonl';LOCK=f'{BASE}/tao-lending-open-interest.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
UA={'User-Agent':'Mozilla/5.0'}
def get(url):
 req=urllib.request.Request(url,headers=UA);return json.load(urllib.request.urlopen(req,timeout=20))
def parse_ts(s):
 try:return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
 except:return 0
def rao(x):
 try:return int(x or 0)/1e9
 except:return 0.0
def subnet_prices():
 try:
  rows=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/tao-subnets.jsonl') if l.strip()]
  return {x['id']:x.get('price') for x in rows[-1].get('subnets',[])}
 except Exception:return {}

def fetch(side):
 out=[]
 for page in [1]:
  j=get(f'https://api.taoswap.org/v1/lending/positions/?side={side}&status=open&page_size=100&page={page}')
  out.extend(j.get('results',[]))
 return out
def bucket(age):
 if age<300:return 'lt5m'
 if age<3600:return '5m_1h'
 if age<86400:return '1h_24h'
 return 'gt24h'
def cycle():
 now=time.time();rec={'ts':datetime.now(timezone.utc).isoformat()};prices=subnet_prices()
 for side in ['short','buy_long']:
  rows=fetch(side)
  agg={'count':len(rows),'lifted_tao':sum(rao(r.get('lifted_tao')) for r in rows),'collateral_tao':sum((rao(r.get('collateral')) if side=='short' else rao(r.get('collateral'))*(prices.get(r.get('netuid')) or 0)) for r in rows),'collateral_unit_note':'short collateral is TAO; buy_long collateral is alpha-denominated converted to TAO using latest subnet alpha prices','latent_pnl_tao':sum(rao(r.get('latent_pnl')) for r in rows),'interest_burned_tao':sum(rao(r.get('interest_burned')) for r in rows)}
  bynet=collections.defaultdict(lambda:{'count':0,'lifted_tao':0,'collateral_tao':0,'latent_pnl_tao':0})
  byage=collections.defaultdict(lambda:{'count':0,'lifted_tao':0})
  holders=collections.Counter()
  for r in rows:
   n=str(r.get('netuid'));lt=rao(r.get('lifted_tao'));col=rao(r.get('collateral'));pnl=rao(r.get('latent_pnl'))
   bynet[n]['count']+=1;bynet[n]['lifted_tao']+=lt;bynet[n]['collateral_tao']+=col if side=='short' else rao(r.get('collateral'))*(prices.get(r.get('netuid')) or 0);bynet[n]['latent_pnl_tao']+=pnl
   b=bucket(now-parse_ts(r.get('opened_time','')));byage[b]['count']+=1;byage[b]['lifted_tao']+=lt
   holders[r.get('holder')]+=1
  agg['by_netuid_top']=sorted(([int(k),round(v['lifted_tao'],3),v['count'],round(v['collateral_tao'],3),round(v['latent_pnl_tao'],3)] for k,v in bynet.items()),key=lambda x:-x[1])[:12]
  agg['by_age']={k:{'count':v['count'],'lifted_tao':round(v['lifted_tao'],3)} for k,v in byage.items()}
  agg['unique_holders']=len(holders);agg['top_holder_counts']=holders.most_common(5)
  rec[side]=agg
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('lending oi',rec['short']['count'],round(rec['short']['lifted_tao'],1),rec['buy_long']['count'],round(rec['buy_long']['lifted_tao'],1),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('lending oi err',repr(e),flush=True)
  time.sleep(300)
