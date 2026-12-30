from substrateinterface import SubstrateInterface
import json,statistics,math
s=SubstrateInterface(url='https://archive.chain.opentensor.ai')
RAO=1e9
def keyint(x):return int(x.value if hasattr(x,'value') else x)
def intval(x):return int(x.value if hasattr(x,'value') else x)
def qmap(fn,block):
 h=s.get_block_hash(block);out={}
 for k,v in s.query_map(module='SubtensorModule',storage_function=fn,block_hash=h):out[keyint(k)]=intval(v)
 return out
blocks={'pre_k':9816465,'k3000_end':9817012,'k1000_now':9817127}
data={}
for name,b in blocks.items():
 print('query',name,b,flush=True)
 data[name]={'em':qmap('SubnetTaoInEmission',b),'tao':qmap('SubnetTAO',b)}
 print('got',len(data[name]['em']))
# compare emissions per day and pool-depth scaling
rows=[]
for n in sorted(set().union(*[set(d['em']) for d in data.values()])):
 if n==0:continue
 pre=data['pre_k']['em'].get(n,0)/RAO*7200;k3=data['k3000_end']['em'].get(n,0)/RAO*7200;k1=data['k1000_now']['em'].get(n,0)/RAO*7200
 pool=data['k1000_now']['tao'].get(n,0)/RAO
 if pre+k3+k1<=0:continue
 rows.append({'netuid':n,'pre':pre,'k3000':k3,'k1000':k1,'pool':pool,'ratio3000':k3/pre if pre else None,'ratio1000':k1/pre if pre else None,'fac3000':pool/(pool+3000) if pool else 0,'fac1000':pool/(pool+1000) if pool else 0})
# correlation/log regression rough
for key in ['ratio3000','ratio1000']:
 z=[r for r in rows if r[key] and r['pre']>0.01]
 fackey='fac3000' if key=='ratio3000' else 'fac1000'
 try:corr=statistics.correlation([r[fackey] for r in z],[r[key] for r in z])
 except:corr=None
 print(key,'n',len(z),'corr factor-ratio',corr,'meanratio shallow/deep')
 for cond,name in [(lambda r:r[fackey]<.5,'shallow'),(lambda r:r[fackey]>.8,'deep')]:
  zz=[r[key] for r in z if cond(r)]
  if zz:print(name,len(zz),round(statistics.mean(zz),3),round(statistics.median(zz),3))
print('top winners k3000')
for r in sorted([r for r in rows if r['ratio3000']],key=lambda x:x['ratio3000'],reverse=True)[:10]:print(r['netuid'],'pre',round(r['pre'],2),'k3',round(r['k3000'],2),'ratio',round(r['ratio3000'],2),'pool',round(r['pool']))
print('top losers k3000')
for r in sorted([r for r in rows if r['ratio3000']],key=lambda x:x['ratio3000'])[:10]:print(r['netuid'],'pre',round(r['pre'],2),'k3',round(r['k3000'],2),'ratio',round(r['ratio3000'],2),'pool',round(r['pool']))
print('total emission/day pre k3 k1',sum(data['pre_k']['em'].values())/RAO*7200,sum(data['k3000_end']['em'].values())/RAO*7200,sum(data['k1000_now']['em'].values())/RAO*7200)
open('02_RESEARCH/tao-flow-emission-historical-blocks.json','w').write(json.dumps({'blocks':blocks,'rows':rows},indent=2))
