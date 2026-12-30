# SETUP-31 live gate checker — no execution, prints pass/fail conditions
import sys,json,time,datetime
sys.path.insert(0,'tools')
from scan import candles,get

def latest_deriv(sym):
 try:
  rows=[json.loads(x) for x in open('03_MARKET_INTELLIGENCE/timeseries/derivatives.jsonl') if x.strip()]
  for r in reversed(rows):
   if sym in r:return r[sym]
 except Exception:pass
 return {}

def micro(sym):
 d=get(f'https://www.okx.com/api/v5/market/books?instId={sym}-USDT&sz=100')['data'][0]
 bids=[(float(p),float(q)) for p,q,*_ in d['bids']];asks=[(float(p),float(q)) for p,q,*_ in d['asks']]
 b0,a0=bids[0][0],asks[0][0];mid=(b0+a0)/2;lo,hi=mid*.999,mid*1.001
 return {'spread_bp':(a0-b0)/mid*10000,'bid10':sum(p*q for p,q in bids if p>=lo),'ask10':sum(p*q for p,q in asks if p<=hi),'mid':mid}
def check():
 tao1=[c for c in candles('TAO','1H',4) if c.get('confirm')==1][-1];btc=[c for c in candles('BTC','1H',4) if c.get('confirm')==1][-1];mi=micro('TAO');der=latest_deriv('TAO')
 depth=mi['bid10']+mi['ask10']
 cond={
 'confirmed_close_ge_189':tao1.get('confirm')==1 and tao1['c']>=189,
 'entry_price_le_190_5':mi['mid']<=190.5,
 'depth_total_ge_5k':depth>=5000,
 'depth_100x_order':depth>=1500,
 'spread_le_3bp':mi['spread_bp']<=3,
 'funding_le_1bp8':(der or {}).get('funding_bp_per8h',999)<=1,
 'btc_above_49750':btc['c']>49750,
 }
 print(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tao_hour':tao1,'btc_hour_close':btc['c'],'micro':mi,'depth_total':depth,'funding_bp8':(der or {}).get('funding_bp_per8h'),'conditions':cond,'pass':all(cond.values())},indent=1))
if __name__=='__main__':check()
