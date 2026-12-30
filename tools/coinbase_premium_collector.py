"""Coinbase-vs-OKX spot premium collector.
US spot leadership/discount is a regime-quality signal: breakouts without Coinbase premium are more likely offshore/perp squeezes.
"""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/coinbase-premium.jsonl';LOCK=f'{BASE}/coinbase-premium.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def cb(sym):
 req=urllib.request.Request(f'https://api.exchange.coinbase.com/products/{sym}-USD/ticker',headers={'User-Agent':'Mozilla/5.0'})
 return float(json.load(urllib.request.urlopen(req,timeout=10))['price'])
def cycle():
 rec={'ts':datetime.now(timezone.utc).isoformat()}
 for sym in ['BTC','ETH','SOL']:
  try:
   c=cb(sym);o=portfolios.px(sym);rec[sym]={'coinbase':c,'okx':o,'premium_bp':(c/o-1)*10000}
  except Exception as e:rec[sym]={'error':repr(e)}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('coinbase premium',rec.get('BTC'),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('coinbase premium err',repr(e),flush=True)
  time.sleep(60)
