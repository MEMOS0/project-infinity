"""Shadow-log BTC round-level acceptance events; forward-test without spending cost."""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios
OUT='15_OPERATIONS/roundlevel-shadow-events.jsonl';STATE='15_OPERATIONS/roundlevel-shadow-state.json'

def load():
 try:return json.load(open(STATE))
 except:return {'fired':{}}
def save(x):json.dump(x,open(STATE,'w'),indent=1)
def confirmed(sym):
 cs=[c for c in portfolios.candles(sym,'1H',4) if c.get('confirm')==1]
 return cs[-1] if cs else None
def cycle():
 st=load();c=confirmed('BTC')
 if not c:return
 level=round(c['c']/500)*500
 key=str(c['ts'])+'-'+str(level)
 if c['c']>level and c['c']/level-1>=0.0005 and not st['fired'].get(key):
  row={'ts':datetime.now(timezone.utc).isoformat(),'event_candle_ts':c['ts'],'level':level,'close':c['c'],'margin_pct':(c['c']/level-1)*100,'entry_ref':c['c'],'status':'open-shadow'}
  open(OUT,'a').write(json.dumps(row)+'\n');st['fired'][key]=row['ts'];save(st);print('roundlevel shadow',row,flush=True)
def main():
 while True:
  try:cycle()
  except Exception as e:print('roundlevel shadow err',repr(e),flush=True)
  time.sleep(60)
if __name__=='__main__':main()
