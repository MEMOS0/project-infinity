"""Systematic post-flush re-entry committee. Outputs evidence/decision only; never auto-trades."""
import json,sys,os,statistics
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios,exec_open
from validate_funding_stats import hist_candles

def confirmed_close(sym):
 cs=[c for c in portfolios.candles(sym,'1H',5) if c.get('confirm')==1]
 return cs[-1] if cs else None

def depthratio(sym):
 try:
  m=exec_open.microstructure(sym);return m['bid10_usd']/(m['ask10_usd']+1e-9),m['spread_bp']
 except:return 1,99

def trailing24_btc():
 try:
  px=hist_candles('BTC');ts=sorted(px);H=3600000
  return (px[ts[-1]]['c']/px[ts[-1]-24*H]['c']-1)*100
 except:return None

def evaluate():
 btc=confirmed_close('BTC');eth=confirmed_close('ETH');sui=confirmed_close('SUI');pepe=confirmed_close('PEPE')
 if not btc:return {'decision':'no-data'}
 btcclose=btc['c'];btcabove=btcclose>50000;margin=(btcclose/50000-1)*100
 trend24=trailing24_btc()
 out={'utc':datetime.now(timezone.utc).isoformat(),'btc_close':btcclose,'btc_margin_vs_50k_pct':round(margin,3),'btc_trailing24_pct':trend24,'assets':{}}
 for sym,th in [('ETH',1605),('SUI',0.5743),('PEPE',0.00000380)]:
  c=confirmed_close(sym);dr,sp=depthratio(sym)
  out['assets'][sym]={'close':c['c'] if c else None,'trigger':th,'close_above':bool(c and c['c']>th),'depthratio':round(dr,2),'spreadbp':round(sp,2)}
 # decision logic from 14:55 precommit
 if not btcabove or margin<0.05:
  decision='flat: BTC acceptance absent or too marginal'
 elif eth and eth['c']>1605:
  edr,esp=depthratio('ETH')
  decision='consider small ETH probe only' if edr>0.7 else 'flat: ETH trigger but depth not constructive'
 else:
  decision='flat: no ETH confirmation; do not use SUI/PEPE as leveraged beta after BTC-led leveraged rebound'
 out['decision']=decision
 return out
if __name__=='__main__':
 print(json.dumps(evaluate(),indent=1))
