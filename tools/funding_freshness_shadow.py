# forward-shadow engine for fresh extreme-negative funding prints
# hypothesis: first transition into <=-1 bp-per-8h funding can produce slow 24-72h BTC-adjusted recovery; chronic funding is a separate class
import json,time,os,sys,datetime
sys.path.insert(0,'tools')
from scan import get
import portfolios
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/funding-freshness.jsonl';LOCK=f'{BASE}/funding-freshness.lock'
PT='09_PORTFOLIOS/Experimental/PT11.json'
PT12='09_PORTFOLIOS/Experimental/PT12.json'
SYMS=['ETH','SOL','TAO','NEAR','ZEC','SUI','VVV','PEPE','ALGO','STRK','DOGE','XRP','ADA','LINK','LTC','AVAX','UNI','BCH','DOT']
COST=0.0015
try:
    import msvcrt
    try:
        _lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
    except (PermissionError,OSError):
        sys.exit(0)
except Exception:
    pass

def loadpt(path=PT):
    if os.path.exists(path):return json.load(open(path))
    fresh=path==PT
    return {'id':'PT11' if fresh else 'PT12','name':'fresh-extreme-funding-shadow' if fresh else 'chronic-extreme-funding-shadow','cash':200.0,'positions':[], 'started':'2026-12-27T19:00Z','realized':0.0,'trades':[],
            'rules':'shadow only: enter $10 after a '+('fresh transition into' if fresh else 'chronic continuation of')+' <=-1 bp/8h funding; max5 positions; catastrophic -8% or72h time stop; no profit target; entries allowed 0-4h after print because delayed-entry backtest remained robust'}
def savept(p,path=PT):
 json.dump(p,open(path+'.tmp','w'),indent=1)
 os.replace(path+'.tmp',path)
def append(x):open(OUT,'a').write(json.dumps(x)+'\n')

def latest_deriv(sym):
    try:
        rows=[json.loads(x) for x in open('03_MARKET_INTELLIGENCE/timeseries/derivatives.jsonl') if x.strip()]
        for r in reversed(rows):
            if sym in r:return r[sym]
    except Exception:pass
    return {}

def funding_state(sym):
    rows=sorted(get(f'https://www.okx.com/api/v5/public/funding-rate-history?instId={sym}-USDT-SWAP&limit=4')['data'],key=lambda r:int(r['fundingTime']))
    if len(rows)<2:return None
    vals=[]
    for i,r in enumerate(rows):
        ih=8
        if i:
            dt=(int(r['fundingTime'])-int(rows[i-1]['fundingTime']))/3600000
            if dt>0:ih=dt
        vals.append({'ts':int(r['fundingTime']),'raw_bp':float(r['fundingRate'])*10000,'norm_bp8':float(r['fundingRate'])*10000*8/ih})
    cur=vals[-1];prev=vals[-2]
    cur['fresh']=cur['norm_bp8']<=-1 and prev['norm_bp8']>-1
    cur['chronic']=cur['norm_bp8']<=-1 and prev['norm_bp8']<=-1
    return cur,vals
def manage(pf):
    now=time.time()
    for p in pf['positions']:
        if p.get('status','open')!='open':continue
        try:cur=portfolios.px(p['sym'])
        except Exception:continue
        ret=cur/p['entry']-1;age=(now-p['opened'])/3600
        if ret<=-0.08 or age>=72:
            proceeds=p['qty']*cur*(1-COST);pf['cash']+=proceeds;pf['realized']+=proceeds-p['cost']
            p.update(status='closed',exit=cur,exit_reason=f'funding-shadow ret{ret*100:+.1f}%/age{age:.1f}h')
            pf['trades'].append(dict(p))
while True:
    try:
        pf=loadpt(PT);pf12=loadpt(PT12);manage(pf);manage(pf12)
        open_count=sum(1 for p in pf['positions'] if p.get('status','open')=='open')
        open_count12=sum(1 for p in pf12['positions'] if p.get('status','open')=='open')
        for sym in SYMS:
            try:
                st=funding_state(sym)
                if not st:continue
                cur,vals=st
                row={'ts':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sym':sym,**cur,'prev_norm_bp8':vals[-2]['norm_bp8']}
                # append only when this funding print is new for the symbol; the loop wakes every30m but funding prints are sparse
                try:
                    prior=[]
                    if os.path.exists(OUT):
                        prior=[json.loads(x) for x in open(OUT) if x.strip() and json.loads(x).get('sym')==sym]
                    seen_ts=set()
                    for q in prior:
                        v=q.get('fundingTime') or q.get('ts')
                        seen_ts.add(str(v))
                    if str(cur.get('ts')) not in seen_ts and str(cur.get('fundingTime')) not in seen_ts:
                        append(row)
                except Exception:
                    append(row)
                age_min=(time.time()*1000-cur['ts'])/60000
                dup=any(p.get('funding_ts')==cur['ts'] and p['sym']==sym for p in pf['positions'])
                open_same=any(p.get('status','open')=='open' and p['sym']==sym for p in pf['positions'])
                if cur['fresh'] and age_min<=240 and not dup and not open_same and open_count<5 and pf['cash']>=10:
                    price=portfolios.px(sym);cost=10.0;qty=cost*(1-COST)/price
                    pf['positions'].append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt11-fresh-extreme-funding-v0.1','funding_ts':cur['ts'],'funding_norm_bp8':cur['norm_bp8'],'entry_forecast_funding_bp8':latest_deriv(sym).get('funding_bp_per8h'),'entry_premium_bp':latest_deriv(sym).get('premium_bp'),'entry_oi_usd':latest_deriv(sym).get('oi_usd')})
                    pf['cash']-=cost;open_count+=1
                dup12=any(p.get('funding_ts')==cur['ts'] and p['sym']==sym for p in pf12['positions'])
                open_same12=any(p.get('status','open')=='open' and p['sym']==sym for p in pf12['positions'])
                if cur['chronic'] and age_min<=240 and not dup12 and not open_same12 and open_count12<5 and pf12['cash']>=10:
                    price=portfolios.px(sym);cost=10.0;qty=cost*(1-COST)/price
                    pf12['positions'].append({'sym':sym,'qty':qty,'entry':price,'cost':cost,'opened':time.time(),'status':'open','rules_version':'pt12-chronic-extreme-funding-v0.1','funding_ts':cur['ts'],'funding_norm_bp8':cur['norm_bp8'],'entry_forecast_funding_bp8':latest_deriv(sym).get('funding_bp_per8h'),'entry_premium_bp':latest_deriv(sym).get('premium_bp'),'entry_oi_usd':latest_deriv(sym).get('oi_usd')})
                    pf12['cash']-=cost;open_count12+=1
            except Exception as sym_err:
                try:
                    append({'ts':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sym':sym,'loop_error':str(sym_err)[:200]})
                except Exception:
                    pass
        savept(pf,PT);savept(pf12,PT12)
    except Exception as e:
        append({'ts':datetime.datetime.now(datetime.timezone.utc).isoformat(),'error':str(e)})
    time.sleep(1800)
