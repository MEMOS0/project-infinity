# Continuous Taoswap lending overview + visible same-block MEV share telemetry.
import requests,json,time,sys,os
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-lending-overview.jsonl';LOCK=f'{BASE}/tao-lending-overview.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def cycle():
 ov=requests.get('https://api.taoswap.org/v1/lending/overview/',timeout=20).json()
 try:nm=requests.get('https://api.taoswap.org/network-metrics/',timeout=20).json()
 except Exception:nm={}
 pos=requests.get('https://api.taoswap.org/v1/lending/positions/?page_size=100',timeout=20).json().get('results',[])
 closed=[r for r in pos if r.get('ended_block')]
 same=[r for r in closed if r.get('ended_block')==r.get('opened_block')]
 rec={'ts':datetime.now(timezone.utc).isoformat(),'as_of_block':ov.get('as_of_block'),'as_of_time':ov.get('as_of_time'),
 'open_positions':ov.get('open',{}).get('positions'),'open_holders':ov.get('open',{}).get('holders'),
 'open_proceeds_tao':int(ov.get('open',{}).get('proceeds') or 0)/1e9,'open_collateral_tao':int(ov.get('open',{}).get('collateral') or 0)/1e9,
 'interest_burned_alltime_tao':int(ov.get('all_time',{}).get('interest_burned') or 0)/1e9,
 'opened24h_shorts':ov.get('shorts',{}).get('opened_24h'),'ended24h_shorts':ov.get('shorts',{}).get('ended_24h'),
 'visible100_closed':len(closed),'visible100_sameblock':len(same),'visible100_sameblock_closed_share':len(same)/len(closed) if closed else None,
 'visible100_sameblock_proceeds_tao':sum(int(r.get('proceeds') or 0) for r in same)/1e9,
 'visible100_sameblock_pnl_tao':sum(int(r.get('pnl') or 0) for r in same)/1e9,'flow_gate_enabled':nm.get('flow_gate_enabled'),'spec_version':nm.get('spec_version'),'total_issuance_tao':nm.get('total_issuance_tao'),'tao_volume24h_usd':nm.get('volume_24h_usd')}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('tao lending overview',rec['open_positions'],rec['visible100_sameblock'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('lending overview err',repr(e),flush=True)
  time.sleep(600)
