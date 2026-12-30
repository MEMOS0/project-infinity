# Watch primary-chain Subtensor runtime spec versions and log transitions.
import requests,json,time,sys,os
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/subtensor-runtime.jsonl';LOCK=f'{BASE}/subtensor-runtime.lock'
U='https://entrypoint-finney.opentensor.ai'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def rpc(m,p=[]):
 return requests.post(U,json={'id':1,'jsonrpc':'2.0','method':m,'params':p},timeout=15).json()['result']
def read():
 head=rpc('chain_getHeader');n=int(head['number'],16);h=rpc('chain_getBlockHash',[n]);rv=rpc('state_getRuntimeVersion',[h])
 return {'ts':datetime.now(timezone.utc).isoformat(),'block':n,'block_hash':h,'spec_version':rv.get('specVersion'),'transaction_version':rv.get('transactionVersion'),'impl_version':rv.get('implVersion')}
def last():
 try:
  rows=[json.loads(x) for x in open(OUT) if x.strip()]
  return rows[-1] if rows else None
 except Exception:return None
def cycle():
 r=read();prev=last()
 if not prev or (r['spec_version'],r['transaction_version'])!=(prev.get('spec_version'),prev.get('transaction_version')) or not os.path.exists(OUT):
  r['changed_from']=None if not prev else {'spec_version':prev.get('spec_version'),'transaction_version':prev.get('transaction_version'),'block':prev.get('block'),'ts':prev.get('ts')}
  with open(OUT,'a') as f:f.write(json.dumps(r)+'\n')
  print('runtime transition/state',r,flush=True)
 with open(f'{BASE}/subtensor-runtime-health.json','w') as f:json.dump({'ts':datetime.now(timezone.utc).isoformat(),'ok':True,'spec_version':r['spec_version'],'block':r['block']},f)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('runtime watcher err',repr(e),flush=True)
  time.sleep(300)
