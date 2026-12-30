"""Forward-test logger for ZEC inverse shielded-flow candidate — observation only, no auto-trading."""
import csv,io,json,os,requests,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios
OUT='03_MARKET_INTELLIGENCE/timeseries/zec-inverse-flow-forward.jsonl'
LOCK_PATH='15_OPERATIONS/zec-inverse-flow.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
state_path='15_OPERATIONS/zec-inverse-flow-state.json'

def load_state():
 try:return json.load(open(state_path))
 except Exception:return {}
def save_state(x):json.dump(x,open(state_path,'w'),indent=1)

def cycle():
 txt=requests.get('https://zecstats.org/api/zec/flows.csv',timeout=15).text
 rows=list(csv.DictReader(io.StringIO(txt)))
 if len(rows)<10:return
 complete=rows[:-1]  # latest row may be partial
 nets=sorted(float(x['net_zec']) for x in complete)
 q25=nets[int(len(nets)*.25)]
 last=complete[-1]
 day=last['day'];net=float(last['net_zec'])
 st=load_state()
 if st.get('last_day')==day:return
 signal=net<=q25
 row={'ts':datetime.now(timezone.utc).isoformat(),'day':day,'net_zec':net,'q25_threshold':q25,'signal':signal,'zec_price':portfolios.px('ZEC')}
 with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
 st['last_day']=day;save_state(st)
 print(row,flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('zec inverse flow err',repr(e),flush=True)
  time.sleep(3600)
