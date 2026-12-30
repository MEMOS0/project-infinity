"""Open a small R-016 forward-validation probe if all pre-registered conditions are present.
Manual committee runner; no automatic trading.
Usage: python tools/open_r016_probe.py SYM [--dry-run]
"""
import json,sys,time,os
from datetime import datetime,timezone,timedelta
sys.path.insert(0,'tools')
from scan import candles
import exec_open
from candle_cache import hist as cached_hist
WHITE={'ETH','SOL','XRP','DOGE','ADA','BCH','DOT','SUI','NEAR','TAO','ZEC','PEPE','UNI'}
EXCLUDE={'ALGO','LTC','STRK','VVV'}
def confirmed(sym,n=80):return [c for c in candles(sym,'1H',n) if c.get('confirm',1)==1]
def trailing(cs,idx,hours):
 if idx<hours:return None
 return (cs[idx]['c']/cs[idx-hours]['c']-1)*100
def recent_bad_news(sym):
 try:rows=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/news.jsonl')]
 except:return []
 out=[];now=time.time()
 keys=['hack','exploit','delist','lawsuit','bankrupt','halt']
 for r in rows[-100:]:
  txt=(r.get('title','')+' '+r.get('desc','')).lower()
  if sym.lower() in txt and any(k in txt for k in keys):out.append(r.get('title'))
 return out
def evaluate(sym):
 sym=sym.upper()
 if sym not in WHITE or sym in EXCLUDE:return {'ok':False,'why':'asset outside executable whitelist'}
 cs=confirmed(sym);bc=cached_hist('BTC','1H',pages=1)
 if len(cs)<30 or len(bc)<700:return {'ok':False,'why':'insufficient candles'}
 # latest confirmed crash candle; timestamp is candle-open ms, c is close price
 latest=None
 for i in range(24,len(cs)):
  prior=trailing(cs,i,24)
  if prior is not None and prior<=-10:
   latest=(i,prior)
 if not latest:return {'ok':False,'why':'no confirmed <=-10% rolling24h crash candle'}
 i,prior=latest;event_close_ms=cs[i]['ts']+3600000;age_h=(time.time()*1000-event_close_ms)/3600000
 if not (2<=age_h<=4.5):return {'ok':False,'why':f'crash candle age {age_h:.2f}h outside +2h to +4.5h entry window','prior':prior}
 # BTC trailing-28d using close values keyed by hourly candle-open timestamps
 btc28=None
 evkey=cs[i]['ts']
 if evkey in bc and evkey-672*3600000 in bc:
  btc28=(bc[evkey]['c']/bc[evkey-672*3600000]['c']-1)*100
 if btc28 is None or btc28>=0:return {'ok':False,'why':f'BTC trailing28d not negative ({btc28})','prior':prior}
 # systemic-stress breadth: isolated crashes are adverse-selection; require broad contemporaneous risk-off
 priors=[]
 for other in sorted((WHITE|EXCLUDE|{'LINK','AVAX'})-{sym}):
  try:
   oc=confirmed(other)
   match=[j for j,c in enumerate(oc) if c['ts']==evkey]
   if match:
    j=match[0];pr=trailing(oc,j,24)
    if pr is not None:priors.append(pr)
  except Exception:pass
 stress5=sum(p<=-5 for p in priors);stress3=sum(p<=-3 for p in priors)
 systemic=stress5>=max(8,int(len(priors)*0.4))
 if not systemic:return {'ok':False,'why':f'not systemic crash breadth (stress5={stress5}/{len(priors)})','prior':prior}
 bad=recent_bad_news(sym)
 if bad:return {'ok':False,'why':'negative idiosyncratic news: '+bad[0][:100],'prior':prior}
 micro=exec_open.microstructure(sym)
 if micro.get('spread_bp',999)>8:return {'ok':False,'why':f"spread too wide {micro.get('spread_bp')}",'prior':prior}
 if micro.get('bid10_usd',0)<5000:return {'ok':False,'why':f"bid depth too thin {micro.get('bid10_usd')}",'prior':prior}
 price=exec_open.px(sym)
 inv=round(price*0.88,10) # catastrophic-only invalidation; ordinary noise is handled by tiny size/time stop
 t1=round(price*1.20,10);t2=round(price*1.30,10) # deliberately far; no_auto_targets is authoritative
 hist=cached_hist(sym,'1H',pages=1);prior7=None
 evkey=cs[i]['ts']
 if evkey in hist and evkey-168*3600000 in hist:prior7=(hist[evkey]['c']/hist[evkey-168*3600000]['c']-1)*100
 dtev=datetime.fromtimestamp(evkey/1000,timezone.utc)
 return {'ok':True,'sym':sym,'prior24_pct':prior,'prior7d_pct':prior7,'utc_hour':dtev.hour,'utc_weekday':dtev.weekday(),'is_weekend':dtev.weekday()>=5,'event_close_ms':event_close_ms,'age_h':age_h,'btc28_pct':btc28,'stress3_breadth':stress3,'stress5_breadth':stress5,'breadth_n':len(priors),'systemic_crash':systemic,'micro':micro,'price':price,'inv':inv,'t1':t1,'t2':t2}
def add_time_stop(sym,event_close_ms):
 path='15_OPERATIONS/time-stops-dynamic.json'
 try:arr=json.load(open(path))
 except:arr=[]
 deadline=datetime.fromtimestamp(time.time()+22*3600,timezone.utc).isoformat()
 rid=f'R016-{sym}-{int(event_close_ms/1000)}'
 arr=[x for x in arr if x.get('id')!=rid]
 arr.append({'id':rid,'sym':sym,'deadline_utc':deadline,'override_price':10**12,'reason':'R-016 probe pre-registered 22h time stop after actual entry; no mechanical target exits'})
 json.dump(arr,open(path,'w'),indent=1)
def main():
 if len(sys.argv)<2:raise SystemExit('usage: python tools/open_r016_probe.py SYM [--dry-run]')
 sym=sys.argv[1].upper();ev=evaluate(sym);print(json.dumps(ev,indent=1))
 if not ev['ok']:return
 dry='--dry-run' in sys.argv
 pos=exec_open.open_position(sym,10,ev['inv'],ev['t1'],ev['t2'],'SETUP-26-PROBE-TIMESTOP',dry_run=dry)
 if not dry:add_time_stop(sym,ev['event_close_ms']);print('dynamic time stop registered')
if __name__=='__main__':main()
