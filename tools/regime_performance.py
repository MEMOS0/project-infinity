"""Regime-conditional trade performance tracker. Uses BTC regime at entry/close where available."""
import json,sys,time,datetime
sys.path.insert(0,'tools')
from validate_funding_stats import hist_candles
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/regime-performance.json'

def candles_map():
 return sorted(hist_candles('BTC',pages=4,limit=300).items())
def parse(ts):return datetime.datetime.fromisoformat(ts.replace('Z','+00:00')).timestamp()*1000
def regime_at(cs,tms):
 arr=[x for x in cs if x[0]<=tms and x[1].get('confirm',1)==1]
 if len(arr)<30:return 'unknown'
 closes=[x[1]['c'] for x in arr];px=closes[-1];sma24=sum(closes[-24:])/24;sma72=sum(closes[-72:])/72 if len(closes)>=72 else sma24;r24=px/closes[-25]-1 if len(closes)>24 else 0
 if px>sma24 and sma24>=sma72 and r24>0.002:tr='bull'
 elif px<sma24 and sma24<=sma72 and r24<-0.002:tr='bear'
 else:tr='range'
 trs=[]
 for a,b in zip(arr,arr[1:]):
  aa=a[1];bb=b[1];trs.append(max(bb['h']-bb['l'],abs(bb['h']-aa['c']),abs(bb['l']-aa['c']))/bb['c']*100)
 cur=sum(trs[-3:])/3;base=sum(trs[-48:])/min(48,len(trs));ratio=cur/base if base else 1
 vol='highvol' if ratio>=1.25 else 'lowvol' if ratio<=0.75 else 'normalvol'
 structural='structural_unknown'
 if len(arr)>600:
  ret7=px/closes[-169]-1 if len(closes)>169 else 0
  ret28=px/closes[-673]-1 if len(closes)>673 else 0
  span=px/closes[0]-1
  if ret28<-0.10 or span<-0.20:structural='structural_bear_rebound' if ret7>0.03 else 'structural_bear'
  elif ret28>0.10:structural='structural_bull'
  else:structural='structural_range'
 return structural+':'+tr+'_'+vol
def cycle():
 led=json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
 cs=candles_map();groups={}
 for tr in led['trades']:
  if tr.get('action') not in {'close-full','close-partial'}:continue
  ts=tr.get('ts');reg=regime_at(cs,parse(ts)) if ts else 'unknown'
  g=groups.setdefault(reg,{'n':0,'pnl':0.0,'wins':0,'symbols':{}})
  g['n']+=1;g['pnl']+=tr.get('pnl',0);g['wins']+=1 if tr.get('pnl',0)>0 else 0
  g['symbols'][tr.get('sym')]=g['symbols'].get(tr.get('sym'),0)+1
 for g in groups.values():
  g['winrate']=round(g['wins']/g['n'],3) if g['n'] else None;g['pnl']=round(g['pnl'],4)
 out={'ts':datetime.datetime.now(datetime.timezone.utc).isoformat(),'note':'tiny-sample descriptive only; liquidity/breadth unavailable retroactively, entry-regime matching still approximate','regimes':groups}
 json.dump(out,open(OUT,'w'),indent=1)
 print('regime performance written')
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('regime perf err',repr(e),flush=True)
  time.sleep(900)
