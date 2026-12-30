"""Intuition shadow model v0.6 — regime-disciplined anti-overfit hypothesis.
Key changes vs v0.5: no positive leadership weight, explicit structural-bear/extreme-fear penalty,
leverage-led rally penalty, and orderflow absorption divergence. Shadow only; no execution.
"""
import json,math,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist as cached_hist
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/intuition-shadow-v06.jsonl';LOCK_PATH=f'{BASE}/intuition-shadow-v06.lock'
SYMS=['BTC','ETH','SOL','XRP','DOGE','ADA','BCH','DOT','SUI','NEAR','TAO','ZEC','PEPE','UNI','ALGO','STRK','VVV']
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def clamp(x,lo=-2,hi=2):return max(lo,min(hi,x))
def btc_regime():
 try:
  cm=cached_hist('BTC','1H',pages=1);ts=sorted(cm);last=ts[-1];px=cm[last]['c']
  closes=[cm[t]['c'] for t in ts if t<=last]
  sma24=sum(closes[-24:])/24;sma72=sum(closes[-72:])/72
  ret28=(px/cm[last-672*3600000]['c']-1) if last-672*3600000 in cm else 0
  local_bull=px>sma24 and px>sma72
  return {'bear28':ret28<0,'ret28':ret28,'local_bull':local_bull,'bear_rebound':ret28<0 and local_bull}
 except Exception:return {'bear28':False,'ret28':0,'local_bull':False,'bear_rebound':False}
def oi24h_changes():
 out={}
 try:
  rows=[json.loads(x) for x in open(f'{BASE}/derivatives.jsonl') if x.strip()]
  if len(rows)<2:return out
  newest=rows[-1]
  for sym in SYMS:
   now=(newest.get(sym) or {}).get('oi_usd')
   if not now:continue
   old=None
   for r in reversed(rows):
    if r.get('ts',0)<=newest.get('ts',0)-23.5*3600 and (r.get(sym) or {}).get('oi_usd'):
     old=r[sym]['oi_usd'];break
   if old:out[sym]=(now/old-1)
 except Exception:pass
 return out

def latest_zec_shielded():
 try:
  lines=open(f'{BASE}/zec-shielded.jsonl').read().strip().splitlines()
  return json.loads(lines[-1]) if lines else {}
 except Exception:return {}

def cycle():
 lines=open(f'{BASE}/features.jsonl').read().strip().splitlines()
 if not lines:return
 feat=json.loads(lines[-1]);reg=btc_regime();fng=feat.get('fng_value') or 50;oi24=oi24h_changes();zecshield=latest_zec_shielded()
 stress=sum((feat.get(s,{}).get('ret_24h') or 0)<=-0.05 for s in SYMS if s!='BTC')
 broad_n=max(1,len([s for s in SYMS if s!='BTC' and s in feat]))
 systemic=stress>=max(3,int(broad_n*0.4))
 rows={}
 for sym in SYMS:
  x=feat.get(sym)
  if not x:continue
  ret1=x.get('ret_1h',0) or 0;ret4=x.get('ret_4h',0) or 0;ret24=x.get('ret_24h',0) or 0
  buy=x.get('buy_share_100_latest',x.get('buy_share_100',0.5)) or 0.5
  depthsig=x.get('depth10_significant_mean',0) or 0
  spread=x.get('spread_bp',0) or 0;depthusd=x.get('depth10_total_usd',0) or 0
  funding=x.get('funding_bp_per8h',0) or 0;oichg=x.get('oi_chg_1h_pct',0) or 0;volz=x.get('volume_z_24h',0) or 0
  # negative global regime: measured bear-rebound and extreme-fear continuation risk
  regime_score=0
  if reg['bear_rebound']:regime_score-=0.45
  if reg['bear28'] and fng<=20:regime_score-=0.35
  if systemic:regime_score+=0.15  # crisis rebound beta exists but small
  # flow absorption: aggressive buying with no price acceptance is bad; aggressive selling absorbed is good
  absorption=0
  if buy>0.75 and ret1<0.002:absorption-=0.45
  if buy<0.30 and ret1>=-0.001:absorption+=0.30
  absorption+=clamp(depthsig)*0.25
  # leverage-led rally: price up, OI up, spot volume not confirming
  leverage_penalty=0
  oi24chg=oi24.get(sym,0)
  if ret24>0.03 and oichg>0.1 and volz<0:leverage_penalty-=0.35
  if ret24>0.03 and oi24chg>0.05 and volz<0:leverage_penalty-=0.25
  if ret24>0.08:leverage_penalty-=0.20
  # funding: deliberately small because BH validation failed for broad negative funding
  funding_score=clamp(-funding/5)*0.25
  if funding>3:funding_score-=0.15
  # liquidity/cost is a hard practical negative, especially for small edges
  liquidity=clamp(math.log10(max(depthusd,1)/10000))*0.25-clamp(spread/10)*0.35
  # mean reversion only when broad systemic stress, small because clustered edge modest
  crash_reversion=0
  if ret24<=-0.05 and systemic:crash_reversion+=0.30
  elif ret24<=-0.05:crash_reversion-=0.20
  # usage/narrative divergence: if privacy price rallies but shielded adoption is nearly flat, discount the rally quality
  usage_penalty=0
  if sym=='ZEC' and ret24>0.03:
   total=zecshield.get('total_shielded') or 0;chg=zecshield.get('change_24h') or 0
   if total and chg/total<0.001:usage_penalty-=0.20
  # catalysts are small/uncertain because public information is usually partly priced
  days=x.get('days_to_any_catalyst');impact={'high':0.35,'medium':0.2,'low':0.1}.get(x.get('next_catalyst_impact'),0)
  catalyst=impact if days is not None and days<=3 else 0
  total=regime_score+absorption+leverage_penalty+funding_score+liquidity+crash_reversion+catalyst+usage_penalty
  rows[sym]={'score_v06':round(total,4),'regime':round(regime_score,3),'absorption':round(absorption,3),'leverage_penalty':round(leverage_penalty,3),'funding':round(funding_score,3),'liquidity':round(liquidity,3),'crash_reversion':round(crash_reversion,3),'catalyst':round(catalyst,3),'usage_penalty':round(usage_penalty,3),'buy':round(buy,3),'oi24chg':round(oi24chg,4),'ret24':round(ret24,4),'px':x.get('px')}
 rec={'ts':datetime.now(timezone.utc).isoformat(),'feature_ts':feat.get('ts'),'model':'intuition-v0.6.1-regime-usage-discipline-shadow','btc_regime':reg,'fng':fng,'stress5_breadth':stress,'scores':rows}
 open(OUT,'a').write(json.dumps(rec)+'\n')
 print('intuition v06 written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('intuition v06 err',repr(e),flush=True)
  time.sleep(3600)
