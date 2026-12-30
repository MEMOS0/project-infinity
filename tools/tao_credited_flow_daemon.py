"""Credited flow daemon — one cheap state_call per cycle, exact projected values."""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-credited-flow.jsonl';LOCK=f'{BASE}/tao-credited-flow.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
RAO=1e9
def rpc(method,params):
 data=json.dumps({'id':1,'jsonrpc':'2.0','method':method,'params':params}).encode()
 r=urllib.request.urlopen(urllib.request.Request('https://entrypoint-finney.opentensor.ai',data=data,headers={'Content-Type':'application/json'}),timeout=30)
 return json.loads(r.read())
def compact(b,pos):
 first=b[pos];mode=first&3
 if mode==0:return first>>2,pos+1
 if mode==1:return int.from_bytes(b[pos:pos+2],'little')>>2,pos+2
 if mode==2:return int.from_bytes(b[pos:pos+4],'little')>>2,pos+4
 raise ValueError('big compact')
def cycle():
 res=rpc('state_call',['SubnetInfoRuntimeApi_get_all_credited_flow','0x'])['result']
 b=bytes.fromhex(res[2:]);ln,pos=compact(b,0);rows=[]
 for i in range(ln):
  n=int.from_bytes(b[pos:pos+2],'little');pos+=2
  net=int.from_bytes(b[pos:pos+16],'little',signed=True);pos+=16
  u=int.from_bytes(b[pos:pos+16],'little');pos+=16
  r=int.from_bytes(b[pos:pos+16],'little',signed=True);pos+=16
  rank=int.from_bytes(b[pos:pos+2],'little');pos+=2
  rows.append({'netuid':n,'net_tao':round(net/RAO,3),'unmatured_tao':round(u/2**64/RAO,3),'credited_tao':round(r/2**32/RAO,4),'flow_rank':rank})
 posn=[x for x in rows if x['credited_tao']>0]
 rec={'ts':datetime.now(timezone.utc).isoformat(),'n':len(rows),
      'agg_credited_tao':round(sum(x['credited_tao'] for x in rows),2),
      'n_positive':len(posn),'n_negative':sum(1 for x in rows if x['credited_tao']<0),
      'subnets':rows}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('credited flow',len(rows),'agg',rec['agg_credited_tao'],'pos',rec['n_positive'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('credited flow err',repr(e),flush=True)
  time.sleep(300)
