"""PT15 - v1.2 VIOLENCE-SPEC reversal shadow (pre-registered horse-race vs PT14-v1.1).
Entry: r24 <= -6% AND r1 <= -2% (NO volume condition - volume unvalidated).
Regime gate: BTC28d < 0 required.
Exit: exactly 12h time-stop, no hard stop. $18/position, max 3 concurrent.
Pre-registered comparison: after 20+ closed trades EACH, compare net expectancy PT14 vs PT15.
Hypothesis: PT15 mean excess > PT14 mean excess by ~+0.3-0.4pp/trade (attenuated interaction estimate).
Costs 0.1% taker each side. Shadow only."""
import json,os,sys,time,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
from candle_cache import hist
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED=os.path.join(DIR,'09_PORTFOLIOS','Paper_Trading','PT15-ledger.json')
UNI=['ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI']
def now():return datetime.datetime.now(datetime.timezone.utc)
def load():
 if os.path.exists(LED):return json.load(open(LED))
 return {'cash':200.0,'positions':[],'trades':[],'started':now().isoformat(),'spec':'v1.2-violence-prereg'}
def save(x):
 json.dump(x,open(LED+'.tmp','w'),indent=1)
 os.replace(LED+'.tmp',LED)
def btc28d_ok():
 try:
  b=hist('BTC','1h',pages=5,max_age_sec=1800)
  ks=sorted(b)
  if len(ks)<674:return None
  r=(b[ks[-1]]['c']/b[ks[-673]]['c']-1)*100
  return r<0
 except:return None
def cycle():
 led=load();ts=now().isoformat()
 for p in list(led['positions']):
  c=candles(p['sym'],'1m',2)
  if len(c)<2:continue
  px=c[-1]['c']
  age=(now()-datetime.datetime.fromisoformat(p['entry_time'])).total_seconds()
  if age>=12*3600:
   net=p['size']*(px/p['entry'])*(1-0.001)
   pnl=net-p['size']
   led['cash']+=net
   try:btcx=candles('BTC','1m',1)[-1]['c']
   except:btcx=None
   led['trades'].append({**p,'exit':px,'exit_time':ts,'pnl':round(pnl,4),'reason':'time12h','btc_exit':btcx})
   led['positions'].remove(p)
   print('EXIT',p['sym'],round(pnl,4))
 if now().minute>10:save(led);return
 if len(led['positions'])>=3:save(led);return
 gate=btc28d_ok()
 if gate is not True:
  save(led);return
 for s in UNI:
  # VOTE-EXCLUDE: STRK v0.14 poll closes Dec-29 15:35 UTC - binary-risk discipline lock, no entries before 16:00 UTC Dec-29
  if s=='STRK' and __import__('datetime').datetime.now(__import__('datetime').timezone.utc)<__import__('datetime').datetime(2026,12,29,16,0,tzinfo=__import__('datetime').timezone.utc):continue
  if len(led['positions'])>=3:break
  if any(p['sym']==s for p in led['positions']):continue
  if any(t['sym']==s and (now()-datetime.datetime.fromisoformat(t['exit_time'])).total_seconds()<3600 for t in led['trades'][-30:]):continue
  try:c1h=candles(s,'1h',30)
  except:continue
  if len(c1h)<26:continue
  c_now=c1h[-2]['c'];c_1=c1h[-3]['c'];c_24=c1h[-26]['c']
  r1=(c_now/c_1-1)*100;r24=(c_now/c_24-1)*100
  if r24<=-6 and r1<=-2:
   px=candles(s,'1m',1)[-1]['c']
   cost=18*1.001
   if led['cash']<cost:continue
   led['cash']-=cost
   try:btce=candles('BTC','1m',1)[-1]['c']
   except:btce=None
   led['positions'].append({'sym':s,'entry':px,'entry_time':ts,'size':18.0,'sig':{'r1':round(r1,2),'r24':round(r24,2)},'btc_entry':btce})
   print('ENTRY',s,px,'r1',round(r1,2),'r24',round(r24,2))
 save(led)
if __name__=='__main__':
 print('pt15 v1.2-violence shadow start',now().isoformat())
 while True:
  try:cycle()
  except Exception as e:print('err',e)
  time.sleep(60)
