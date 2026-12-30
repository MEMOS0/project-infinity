"""Tape character classifier — encodes the manual multi-dimensional reading process.
Outputs a structured regime reading every cycle. Feeds the intuition-training journal.
Dimensions: volume texture, breadth, premium, funding extremes, correlation structure,
breakout/breakdown state, flow aggression. Not a trading signal — a measurement scaffold.
"""
import sys, json, statistics, time, os
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

SYMS = ['ETH','SOL','ZEC','NEAR','TAO','STRK','ALGO','FIL','ADA','DOT']

def volz(sym, hours=48):
    cc = candles(sym,'1h',hours+2)
    v=[c['vol'] for c in cc[:-1]]
    if len(v)<20: return 0
    return (cc[-1]['vol']-statistics.mean(v))/max(statistics.pstdev(v),1e-9)

def breadth_1h():
    ups=0; tot=0
    for s in SYMS:
        try:
            cc=candles(s,'1h',2)
            tot+=1
            if cc[-1]['c']>cc[-1]['o']: ups+=1
        except Exception: pass
    return ups, tot

def corr_btc(sym, hours=48):
    try:
        bc=candles('BTC','1h',hours); cc=candles(sym,'1h',hours)
        br=[(bc[i]['c']/bc[i-1]['c']-1) for i in range(1,len(bc))]
        sr=[(cc[i]['c']/cc[i-1]['c']-1) for i in range(1,len(cc))]
        n=min(len(br),len(sr)); br=br[-n:]; sr=sr[-n:]
        mb=sum(br)/n; ms=sum(sr)/n
        cov=sum((br[i]-mb)*(sr[i]-ms) for i in range(n))/n
        vb=sum((x-mb)**2 for x in br)/n; vs=sum((x-ms)**2 for x in sr)/n
        return cov/max((vb*vs)**0.5,1e-12)
    except Exception:
        return None

def read():
    out={'ts': time.strftime('%Y-%m-%dT%H:%M UTC', time.gmtime())}
    bc=candles('BTC','1h',50)
    out['btc']=bc[-1]['c']
    out['btc_volz']=round(volz('BTC'),2)
    hi48=max(c['h'] for c in bc[-48:]); lo48=min(c['l'] for c in bc[-48:])
    out['range_pos'] = round((bc[-1]['c']-lo48)/max(hi48-lo48,1e-9)*100)
    u,t = breadth_1h()
    out['breadth'] = f'{u}/{t}'
    out['corr_eth'] = round(corr_btc('ETH') or 0, 2)
    out['corr_zec'] = round(corr_btc('ZEC') or 0, 2)
    out['corr_tao'] = round(corr_btc('TAO') or 0, 2)
    try:
        pr=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/coinbase-premium.jsonl')]
        b=pr[-1].get('BTC',{})
        out['premium_bp'] = round(b.get('premium_bp',0),1) if isinstance(b,dict) else None
    except Exception:
        out['premium_bp'] = None
    try:
        rows=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/derivatives.jsonl')]
        cur=rows[-1]
        out['funding'] = {s: round(cur.get(s,{}).get('funding_bp_per8h',0) or 0,1) for s in ('BTC','ETH','TAO','STRK','ZEC')}
    except Exception:
        out['funding'] = {}
    try:
        of=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/orderflow.jsonl')]
        flow=of[-1]['flow'].get('BTC',{})
        out['btc_flow_sellbuy'] = round(flow.get('last100_sell',0)/max(flow.get('last100_buy',1),1),2)
    except Exception:
        out['btc_flow_sellbuy'] = None
    # character synthesis — simple rule-based first pass; ML refinement comes later
    chars=[]
    if (out.get('premium_bp') or 0) < -5: chars.append('us-spot-absent')
    if out['breadth'].split('/')[0] <= '3': chars.append('narrow-leadership')
    if (out.get('corr_zec') or 1) < 0.6: chars.append('quantum-decoupled')
    if out['range_pos'] > 90: chars.append('range-highs')
    elif out['range_pos'] < 10: chars.append('range-lows')
    out['character'] = chars
    return out

if __name__ == '__main__':
    r = read()
    print(json.dumps(r))
    with open('03_MARKET_INTELLIGENCE/timeseries/tape-character.jsonl','a') as f:
        f.write(json.dumps(r)+'\n')
