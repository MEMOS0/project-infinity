"""Compile morning report data snapshot — run on demand, writes 15_OPERATIONS/morning-data-latest.json"""
import json,sys,datetime,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def now():return datetime.datetime.now(datetime.timezone.utc)
out={'compiled':now().isoformat()}
# PT1
try:
 d=json.load(open(os.path.join(DIR,'09_PORTFOLIOS/Paper_Trading/PT1-ledger.json')))
 out['pt1']={'cash':d['cash_usd'],'positions':len(d['positions']),'trades':len(d['trades'])}
 closes=[t for t in d['trades'] if 'close' in t.get('action','')]
 out['pt1']['realized']=round(sum(float(t.get('pnl',0) or 0) for t in closes),2)
except Exception as e:out['pt1']='err'
# shadow portfolios
sh={}
for f in glob.glob(os.path.join(DIR,'09_PORTFOLIOS/Experimental/PT*.json')):
 try:
  d=json.load(open(f))
  nm=os.path.basename(f).replace('.json','')
  opos=[p for p in d.get('positions',[]) if p.get('status')!='closed']
  sh[nm]={'name':d.get('name','')[:40],'cash':round(d.get('cash',0),2),'open':len(opos),'realized':round(d.get('realized',0),2)}
 except:pass
out['shadows']=sh
# predictions
try:
 rows=[json.loads(l) for l in open(os.path.join(DIR,'12_PREDICTIONS/Active_Predictions/predictions.jsonl'))]
 scored=[r for r in rows if r.get('status') in('hit','miss')]
 out['predictions']={'open':sum(1 for r in rows if r.get('status')=='open'),'hit':sum(1 for r in scored if r['status']=='hit'),'miss':sum(1 for r in scored if r['status']=='miss')}
except:out['predictions']='err'
# market state
try:
 ms={}
 for s in ('BTC','ETH','TAO','ZEC','SOL'):
  c=candles(s,'1h',26)
  if len(c)>=25:ms[s]={'px':c[-1]['c'],'r24':round((c[-1]['c']/c[-25]['c']-1)*100,2)}
 out['market']=ms
except:out['market']='err'
# PT14 reversal shadow
try:
 d=json.load(open(os.path.join(DIR,'09_PORTFOLIOS/Paper_Trading/PT14-ledger.json')))
 out['pt14']={'cash':round(d['cash'],2),'positions':len(d['positions']),'trades':len(d['trades']),'pnl':round(sum(t.get('pnl',0) for t in d['trades']),3)}
except:out['pt14']='err'
json.dump(out,open(os.path.join(DIR,'15_OPERATIONS/morning-data-latest.json'),'w'),indent=1)
print(json.dumps(out,indent=1)[:800])
