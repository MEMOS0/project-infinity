"""Bitcoin miner health collector — difficulty retarget and hashrate trend for structural regime detection."""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/miner-health.jsonl';LOCK=f'{BASE}/miner-health.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def get(u):return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read())
def cycle():
 diff=get('https://mempool.space/api/v1/difficulty-adjustment')
 hr=get('https://mempool.space/api/v1/mining/hashrate/1m').get('hashrates',[])
 rec={'ts':datetime.now(timezone.utc).isoformat(),'progress_pct':diff.get('progressPercent'),'estimated_change_pct':diff.get('difficultyChange'),'previous_retarget_pct':diff.get('previousRetarget'),'remaining_blocks':diff.get('remainingBlocks')}
 if hr:
  vals=[x.get('avgHashrate') for x in hr if x.get('avgHashrate')]
  rec['latest_hashrate_ehs']=vals[-1]/1e18
  if len(vals)>=7:rec['hashrate_7d_change_pct']=(vals[-1]/vals[-7]-1)*100
  if len(vals)>=30:rec['hashrate_30d_change_pct']=(vals[-1]/vals[0]-1)*100
 open(OUT,'a').write(json.dumps(rec)+'\n')
 print('miner health',rec,flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('miner health err',repr(e),flush=True)
  time.sleep(3600)
