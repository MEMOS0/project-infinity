"""One-shot fresh numbers for the morning report. Run when user writes first."""
import json,sys,glob,os
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles
out={}
d=json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
out['pt1_cash']=round(d.get('cash_usd',0),2)
out['pt1_positions']=len(d.get('positions',[]))
for pt in ('PT14','PT15'):
 dd=json.load(open('09_PORTFOLIOS/Paper_Trading/%s-ledger.json'%pt))
 out[pt.lower()]={'cash':round(dd.get('cash',0),2),'pos':len(dd.get('positions',[])),'trades':len(dd.get('trades',[]))}
out['tape']={s:candles(s,'1m',1)[-1]['c'] for s in ('BTC','ETH','STRK','TAO','NEAR')}
# predictions scoreboard
h=m=0
for f in glob.glob('12_PREDICTIONS/Scored_Predictions/*.json'):
 dd=json.load(open(f))
 if dd.get('void'):continue
 if dd.get('hit'):h+=1
 else:m+=1
out['prediction_record']='%d/%d'%(h,h+m)
print(json.dumps(out,indent=1))
