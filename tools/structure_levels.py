"""Swing structure helper — identifies recent pivot highs/lows for entries, stops, targets."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles


def pivots(cs, left=2, right=2):
    highs=[];lows=[]
    for i in range(left, len(cs)-right):
        h=cs[i]['h'];l=cs[i]['l']
        if all(h>=cs[j]['h'] for j in range(i-left,i+right+1) if j!=i): highs.append((cs[i]['ts'],h))
        if all(l<=cs[j]['l'] for j in range(i-left,i+right+1) if j!=i): lows.append((cs[i]['ts'],l))
    return highs,lows


def levels(sym):
    out={'sym':sym}
    for bar,n in [('1H',120),('4H',80),('1D',60)]:
        cs=candles(sym,bar,n)
        hs,ls=pivots(cs)
        px=cs[-1]['c']
        out[bar]={'px':px,'recent_pivot_highs':[x[1] for x in hs[-5:]],'recent_pivot_lows':[x[1] for x in ls[-5:]],'resistance_above':sorted([x[1] for x in hs if x[1]>px])[:4],'support_below':sorted([x[1] for x in ls if x[1]<px],reverse=True)[:4]}
    return out

if __name__=='__main__':
    for sym in sys.argv[1:] or ['STRK','VVV','ZEC','NEAR']:
        print(json.dumps(levels(sym),indent=1))
