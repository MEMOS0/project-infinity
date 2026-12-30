"""comprehensive market scanner — momentum, volume, funding, correlation"""
import sys, json
sys.path.insert(0,'tools')
import urllib.request
from scan import candles

def getx(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=12).read())

def scan_all():
    universe = ['BTC','ETH','TAO','ZEC','NEAR','SUI','ALGO','SOL','HYPE','UNI','ATOM','LINK','AAVE']
    results = []
    for sym in universe:
        try:
            cs = candles(sym,'1D',7)
            if not cs: continue
            chg7d = (cs[-1]['c']/cs[0]['c']-1)*100
            vols = [c['vol'] for c in cs]
            vol_trend = 'rising' if len(vols)>1 and vols[-1]>vols[0] else 'falling'
            results.append({'sym':sym,'chg7d':chg7d,'px':cs[-1]['c'],'vol_trend':vol_trend})
        except: pass
    results.sort(key=lambda x: x['chg7d'], reverse=True)
    print("=== DEEP SCAN (7d) ===")
    for r in results:
        print(f"  {r['sym']:5s} {r['chg7d']:+5.1f}% ${r['px']:.4g} vol:{r['vol_trend']}")

if __name__ == '__main__': scan_all()
