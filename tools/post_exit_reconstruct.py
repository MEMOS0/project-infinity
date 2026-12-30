# exact reconstruction of post-exit marks from historical 1h candles — no daemon needed
import json,os,time,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'10_DECISIONS','post-exit-marks-exact.jsonl')
def price_at(sym,unix_ts):
 cs=candles(sym,'1h',300)
 best=None;bd=1e18
 for c in cs:
  d=abs(c['ts']//1000-unix_ts)
  if d<bd:bd=d;best=c
 return best['c'] if bd<5400 else None
def run():
 done=set()
 if os.path.exists(OUT):
  for l in open(OUT):
   try:
    d=json.loads(l);done.add((d['pt'],d['sym'],d['exit_time'],d['mark_h']))
   except:pass
 wrote=0
 for pt in ['PT14','PT15']:
  fp=os.path.join(DIR,'09_PORTFOLIOS','Paper_Trading',f'{pt}-ledger.json')
  if not os.path.exists(fp):continue
  for t in json.load(open(fp)).get('trades',[]):
   if not t.get('exit'):continue
   try:et=time.mktime(time.strptime(t['exit_time'][:19],'%Y-%m-%dT%H:%M:%S'))
   except Exception:continue
   for m in [4,12,24,48]:
    if time.time()-et<m*3600:continue
    key=(pt,t['sym'],t['exit_time'],m)
    if key in done:continue
    px=price_at(t['sym'],et+m*3600)
    if px is None:continue
    row={'ts':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'pt':pt,'sym':t['sym'],
     'entry':t['entry'],'exit':t['exit'],'exit_time':t['exit_time'],'mark_h':m,
     'mark_price':px,'post_exit_pct':round((px/t['exit']-1)*100,2),
     'total_from_entry_pct':round((px/t['entry']-1)*100,2)}
    with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
    wrote+=1
 print('wrote',wrote,'exact marks')
if __name__=='__main__':run()
