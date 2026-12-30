"""Incremental archive sampling of SubnetTaoInEmission around v603 FlowK regimes.
Saves after every block so partial evidence survives rate limits. One-off research script.
"""
from substrateinterface import SubstrateInterface
import json,time,os,statistics
OUT='02_RESEARCH/tao-flow-archive-emission-samples.json'
BLOCKS={'pre_k':[9816455,9816460,9816465],'k3000':[9816600,9816800,9817000],'k1000':[9817020,9817060,9817100]}
RAO=1e9
def keyint(x):return int(x.value if hasattr(x,'value') else x)
def intval(x):return int(x.value if hasattr(x,'value') else x)
def load():
 return json.load(open(OUT)) if os.path.exists(OUT) else {'samples':{}}
def save(d):json.dump(d,open(OUT,'w'),indent=2)
def main():
 s=SubstrateInterface(url='wss://archive.chain.opentensor.ai:443')
 d=load()
 for reg,bs in BLOCKS.items():
  for b in bs:
   key=str(b)
   if key in d['samples']:continue
   for attempt in range(6):
    try:
     print('sample',reg,b,'attempt',attempt+1,flush=True)
     h=s.get_block_hash(b);out={}
     for k,v in s.query_map(module='SubtensorModule',storage_function='SubnetTaoInEmission',block_hash=h,page_size=100):out[keyint(k)]=intval(v)
     d['samples'][key]={'regime':reg,'block':b,'emission_rao':out};save(d);print('saved',b,len(out),flush=True)
     break
    except Exception as e:
     print('err',b,repr(e)[:200],flush=True);time.sleep(45*(attempt+1))
   time.sleep(8)
 # summarize if enough rows
 rows=[]
 for reg in BLOCKS:
  samples=[d['samples'].get(str(b),{}).get('emission_rao') for b in BLOCKS[reg]]
  samples=[x for x in samples if x]
  if not samples:continue
  ns=set().union(*[set(x) for x in samples])
  for n in ns:
   if n==0:continue
   val=statistics.mean((x or {}).get(str(n),(x or {}).get(n,0)) for x in samples)/RAO*7200
   rows.append({'netuid':n,'regime':reg,'emission_per_day':val})
 d['summary_rows']=rows;save(d);print('done samples',len(d['samples']),flush=True)
if __name__=='__main__':main()
