import sys, json, datetime, statistics
sys.path.insert(0,'tools')
from scan import candles

now = datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S')
out = {'ts': now}

# 1. discriminator checkpoint: BTC vs 48,050, ZEC vs 865
b = candles('BTC','1m',1)[-1]['c']
z = candles('ZEC','1m',1)[-1]['c']
out['btc'] = round(b,1); out['zec'] = round(z,1)
out['btc_above_48050'] = b >= 48050
out['zec_above_865'] = z >= 865

# 2. 22:00 hourly candle violence scan (closing now)
syms=['BTC','ETH','SOL','XRP','DOGE','ADA','ZEC','NEAR','ALGO','TAO','STRK','PEPE','DOT','SUI','UNI']
viol=[]
for s in syms:
    c=candles(s,'1h',30)
    closed=[x for x in c if x.get('confirm')==1]
    last=closed[-1]
    r1=(last['c']/last['o']-1)*100
    vols=[x.get('vol',0) for x in closed[:-1]]
    m=statistics.mean(vols); sd=statistics.stdev(vols) if len(vols)>2 else 0
    vz=(last.get('vol',0)-m)/sd if sd else 0
    if r1<=-1.5:
        viol.append({'sym':s,'r1':round(r1,2),'vz':round(vz,2),'close':last['c']})
out['violence_22h'] = viol

# 3. stress reading #5: 24h rotation spread
rets={}
for s in ['BTC','ZEC','NEAR','ALGO','TAO','STRK']:
    c=candles(s,'1h',26)
    rets[s]=round((c[-1]['c']/c[-25]['c']-1)*100,2)
qb=(rets['ZEC']+rets['NEAR']+rets['ALGO'])/3
out['r24'] = rets
out['spread_pp'] = round(qb-rets['BTC'],2)
out['exzec_spread_pp'] = round((rets['NEAR']+rets['ALGO'])/2-rets['BTC'],2)

# 4. STRK violence print (20:07) status: print close vs now
sc=candles('STRK','1h',6)
out['strk_now'] = round(candles('STRK','1m',1)[-1]['c'],5)

# 5. ALGO print +4h outcome: print candle 18:00 close 0.11311 vs 22:00 candle close
ac=[x for x in candles('ALGO','1h',6) if x.get('confirm')==1]
algo_close=ac[-1]['c']
out['algo_print_plus4h_close'] = round(algo_close,5)
out['algo_plus4h_ret_pct'] = round((algo_close/0.11311-1)*100,2)

print(json.dumps(out,indent=1))
