# Collect compact Taoswap subnet-market snapshots for TAO ecosystem intelligence.
import requests,json,time,sys,os,statistics
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-subnets.jsonl';LOCK=f'{BASE}/tao-subnets.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
FIELDS=['id','name','price','moving_price','price_evolution_h_1','price_evolution_h_24','price_evolution_d_7','market_cap','fdv','fdv_usd','total_supply','emission_value','emission_percent','tao_in_emission','alpha_lifted','depth_up_2pct_usd','depth_down_2pct_usd','depth_up_5pct_usd','depth_down_5pct_usd','volume_24h_usd','holders_count','hhi_normalized','active_miners','total_alpha_burned','root_in_pool','alpha_in_pool','alpha_outstanding','inflow','outflow','registration_cost']
def cycle():
 d=requests.get('https://api.taoswap.org/subnets',timeout=25).json();rows=d.get('results',d if isinstance(d,list) else [])
 subs=[]
 for r in rows:
  subs.append({k:r.get(k) for k in FIELDS})
 nums=[x for x in subs if x.get('price') is not None]
 rec={'ts':datetime.now(timezone.utc).isoformat(),'n':len(subs),'aggregate':{
  'positive_h1_share':sum((x.get('price_evolution_h_1') or 0)>0 for x in nums)/len(nums) if nums else None,
  'positive_h24_share':sum((x.get('price_evolution_h_24') or 0)>0 for x in nums)/len(nums) if nums else None,
  'median_h24_pct':statistics.median([x.get('price_evolution_h_24') for x in nums if x.get('price_evolution_h_24') is not None]) if nums else None,
  'total_alpha_lifted':sum(x.get('alpha_lifted') or 0 for x in nums),
  'total_volume24h_usd':sum(x.get('volume_24h_usd') or 0 for x in nums),
  'total_depth_down2_usd':sum(x.get('depth_down_2pct_usd') or 0 for x in nums),
  'total_depth_up2_usd':sum(x.get('depth_up_2pct_usd') or 0 for x in nums),
 },'subnets':subs}
 with open(OUT,'a') as f:f.write(json.dumps(rec,separators=(',',':'))+'\n')
 print('tao subnets',len(subs),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('tao subnet collector err',repr(e),flush=True)
  time.sleep(600)
