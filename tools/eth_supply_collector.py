"""Ethereum issuance/burn telemetry — ultrasound.money public API.
Tracks whether ETH value accrual is improving or remaining structurally weak.
"""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/eth-supply.jsonl';LOCK=f'{BASE}/eth-supply.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def get(url):
 return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=15))
def cycle():
 d=get('https://ultrasound.money/api/v2/fees/gauge-rates')
 rec={'ts':datetime.now(timezone.utc).isoformat()}
 for win in ['d1','d7','d30','since_merge']:
  x=d.get(win) or {}
  rec[win]={
   'burn_yearly_eth':(x.get('burn_rate_yearly') or {}).get('eth'),
   'issuance_yearly_eth':(x.get('issuance_rate_yearly') or {}).get('eth'),
   'supply_growth_yearly':x.get('supply_growth_rate_yearly'),
   'timestamp':x.get('timestamp')}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('eth supply',rec['d1']['supply_growth_yearly'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('eth supply err',repr(e),flush=True)
  time.sleep(1800)
