"""Multi-block historical comparison of direct subnet pool-side TAO emission around v603 FlowK changes.
Uses public archive endpoint; one-off measurement, not a daemon.
"""
from substrateinterface import SubstrateInterface
import json,statistics,time
s=SubstrateInterface(url='https://archive.chain.opentensor.ai')
RAO=1e9
def keyint(x):return int(x.value if hasattr(x,'value') else x)
def intval(x):return int(x.value if hasattr(x,'value') else x)
def qmap(fn,block):
 h=s.get_block_hash(block);out={}
 for k,v in s.query_map(module='SubtensorModule',storage_function=fn,block_hash=h):out[keyint(k)]=intval(v)
 return out
regimes={'pre_k':[9816455,9816460,9816465],'k3000':[9816600,9816800,9817000],'k1000':[9817020,9817060,9817100]}
data={}
for name,bs in regimes.items():
 data[name]={}
 for b in bs:
  print('query',name,b,flush=True)
  data[name][b]={'em':qmap('SubnetTaoInEmission',b),'tao':qmap('SubnetTAO',b)}
  time.sleep(1)
# average emission across sampled blocks; use latest pool depth in each regime
rows=[]
alln=sorted(set().union(*[set(x['em']) for d in data.values() for x in d.values()]))
for n in alln:
 if n==0:continue
 vals={}
 for reg in regimes:
  vals[reg]=statistics.mean([data[reg][b]['em'].get(n,0) for b in data[reg]])/RAO*7200
 pool=data['k1000'][9817100]['tao'].get(n,0)/RAO
 if sum(vals.values())<=0:continue
 rows.append({'netuid':n,**vals,'pool':pool,'ratio3000':vals['k3000']/vals['pre_k'] if vals['pre_k'] else None,'ratio1000':vals['k1000']/vals['pre_k'] if vals['pre_k'] else None,'fac3000':pool/(pool+3000) if pool else 0,'fac1000':pool/(pool+1000) if pool else 0})
summary={'regimes':regimes,'rows':rows}
for key in ['ratio3000','ratio1000']:
 z=[r for r in rows if r[key] is not None and r['pre_k']>0.01]
 fackey='fac3000' if key=='ratio3000' else 'fac1000'
 try:corr=statistics.correlation([r[fackey] for r in z],[r[key] for r in z])
 except:corr=None
 summary[key]={'n':len(z),'factor_ratio_corr':corr}
 for cond,name in [(lambda r:r[fackey]<.5,'shallow'),(lambda r:r[fackey]>.8,'deep')]:
  zz=[r[key] for r in z if cond(r)]
  if zz:summary[key][name]={'n':len(zz),'mean_ratio':statistics.mean(zz),'median_ratio':statistics.median(zz)}
for reg in regimes:summary[reg+'_total_per_day']=sum(statistics.mean([data[reg][b]['em'].get(n,0) for b in data[reg]]) for n in alln)/RAO*7200
open('02_RESEARCH/tao-flow-emission-multiblock.json','w').write(json.dumps(summary,indent=2))
print(json.dumps({k:v for k,v in summary.items() if k!='rows'},indent=2)[:4000])
