# Rolling minute-resolution volume-profile helper for acceptance/retest analysis
import sys,collections,time
sys.path.insert(0,'tools')
from candle_cache import hist

def profile(sym,hours=72,bin_width=1.0,pages=15):
 cm=hist(sym,'1m',pages=pages,limit=300,max_age_sec=300)
 now=int(time.time()*1000);cut=now-hours*3600000
 bins=collections.Counter()
 for k,c in cm.items():
  if k<cut:continue
  typ=(c['h']+c['l']+c['c'])/3
  b=round(typ/bin_width)*bin_width
  bins[b]+=c.get('vol',0)*typ
 return dict(bins)
if __name__=='__main__':
 sym=sys.argv[1] if len(sys.argv)>1 else 'TAO'
 p=profile(sym)
 for px,v in sorted(p.items(),key=lambda z:z[1],reverse=True)[:15]:print(px,round(v/1000,1),'kquote')
