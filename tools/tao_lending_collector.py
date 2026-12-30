"""TAO lending telemetry collector — taoswap public API.
Tracks whether V601/V602 leverage is becoming real value accrual or just high-turnover experimentation.
"""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-lending.jsonl';LOCK=f'{BASE}/tao-lending.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def get(ep):
 req=urllib.request.Request('https://api.taoswap.org/v1/lending/'+ep,headers={'User-Agent':'Mozilla/5.0'})
 return json.load(urllib.request.urlopen(req,timeout=15))
def rao(x):
 try:return int(x)/1e9
 except Exception:return None
def cycle():
 ov=get('overview/')
 try:daily=get('stats/daily/').get('results',[])[-1]
 except Exception:daily={}
 rec={'ts':datetime.now(timezone.utc).isoformat(),'as_of_time':ov.get('as_of_time'),'as_of_block':ov.get('as_of_block'),
      'switches':ov.get('switches'),'open_positions':(ov.get('open') or {}).get('positions'),'open_holders':(ov.get('open') or {}).get('holders'),
      'open_proceeds_tao':rao((ov.get('open') or {}).get('proceeds')),'open_collateral_tao':rao((ov.get('open') or {}).get('collateral')),
      'alltime_positions':(ov.get('all_time') or {}).get('positions'),'alltime_interest_burned_tao':rao((ov.get('all_time') or {}).get('interest_burned')),
      'shorts_open':(ov.get('shorts') or {}).get('open'),'buy_longs_open':(ov.get('buy_longs') or {}).get('open'),
      'buy_longs_opened':(ov.get('buy_longs') or {}).get('opened'),'buy_longs_interest_burned_tao':rao((ov.get('buy_longs') or {}).get('interest_burned')),
      'daily_date':daily.get('date'),'daily_opens':daily.get('opens'),'daily_closes':daily.get('closes'),'daily_interest_burned_tao':rao(daily.get('interest_burned')),
      'daily_open_proceeds_eod_tao':rao(daily.get('open_proceeds_eod')),'daily_defaults':daily.get('defaulted'),'daily_expired':daily.get('expired')}
 try:
  pos=get('positions/?side=buy_long&page_size=100').get('results',[])
  openpos=[r for r in pos if not r.get('end')]
  lifts={};tot=0;latent=0;locked=0
  for r in openpos:
   v=int(r.get('lifted_tao') or 0)/1e9;lifts[r.get('holder')]=lifts.get(r.get('holder'),0)+v;tot+=v
   latent+=int(r.get('latent_pnl') or 0)/1e9;locked+=1 if r.get('locked_collateral') else 0
  rec['buy_long_open_principal_tao']=tot
  rec['buy_long_open_holders']=len(lifts)
  rec['buy_long_top_holder_share_pct']=(max(lifts.values())/tot*100) if tot and lifts else None
  rec['buy_long_latent_pnl_tao']=latent
  rec['buy_long_locked_count']=locked
 except Exception as e:rec['buy_long_position_error']=repr(e)
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('tao lending',rec['open_positions'],rec['open_proceeds_tao'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('tao lending err',repr(e),flush=True)
  time.sleep(600)
