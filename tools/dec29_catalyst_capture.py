"""Dec-29 catalyst event-study capture: ETH ACDE 14:00 UTC, STRK poll 15:35 UTC.
Captures 1m candles for ETH/STRK/BTC/TAO/SOL every 2min all day, writes dense log for post-event analysis."""
import sys,os,time,json,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries','dec29-catalyst-capture.jsonl')
def now():return datetime.datetime.now(datetime.timezone.utc)
if __name__=='__main__':
 print('catalyst capture start',now().isoformat())
 while True:
  n=now()
  if n.day>=30 and n.hour>=1:break
  row={'ts':n.isoformat()}
  try:
   for s in ('ETH','STRK','BTC','TAO','SOL','NEAR'):
    c=candles(s,'1m',2)
    if len(c)>=2:row[s]={'c':c[-1]['c'],'vol':c[-1]['vol']}
   with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
  except Exception as e:print('err',e)
  time.sleep(120)
 print('capture done')
