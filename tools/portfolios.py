# parallel experimental portfolios engine (master instructions section 14)
# PT1: active discretionary (mine) | PT2: passive BTC benchmark | PT3: legacy mean-reversion rules | PT4: breakout rules | PT5: cash | PT7: systemic-crash v1.8 shadow | PT8: systemic high-volume capitulation shadow | PT9: broad-crisis basket control shadow
import json, os, time, sys
sys.path.insert(0, 'tools')
from scan import get, candles
from candle_cache import hist as cached_hist

BASE = '09_PORTFOLIOS/Experimental'
os.makedirs(BASE, exist_ok=True)
UNI = ['TAO','ZEC','NEAR','SUI','ALGO','SOL','STRK']
PT7_UNI = ['ETH','SOL','XRP','DOGE','ADA','BCH','DOT','SUI','NEAR','TAO','ZEC','PEPE','UNI']
PT8_UNI = sorted(set(PT7_UNI+['ALGO','STRK','VVV','LINK','LTC','AVAX']))
SCAN_UNI = sorted(set(UNI+PT7_UNI+PT8_UNI))
EXEC_COST = 0.0015  # Binance-realistic taker fee 0.1% + slippage 0.05%, per side

def load(pid):
    f = f'{BASE}/{pid}.json'
    if os.path.exists(f): return json.load(open(f))
    return None

def save(pid, pf):
    _t=f'{BASE}/{pid}.json.tmp'
    json.dump(pf, open(_t,'w'), indent=1)
    os.replace(_t,f'{BASE}/{pid}.json')

def px(sym):
    return float(get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['last'])

def init_all():
    # PT2 passive BTC benchmark — backfilled to PT1 start (Dec 26 23:45 UTC, BTC ~49,300)
    if not load('PT2'):
        btc0 = 49300.0  # approx price at PT1 inception
        save('PT2', {'id':'PT2','name':'passive-btc','cash':0.0,'positions':[{'sym':'BTC','qty':200/btc0,'entry':btc0,'cost':200.0}], 'started':'2026-12-26T23:45Z','realized':0.0,'trades':[]})
    if not load('PT3'):
        save('PT3', {'id':'PT3','name':'mean-reversion','cash':200.0,'positions':[], 'started':'2026-12-27T09:00Z','realized':0.0,'trades':[],
                     'rules':'buy any UNI asset -4%+ in 24h w/o news catalyst; size $50; exit +3% or -3% or 48h'})
    if not load('PT4'):
        save('PT4', {'id':'PT4','name':'breakout','cash':200.0,'positions':[], 'started':'2026-12-27T09:00Z','realized':0.0,'trades':[],
                     'rules':'v2: buy UNI asset +3%/4h closed-candle momentum w/ vol>1.5x; no entry if +5%/24h already; max 1 pos per asset per 24h; size $50; exit +8%/-4%/24h or flat-to-negative after 12h'})
    if not load('PT5'):
        save('PT5', {'id':'PT5','name':'cash','cash':200.0,'positions':[], 'started':'2026-12-27T09:00Z','realized':0.0,'trades':[]})
    if not load('PT7'):
        save('PT7', {'id':'PT7','name':'systemic-crash-v18','cash':200.0,'positions':[], 'started':'2026-12-27T17:15Z','realized':0.0,'trades':[],
                     'rules':'shadow forward test of R-016 v1.8: only systemic broad-stress severe crashes; delayed +2h to +4.5h entry; $25; catastrophic -12% or 22h time stop; no profit target'})
    if not load('PT8'):
        save('PT8', {'id':'PT8','name':'systemic-highvol-capitulation','cash':200.0,'positions':[], 'started':'2026-12-27T17:25Z','realized':0.0,'trades':[],
                     'rules':'shadow forward test of R-017 v0.1: deep negative high-volume 4h capitulation candle, systemic breadth >=8, BTC28 negative; entry within15m after candle close; $20; max5 positions; catastrophic -10% or24h time stop; no profit target'})
    if not load('PT9'):
        save('PT9', {'id':'PT9','name':'broad-crisis-basket-control','cash':200.0,'positions':[], 'started':'2026-12-27T17:35Z','realized':0.0,'trades':[],
                     'rules':'control for PT8/R-017: when a systemic high-volume capitulation episode triggers, buy fixed broad liquid basket ETH/SOL/XRP/DOGE/ADA $10 each instead of selecting dumped assets; catastrophic -10% or24h time stop; no profit target'})
    if not load('PT10'):
        positions=[]
        for sym in ['TAO','ALGO','ETH','SUI','NEAR']:
            try:
                price=px(sym);cost=40.0;qty=cost*(1-EXEC_COST)/price
                positions.append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','benchmark':'implementation-quality-buyhold'})
            except Exception:pass
        save('PT10', {'id':'PT10','name':'implementation-quality-buyhold','cash':200.0-sum(p['cost'] for p in positions),'positions':positions, 'started':'2026-12-27T18:00Z','realized':0.0,'trades':[],
                     'rules':'passive benchmark: equal $40 buy-and-hold TAO/ALGO/ETH/SUI/NEAR implementation-quality basket; no active exits; used to test whether implementation quality itself produces alpha vs BTC'})

def eval_value(pf):
    tot = pf['cash']
    for p in pf['positions']:
        if p.get('status','open')=='open':
            tot += p['qty']*px(p['sym'])
    return tot

def check_rules():
    """rule-based portfolio logic — called each cycle"""
    for pid in ['PT3','PT4','PT7','PT8','PT9']:
        pf = load(pid)
        # exit checks
        for p in pf['positions']:
            if p.get('status','open')!='open': continue
            cur = px(p['sym'])
            ret = cur/p['entry']-1
            age_h = (time.time()-p['opened'])/3600
            exit_now, why = False, ''
            if pid=='PT3' and (ret>=0.08 or ret<=-0.08 or age_h>=48): exit_now, why = True, f"ret{ret*100:+.1f}%/age{age_h:.0f}h"
            if pid=='PT7' and (ret<=-0.12 or age_h>=22): exit_now, why = True, f"systemic-v18 ret{ret*100:+.1f}%/age{age_h:.0f}h"
            if pid in ['PT8','PT9'] and (ret<=-0.10 or age_h>=24): exit_now, why = True, f"systemic-capitulation ret{ret*100:+.1f}%/age{age_h:.0f}h"
            if pid=='PT4' and (ret>=0.08 or ret<=-0.04 or age_h>=24): exit_now, why = True, f"ret{ret*100:+.1f}%/age{age_h:.0f}h"
            if pid=='PT4' and p.get('rules_version')=='pt4-v2' and age_h>=12 and ret<=0:
                exit_now, why = True, f"no-follow-through ret{ret*100:+.1f}%/age{age_h:.0f}h"
            if exit_now:
                proceeds = p['qty']*cur*(1-EXEC_COST)  # taker fee + slippage out
                pf['cash'] += proceeds
                pf['realized'] += proceeds - p['cost']
                p['status']='closed'; p['exit']=cur; p['exit_reason']=why
                pf['trades'].append(dict(p))
        # entry checks
        for sym in SCAN_UNI:
            if pid in ['PT3','PT4'] and sym not in UNI: continue
            if pid=='PT7' and sym not in PT7_UNI: continue
            if pid=='PT8' and sym not in PT8_UNI: continue
            try:
                ch = px(sym)/float(get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['open24h'])-1
            except: continue
            exposure = sum(pp['cost'] for pp in pf['positions'] if pp.get('status','open')=='open')
            if pid=='PT3':
                open_same = any(pp['sym']==sym and pp.get('status','open')=='open' for pp in pf['positions'])
                cost = 0.0
                if not open_same and sym in ['ZEC','TAO','NEAR','SUI','SOL'] and ch<=-0.08:
                    cost = 25.0
                elif not open_same and sym in ['STRK','ALGO'] and ch<=-0.12:
                    cost = 15.0
                if cost and pf['cash']>=cost and exposure<75:
                    price = px(sym)
                    qty = cost*(1-EXEC_COST)/price
                    pf['positions'].append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt3-v3-asset-tiered'})
                    pf['cash'] -= cost
            if pid=='PT7':
                open_same = any(pp['sym']==sym and pp.get('status','open')=='open' for pp in pf['positions'])
                if not open_same and pf['cash']>=25 and exposure<75:
                    try:
                        cm=cached_hist(sym,'1H',pages=1)
                        ev=None
                        for t in sorted(cm):
                            if t-24*3600000 in cm:
                                prior=(cm[t]['c']/cm[t-24*3600000]['c']-1)*100
                                if prior<=-10:
                                    close_ms=t+3600000
                                    age=(time.time()*1000-close_ms)/3600000
                                    if 2<=age<=4.5: ev=(t,prior,age)
                        if ev:
                            evt,prior,age=ev
                            bc=cached_hist('BTC','1H',pages=1)
                            btc28=None
                            if evt in bc and evt-672*3600000 in bc: btc28=(bc[evt]['c']/bc[evt-672*3600000]['c']-1)*100
                            syscheck=['ETH','SOL','XRP','DOGE','ADA','LINK','LTC','BCH','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI']
                            priors=[]
                            for osym in syscheck:
                                if osym==sym:continue
                                oc=cached_hist(osym,'1H',pages=1)
                                if evt in oc and evt-24*3600000 in oc: priors.append((oc[evt]['c']/oc[evt-24*3600000]['c']-1)*100)
                            stress5=sum(x<=-5 for x in priors)
                            systemic=stress5>=max(8,int(len(priors)*0.4))
                            if btc28 is not None and btc28<0 and systemic:
                                price=px(sym);cost=25.0
                                qty=cost*(1-EXEC_COST)/price
                                pf['positions'].append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt7-r016-v1.8-systemic','event_ts':evt,'prior24_pct':prior,'stress5_breadth':stress5,'btc28_pct':btc28})
                                pf['cash']-=cost
                    except Exception:
                        pass
            if pid=='PT8':
                open_same = any(pp['sym']==sym and pp.get('status','open')=='open' for pp in pf['positions'])
                open_count = sum(1 for pp in pf['positions'] if pp.get('status','open')=='open')
                if not open_same and open_count<5 and pf['cash']>=20 and exposure<100:
                    try:
                        cm=cached_hist(sym,'1H',pages=1);ts=sorted(cm)
                        # latest completed candle only: its close time must be in the past
                        nowms=time.time()*1000
                        completed=[t for t in ts if t+3600000<=nowms]
                        if completed:
                            t=completed[-1];c=cm[t]
                            age_h=(nowms-(t+3600000))/3600000
                            if age_h<=0.25 and t-24*3600000 in cm and t-4*3600000 in cm:
                                ret4=(c['c']/cm[t-4*3600000]['c']-1)*100
                                vols=[cm[x]['vol'] for x in ts if t-24*3600000<=x<t]
                                if len(vols)>=12:
                                    import statistics
                                    vz=(c['vol']-statistics.mean(vols))/(statistics.pstdev(vols) or 1e-12)
                                    dup=any(pp.get('event_ts')==t for pp in pf['positions'])
                                    if ret4<-1.5 and c['c']<c['o'] and vz>=0.5 and not dup:
                                        bc=cached_hist('BTC','1H',pages=1)
                                        btc28=(bc[t]['c']/bc[t-672*3600000]['c']-1)*100 if t in bc and t-672*3600000 in bc else None
                                        priors=[]
                                        for osym in PT8_UNI:
                                            if osym==sym:continue
                                            oc=cached_hist(osym,'1H',pages=1)
                                            if t in oc and t-24*3600000 in oc:priors.append((oc[t]['c']/oc[t-24*3600000]['c']-1)*100)
                                        stress5=sum(x<=-5 for x in priors)
                                        if btc28 is not None and btc28<0 and stress5>=8:
                                            price=px(sym);cost=20.0
                                            qty=cost*(1-EXEC_COST)/price
                                            pf['positions'].append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt8-r017-v0.1-systemic-capitulation','event_ts':t,'ret4_pct':ret4,'volz':vz,'stress5_breadth':stress5,'btc28_pct':btc28})
                                            pf['cash']-=cost
                    except Exception:
                        pass
            if pid=='PT4' and str(pf.get('rules','')).startswith('SUSPENDED'):
                continue
            if pid=='PT4' and pf['cash']>=50 and exposure<100:
                recent_same_asset = any(pp['sym']==sym and time.time()-pp.get('opened',0)<86400 for pp in pf['positions'])
                already_extended_24h = ch>=0.05
                if not recent_same_asset and not already_extended_24h:
                    c4 = [x for x in candles(sym,'4H',10) if x.get('confirm',1)==1]
                    if len(c4) >= 4:
                        last = c4[-1]
                        ch4 = last['c']/last['o']-1
                        avgv = sum(x['vol'] for x in c4[:-1])/len(c4[:-1])
                        volx = last['vol']/avgv if avgv else 0
                        if ch4>=0.03 and volx>=1.5:
                            price = px(sym); cost = 50.0
                            qty = cost*(1-EXEC_COST)/price
                            pf['positions'].append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt4-v2'})
                            pf['cash'] -= cost
        if pid=='PT9':
            # episode-level control trigger: if any systemic capitulation candle is fresh, buy a fixed broad basket once per 20h
            recent_control=any(time.time()-pp.get('opened',0)<20*3600 for pp in pf['positions'])
            if not recent_control and pf['cash']>=50:
                try:
                    import statistics
                    trigger=None;nowms=time.time()*1000
                    for sym in PT8_UNI:
                        cm=cached_hist(sym,'1H',pages=1);ts=sorted(cm)
                        completed=[t for t in ts if t+3600000<=nowms]
                        if not completed:continue
                        t=completed[-1];c=cm[t];age_h=(nowms-(t+3600000))/3600000
                        if age_h>0.25 or t-24*3600000 not in cm or t-4*3600000 not in cm:continue
                        ret4=(c['c']/cm[t-4*3600000]['c']-1)*100
                        vols=[cm[x]['vol'] for x in ts if t-24*3600000<=x<t]
                        if len(vols)<12:continue
                        vz=(c['vol']-statistics.mean(vols))/(statistics.pstdev(vols) or 1e-12)
                        if not(ret4<-1.5 and c['c']<c['o'] and vz>=0.5):continue
                        bc=cached_hist('BTC','1H',pages=1)
                        btc28=(bc[t]['c']/bc[t-672*3600000]['c']-1)*100 if t in bc and t-672*3600000 in bc else None
                        priors=[]
                        for osym in PT8_UNI:
                            if osym==sym:continue
                            oc=cached_hist(osym,'1H',pages=1)
                            if t in oc and t-24*3600000 in oc:priors.append((oc[t]['c']/oc[t-24*3600000]['c']-1)*100)
                        stress5=sum(x<=-5 for x in priors)
                        if btc28 is not None and btc28<0 and stress5>=8:
                            trigger=(sym,t,ret4,vz,stress5,btc28);break
                    if trigger:
                        tsym,evt,ret4,vz,stress5,btc28=trigger
                        for leg in ['ETH','SOL','XRP','DOGE','ADA']:
                            price=px(leg);cost=10.0
                            qty=cost*(1-EXEC_COST)/price
                            pf['positions'].append({'sym':leg,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt9-r017-control-broad-basket','event_ts':evt,'trigger_sym':tsym,'trigger_ret4_pct':ret4,'trigger_volz':vz,'stress5_breadth':stress5,'btc28_pct':btc28})
                            pf['cash']-=cost
                except Exception:
                    pass
        save(pid, pf)

def report():
    lines=[]
    for pid in ['PT2','PT3','PT4','PT5','PT7','PT8','PT9','PT10','PT11','PT12','PT13']:
        pf = load(pid)
        if pf: lines.append(f"{pid} ({pf['name']}): ${eval_value(pf):.2f} realized {pf['realized']:+.2f}")
    return lines

if __name__=='__main__':
    init_all()
    check_rules()
    for l in report(): print(l)
