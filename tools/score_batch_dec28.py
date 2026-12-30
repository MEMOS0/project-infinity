# Pre-staged scoring logic for 03:03-04:16 batch. Run each at expiry.
import json,sys,datetime
sys.path.insert(0,'tools')
from candle_cache import hist

def score_p011():
 # NEAR remains above 2.14 for 24h from 03:03 Dec-27 to 03:03 Dec-28
 h=hist('NEAR','1h',pages=2,max_age_sec=3600)
 ks=sorted(h)
 lo=min(h[k]['l'] for k in ks[-25:])
 return {'hit':lo>2.14,'detail':f'24h low {round(lo,4)} vs barrier 2.14'}

def score_p012():
 # NEAR close higher than ref 2.231 at 03:31
 h=hist('NEAR','1h',pages=2,max_age_sec=3600)
 ks=sorted(h)
 now=h[ks[-1]]['c']
 return {'hit':now>2.231,'detail':f'close {round(now,4)} vs ref 2.231'}

def score_p013():
 # ZEC 24h return exceeds TAO by >2pp from 04:16 refs
 # refs needed: prices at 04:16 Dec-27. reconstruct from hourly closes nearest 04:00
 hz=hist('ZEC','1h',pages=2,max_age_sec=3600)
 ht=hist('TAO','1h',pages=2,max_age_sec=3600)
 kz=sorted(hz);kt=sorted(ht)
 # ref = close of the hour ending 04:00 Dec-27 (approximation)
 rz=hz[kz[-25]]['c'];rt=ht[kt[-25]]['c']
 nz=hz[kz[-1]]['c'];nt=ht[kt[-1]]['c']
 rzret=(nz/rz-1)*100;rtret=(nt/rt-1)*100
 spread=rzret-rtret
 return {'hit':spread>2,'detail':f'ZEC {round(rzret,2)}% vs TAO {round(rtret,2)}% spread {round(spread,2)}pp (ref approximations: zec {round(rz,1)} tao {round(rt,1)})'}

print('scoring batch pre-staged')
