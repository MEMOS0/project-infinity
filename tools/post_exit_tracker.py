# post-exit tracking for PT14/PT15 closed trades — snapshots at +4h/+12h/+24h/+48h after exit
import json,os,time,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'10_DECISIONS','post-exit-tracking.jsonl')
def run():
 rows=[]
 for pt in ['PT14','PT15']:
  fp=os.path.join(DIR,'09_PORTFOLIOS','Paper_Trading',f'{pt}-ledger.json')
  if not os.path.exists(fp):continue
  d=json.load(open(fp))
  for t in d.get('trades',[]):
   if not t.get('exit'):continue
   try:et=time.mktime(time.strptime(t['exit_time'][:19],'%Y-%m-%dT%H:%M:%S'))
   except Exception:continue
   age_h=(time.time()-et)/3600
   marks=[m for m in [4,12,24,48] if age_h>=m]
   if not marks:continue
   try:px=candles(t['sym'],'1m',2)[-1]['c']
   except Exception:continue
   rows.append({'ts':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'pt':pt,'sym':t['sym'],
    'entry':t['entry'],'exit':t['exit'],'age_h':round(age_h,2),'marks_passed':marks,
    'post_exit_pct':round((px/t['exit']-1)*100,2),'total_from_entry_pct':round((px/t['entry']-1)*100,2)})
 for r in rows:
  with open(OUT,'a') as f:f.write(json.dumps(r)+'\n')
 print('tracked',len(rows),'positions')
if __name__=='__main__':run()
