"""Direct primary-chain subnet flow/emission state collector.
Queries Subtensor storage maps directly; measures actual per-block emission allocation and flow variables.
"""
import json,os,sys,time
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-flow-state.jsonl';LOCK=f'{BASE}/tao-flow-state.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
RAO=1e9;FIX=2**64
def intval(x):
 try:return int(x.value if hasattr(x,'value') else x)
 except:return 0
def keyint(x):
 try:return int(x.value if hasattr(x,'value') else x)
 except:return 0
def fixed_tao(x):
 try:
  if isinstance(x,dict) and 'bits' in x:return x['bits']/FIX/RAO
 except:pass
 return 0.0
def qmap(s,fn):
 out={}
 try:
  for k,v in s.query_map(module='SubtensorModule',storage_function=fn):out[keyint(k)]=v.value if hasattr(v,'value') else v
 except Exception as e:print('qmap err',fn,repr(e),flush=True)
 return out
def cycle():
 from substrateinterface import SubstrateInterface
 s=SubstrateInterface(url='https://entrypoint-finney.opentensor.ai')
 block=s.get_block_number(s.get_chain_head())
 tao=qmap(s,'SubnetTAO');flownet=qmap(s,'FlowNet');flowu=qmap(s,'FlowUnmatured');taoflow=qmap(s,'SubnetTaoFlow');emin=qmap(s,'SubnetTaoInEmission')
 rows=[]
 for n in sorted(set(tao)|set(flownet)|set(emin)):
  if n==0:continue
  fu=flowu.get(n) or {}
  row={'netuid':n,'subnet_tao':intval(tao.get(n))/RAO,'flow_net_tao':intval(flownet.get(n))/RAO,'subnet_tao_flow_tao':intval(taoflow.get(n))/RAO,'tao_in_emission_rao':intval(emin.get(n)),'unmatured_withheld_tao':fixed_tao((fu or {}).get('withheld')),'pending_covers_tao':fixed_tao((fu or {}).get('covers')),'new_covers':(fu or {}).get('new_covers') if isinstance(fu,dict) else None}
  row['tao_in_emission_per_day']=row['tao_in_emission_rao']/RAO*7200
  row['unmatured_share_of_pool']=row['unmatured_withheld_tao']/row['subnet_tao'] if row['subnet_tao'] else None
  row['credited_flow_tao']=row['flow_net_tao']-row['unmatured_withheld_tao']
  row['credited_flow_share_of_pool']=row['credited_flow_tao']/row['subnet_tao'] if row['subnet_tao'] else None
  row['interpretation_caveat']='raw storage at last touch; not lazily projected to current block — use runtime API subnetInfo_getCreditedFlow for exact current values'
  rows.append(row)
 rec={'ts':datetime.now(timezone.utc).isoformat(),'block':block,'n':len(rows),'total_tao_in_emission_per_day':sum(r['tao_in_emission_per_day'] for r in rows),'subnets':rows}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('tao flow state',block,len(rows),round(rec['total_tao_in_emission_per_day'],1),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('tao flow state err',repr(e),flush=True)
  time.sleep(300)
