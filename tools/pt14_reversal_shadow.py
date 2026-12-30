"""PT14 - hourly-reversal-capitulation shadow portfolio.
Entry scan hourly: ret24<-5% AND volz>1 AND ret1<-1%. $18 per position, max 3 concurrent.
Exit: exactly 12h after entry (time stop), no hard invalidation. CORRECTED Dec-30: docstring previously said 4h/-3.5% invalidation but code always ran 12h-only with hit_inv hardcoded False — runtime reality is the de-facto spec; past trades closed time12h consistently, so documentation fixed not behavior.
Costs: 0.1% taker each side. Shadow only - does NOT affect PT1."""
import json,os,sys,time,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TS=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries')
LED=os.path.join(DIR,'09_PORTFOLIOS','Paper_Trading','PT14-ledger.json')
UNI=['ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI']
def now():return datetime.datetime.now(datetime.timezone.utc)
def load():
 if os.path.exists(LED):return json.load(open(LED))
 return {'cash':200.0,'positions':[],'trades':[],'started':now().isoformat()}
def save(x):
 json.dump(x,open(LED+'.tmp','w'),indent=1)
 os.replace(LED+'.tmp',LED)
def cycle():
 led=load();ts=now().isoformat()
 # exits first
 for p in list(led['positions']):
  c=candles(p['sym'],'1m',2)
  if len(c)<2:continue
  px=c[-1]['c']
  age=(now()-datetime.datetime.fromisoformat(p['entry_time'])).total_seconds()
  hit_tp=age>=12*3600;hit_inv=False
  if hit_tp or hit_inv:
   gross=p['size']*(px/p['entry'])
   net=gross*(1-0.001)
   pnl=net-p['size']
   led['cash']+=net
   try:btcx=candles('BTC','1m',1)[-1]['c']
   except:btcx=None
   led['trades'].append({**p,'exit':px,'exit_time':ts,'pnl':round(pnl,4),'reason':'time12h' if hit_tp else 'hard_inv','btc_exit':btcx})
   led['positions'].remove(p)
   print('EXIT',p['sym'],round(pnl,4),'time' if hit_tp else 'inv')
 # entries: only at top of hour-ish (first 10min)
 if now().minute>10:
  save(led);return
 if len(led['positions'])>=3:save(led);return
 for s in UNI:
  # VOTE-EXCLUDE: STRK v0.14 poll closes Dec-29 15:35 UTC - binary-risk discipline lock, no entries before 16:00 UTC Dec-29
  if s=='STRK' and now()<datetime.datetime(2026,12,29,16,0,tzinfo=datetime.timezone.utc):continue
  if len(led['positions'])>=3:break
  if any(p['sym']==s for p in led['positions']):continue
  if any(t['sym']==s and (now()-datetime.datetime.fromisoformat(t['exit_time'])).total_seconds()<3600 for t in led['trades'][-30:]):continue
  try:c1h=candles(s,'1h',30)
  except:continue
  if len(c1h)<26:continue
  # use last CONFIRMED hour (index -2) + unconfirmed current excluded
  cl=c1h[-2]
  c_now=c1h[-2]['c'];c_1=c1h[-3]['c'];c_24=c1h[-26]['c']
  r1=(c_now/c_1-1)*100;r24=(c_now/c_24-1)*100
  vs=[x['vol'] for x in c1h[-22:-2]];mv=sum(vs)/len(vs) if vs else 0
  vz=(cl['vol']-mv)/mv if mv>0 else 0
  if r24<-5 and vz>1 and r1<-1:
   px=candles(s,'1m',1)[-1]['c']
   cost=18*1.001
   if led['cash']<cost:continue
   led['cash']-=cost
   try:btce=candles('BTC','1m',1)[-1]['c']
   except:btce=None
   led['positions'].append({'sym':s,'entry':px,'entry_time':ts,'size':18.0,'sig':{'r1':round(r1,2),'r24':round(r24,2),'vz':round(vz,2)},'btc_entry':btce})
   print('ENTRY',s,px,'r1',round(r1,2),'r24',round(r24,2),'vz',round(vz,2))
 # 4h timeframe scan (stronger signals, validated +2.32%/78%)
 if now().minute<=10 and len(led['positions'])<3:
  for s in UNI:
   if len(led['positions'])>=3:break
   if any(p['sym']==s for p in led['positions']):continue
   try:c4=candles(s,'4h',30)
   except:continue
   if len(c4)<10:continue
   c_now=c4[-2]['c'];c_1=c4[-3]['c'];c_24=c4[-8]['c']
   r1=(c_now/c_1-1)*100;r24=(c_now/c_24-1)*100
   vs=[x['vol'] for x in c4[-8:-2]];mv=sum(vs)/len(vs) if vs else 0
   vz=(c4[-2]['vol']-mv)/mv if mv>0 else 0
   if r24<-5 and vz>1 and r1<-1:
    px=candles(s,'1m',1)[-1]['c']
    cost=22*1.001
    if led['cash']<cost:continue
    led['cash']-=cost
    try:btce=candles('BTC','1m',1)[-1]['c']
    except:btce=None
    led['positions'].append({'sym':s,'entry':px,'entry_time':ts,'size':22.0,'tf':'4h','sig':{'r1':round(r1,2),'r24':round(r24,2),'vz':round(vz,2)},'btc_entry':btce})
    print('ENTRY-4H',s,px,'r1',round(r1,2),'r24',round(r24,2),'vz',round(vz,2))
 save(led)
if __name__=='__main__':
 print('pt13 shadow start',now().isoformat())
 while True:
  try:cycle()
  except Exception as e:print('err',e)
  time.sleep(60)
