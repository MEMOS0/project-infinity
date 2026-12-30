# exact reconstruction of entry-relative marks per exit-window-forward-protocol (pre-registered)
import json,os,time,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'10_DECISIONS','entry-window-marks.jsonl')
def price_at(sym,unix_ts):
 cs=candles(sym,'1h',400)
 best=None;bd=1e18
 for c in cs:
  d=abs(c['ts']//1000-unix_ts)
  if d<bd:bd=d;best=c
 return best['c'] if bd<5400 else None
def btc_ret(ts0,h):
 c0=price_at('BTC',ts0);c1=price_at('BTC',ts0+h*3600)
 return (c1/c0-1)*100 if c0 and c1 else None
UNI=['ETH','SOL','XRP','DOGE','ADA','NEAR','TAO','STRK','ZEC','PEPE','DOT','SUI','ALGO','LINK','AVAX','LTC','UNI']
def breadth_at(sym,unix_ts):
 cnt=0
 for s2 in UNI:
  if s2==sym:continue
  try:
   cs=candles(s2,'1h',400)
   m=[c for c in cs if abs(c['ts']//1000-unix_ts)<1800]
   if m and (m[0]['c']/m[0]['o']-1)*100<=-1.0:cnt+=1
  except:pass
 return cnt
def vqclass(sig):
 if not sig:return '?'
 r1=sig.get('r1',0);vz=sig.get('vz',0)
 v=r1<=-1.5;q=vz>=2.0
 return 'VQ' if v and q else ('V' if v else ('Q' if q else 'N'))
def run():
 done=set()
 if os.path.exists(OUT):
  for l in open(OUT):
   try:
    d=json.loads(l);done.add((d['pt'],d['sym'],d['entry_time'],d['mark_h']))
   except:pass
 wrote=0
 for pt in ['PT14','PT15']:
  fp=os.path.join(DIR,'09_PORTFOLIOS','Paper_Trading',f'{pt}-ledger.json')
  if not os.path.exists(fp):continue
  for t in json.load(open(fp)).get('trades',[]):
   try:et=time.mktime(time.strptime(t['entry_time'][:19],'%Y-%m-%dT%H:%M:%S'))
   except Exception:continue
   _breadth=breadth_at(t['sym'],et)
   _hour=int(time.strftime('%H',time.gmtime(et)))
   _class=vqclass(t.get('sig'))
   for m in [2,4,6,8,12,24,48]:
    if time.time()-et<m*3600:continue
    key=(pt,t['sym'],t['entry_time'],m)
    if key in done:continue
    px=price_at(t['sym'],et+m*3600)
    br=btc_ret(et,m)
    if px is None:continue
    gross=(px/t['entry']-1)*100
    net=gross-0.2  # roundtrip cost approximation 2x10bp
    xs=net-br if br is not None else None
    row={'ts':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'pt':pt,'sym':t['sym'],
     'entry':t['entry'],'entry_time':t['entry_time'],'mark_h':m,'mark_price':px,
     'gross_pct':round(gross,2),'net_pct':round(net,2),
     'btc_pct':round(br,2) if br is not None else None,
     'xs_net_pp':round(xs,2) if xs is not None else None,
     'ctx_breadth':_breadth,
     'ctx_hour':_hour,
     'ctx_class':_class}
    with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
    wrote+=1
 print('wrote',wrote,'entry-window marks')
if __name__=='__main__':run()
