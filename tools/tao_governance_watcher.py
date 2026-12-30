"""Watch Taoswap indexed blocks for root/multisig governance calls, especially AdminUtils parameter changes."""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-governance-events.jsonl';STATE=f'{BASE}/tao-governance-state.json';LOCK=f'{BASE}/tao-governance.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
UA={'User-Agent':'Mozilla/5.0'}
def getj(url):return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=15))
def flatten_calls(x,path=''):
 out=[]
 if isinstance(x,dict):
  mod=x.get('call_module') or x.get('module');fn=x.get('call_function') or x.get('call')
  if mod and fn:out.append({'path':path,'module':mod,'call':fn,'args':{a.get('name'):a.get('value') for a in x.get('call_args',[]) if isinstance(a,dict)}})
  for a in x.get('call_args',[]) or []:
   if isinstance(a,dict):out.extend(flatten_calls(a.get('value'),path+'/'+str(a.get('name'))))
  for key in ['call','value']:
   if key in x:out.extend(flatten_calls(x[key],path+'/'+key))
 elif isinstance(x,list):
  for i,v in enumerate(x):out.extend(flatten_calls(v,path+f'/{i}'))
 return out
def interesting(calls):
 return [c for c in calls if c['module'] in ['AdminUtils','Sudo','Multisig'] or str(c['call']).startswith('sudo_') or 'flow' in str(c['call']).lower()]
def cycle():
 st=json.load(open(STATE)) if os.path.exists(STATE) else {}
 latest=getj('https://api.taoswap.org/blocks/?page_size=1')
 res=latest.get('results')
 if isinstance(res,dict):row=list(res.values())[0]
 elif isinstance(res,list):row=res[0]
 else:row={}
 head=row.get('number') or row.get('block') or row.get('height') or row.get('id')
 if not head:return
 last=st.get('last_scanned',head-1)
 if head-last>80:last=head-80  # avoid API burst after downtime; recent governance matters most
 new=[]
 for b in range(last+1,head+1):
  try:
   j=getj(f'https://api.taoswap.org/blocks/{b}/extrinsics/')
   rows=j if isinstance(j,list) else j.get('results',j.get('extrinsics',[]))
   for x in rows:
    if x.get('module') not in ['Multisig','Sudo','AdminUtils']:continue
    h=x.get('hash') or x.get('extrinsic_hash')
    if not h:continue
    try:d=getj(f'https://api.taoswap.org/extrinsics/{h}/')
    except Exception:continue
    calls=interesting(flatten_calls(d.get('call_args',[])))
    if calls:
     new.append({'ts':datetime.now(timezone.utc).isoformat(),'block':b,'block_time':d.get('timestamp'),'hash':h,'outer':f"{x.get('module')}.{x.get('call')}",'signer':d.get('signer'),'success':d.get('success'),'calls':calls})
  except Exception:pass
  time.sleep(.02)
 if new:
  with open(OUT,'a') as f:
   for r in new:f.write(json.dumps(r)+'\n')
  print('tao governance events',len(new),flush=True)
 json.dump({'last_scanned':head,'updated':datetime.now(timezone.utc).isoformat()},open(STATE,'w'))
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('tao gov err',repr(e),flush=True)
  time.sleep(180)
