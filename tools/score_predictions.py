"""score expired or resolved predictions against market data.
Automatic for price-scorable predictions; external/manual predictions stay open until evidence is logged.
"""
import json, sys, os, time

LOCK_PATH='12_PREDICTIONS/Active_Predictions/score-predictions.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass
sys.path.insert(0,'tools')
from datetime import datetime, timezone, timedelta
from scan import candles

PRED_PATH = '12_PREDICTIONS/Active_Predictions/predictions.jsonl'
SCORED_DIR = '12_PREDICTIONS/Scored_Predictions'
os.makedirs(SCORED_DIR, exist_ok=True)
MANUAL = {'P-004','P-007','P-009','P-018','P-020','P-022','P-032'}


def now():
    return datetime.now(timezone.utc)


def created_expiry(p):
    tsv = p.get('ts') or p.get('created_utc')
    created = datetime.fromisoformat(tsv.replace('Z','+00:00'))
    expv = p.get('expires_utc') or p.get('score_after_utc') or p.get('score_after')
    if expv:
        try:return created, datetime.fromisoformat(str(expv).replace('Z','+00:00'))
        except Exception:pass
    h = p.get('horizon','72h')
    n = int(h.replace('h','').replace('d',''))
    hours = n*24 if 'd' in h else n
    return created, created + timedelta(hours=hours)


def load():
    return [json.loads(l) for l in open(PRED_PATH) if l.strip()]


def save_all(rows):
    with open(PRED_PATH,'w') as f:
        for r in rows:
            f.write(json.dumps(r)+'\n')


def write_score(p, hit, detail):
    p['status'] = 'hit' if hit else 'miss'
    p['scored_utc'] = now().isoformat()
    p['score_detail'] = detail
    out = os.path.join(SCORED_DIR, f"{p['id']}.json")
    json.dump({'prediction': p, 'hit': hit, 'detail': detail, 'scored_utc': p['scored_utc']}, open(out,'w'), indent=1)
    return out


def candles_since(sym, bar, since):
    # use enough candles for the full window plus buffer; OKX max 300
    hours = max(1, int((now()-since).total_seconds()/3600)+2)
    mult = {'15m':4,'1H':1,'4H':0.25,'1D':1/24}.get(bar,1)
    limit = min(300, int(hours*mult)+8)
    return [c for c in candles(sym,bar,limit) if c['ts']/1000 >= since.timestamp()-3600]


def barrier_before(sym, high_barrier, low_barrier, since):
    cs = candles_since(sym,'1H',since)
    high_i = low_i = None
    for i,c in enumerate(cs):
        if high_i is None and c['h'] >= high_barrier: high_i = i
        if low_i is None and c['l'] <= low_barrier: low_i = i
    if high_i is None and low_i is None: return None, 'neither barrier touched yet'
    if high_i is not None and (low_i is None or high_i < low_i): return True, f'high {high_barrier} touched before low {low_barrier}'
    if low_i is not None and (high_i is None or low_i < high_i): return False, f'low {low_barrier} touched before high {high_barrier}'
    return None, 'same-candle ambiguity — conservative no-score'


def score_market(p):
    pid=p['id']; created,expiry=created_expiry(p)
    expired = now() >= expiry
    er = p.get('entry_ref') or {}
    if er.get('sym') and er.get('up_barrier') and er.get('down_barrier'):
        res, why = barrier_before(er['sym'], float(er['up_barrier']), float(er['down_barrier']), created)
        if res is not None:
            return res, why
        if expired:
            return False, 'expired without up barrier before down barrier'
        return None, why
    if pid=='P-001':
        res,why=barrier_before('TAO',200,175,created)
        if res is not None: return res,why
        if expired: return False,'expired without 200 before 175'
        return None,why
    elif pid=='P-002':
        if expired:
            cs=candles_since('BTC','4H',created)
            mx=max((c['c'] for c in cs if c.get('confirm',1)==1), default=0)
            return mx<=51000, f'max closed 4h {mx}'
    elif pid=='P-003':
        if expired:
            z=candles_since('ZEC','1D',created); b=candles_since('BTC','1D',created)
            zr=z[-1]['c']/z[0]['o']-1; br=b[-1]['c']/b[0]['o']-1
            return zr>br, f'ZEC {zr*100:+.2f}% vs BTC {br*100:+.2f}%'
    elif pid=='P-005':
        # scoring becomes possible only after the Monday Asia window starts; exact candle window intentionally narrow
        start=datetime(2026,12,28,0,0,tzinfo=timezone.utc) if created < datetime(2026,12,28,0,0,tzinfo=timezone.utc) else created
        end=start+timedelta(hours=8)
        if now()>=end:
            raw=candles_since('TAO','15m',start)
            cs=[c for c in raw if start.timestamp() <= c['ts']/1000 < end.timestamp()]
            touch_i = next((i for i,c in enumerate(cs) if c['l']<=182.3), None)
            high_i = next((i for i,c in enumerate(cs) if c['h']>=190), None)
            if touch_i is None:
                return False,'asia window ended without low<=182.3'
            if high_i is not None and high_i < touch_i:
                return False,'190 broke before 182.3 retrace'
            if high_i == touch_i:
                return False,'same-candle barrier ambiguity scored conservatively as miss'
            return True,f'182.3 retrace occurred before any 190 break (touch index {touch_i})'
    elif pid=='P-006':
        cs=candles_since('NEAR','4H',created)
        for c in cs:
            if c.get('confirm',1)==1 and c['c']>2.31:
                return True,f'4h close {c["c"]} above pivot'
        if expired: return False,'expired without 4h close above 2.31'
        return None,'no confirmed 4h close above pivot yet'
    elif pid=='P-008':
        cs=candles_since('ALGO','1H',created)
        if any(c['h']>=0.115 for c in cs): return True,'high touched 0.115'
        if expired: return False,'expired without high above 0.115'
        return None,'no 0.115 touch yet'
    elif pid=='P-010':
        res,why=barrier_before('TAO',184,181,created)
        if res is not None: return res,why
        if expired: return False,'expired without reclaiming 184 before 181'
        return None,why
    elif pid=='P-011':
        cs=candles_since('NEAR','1H',created)
        if any(c['l']<=2.14 for c in cs): return False,'low touched/broke 2.14'
        if expired:
            cur=cs[-1]['c'] if cs else 0
            return cur>2.14, f'24h elapsed, price {cur}'
    elif pid=='P-012':
        if expired:
            cs=candles_since('NEAR','1H',created)
            cur=cs[-1]['c'] if cs else 0
            ref=float(p.get('ref_price',0))
            return cur>ref, f'24h close {cur} vs ref {ref}'
        return None,'24h horizon not expired'
    elif pid=='P-013':
        if expired:
            zc=candles_since('ZEC','1H',created); tc=candles_since('TAO','1H',created)
            zref=float(p.get('zec_ref',0)); tref=float(p.get('tao_ref',0))
            zr=(zc[-1]['c']/zref-1)*100 if zc and zref else 0
            tr=(tc[-1]['c']/tref-1)*100 if tc and tref else 0
            return zr-tr>2.0, f'ZEC {zr:+.2f}% vs TAO {tr:+.2f}%, spread {zr-tr:+.2f}pp'
        return None,'24h horizon not expired'
    elif pid=='P-014':
        res,why=barrier_before('VVV',34.5,31.9,created)
        if res is not None: return res,why
        if expired: return False,'expired without 34.5 before 31.9'
        return None,why
    elif pid=='P-027':
        if expired:
            tc=candles_since('TAO','15m',created); bc=candles_since('BTC','15m',created)
            if tc and bc:
                tr=(tc[-1]['c']/186.81-1)*100; br=(bc[-1]['c']/50062.7-1)*100
                return tr<br, f'TAO {tr:+.2f}% vs BTC {br:+.2f}% from 20:05 activation baselines'
        return None,'4h window not expired'
    return None,'not yet scorable or not expired'


def score():
    preds=load(); changed=False
    open_count=scored_count=0
    for p in preds:
        if p.get('status','open')!='open':
            scored_count+=1; continue
        if p['id'] in MANUAL:
            open_count+=1
            print(f"  {p['id']}: manual/external evidence required")
            continue
        try:
            hit,detail=score_market(p)
        except Exception as e:
            print(f"  {p['id']}: scorer error {e!r}")
            open_count+=1
            continue
        if hit is not None:
            out=write_score(p,hit,detail); changed=True; scored_count+=1
            print(f"  {p['id']}: {'HIT' if hit else 'MISS'} — {detail} ({out})")
        else:
            open_count+=1
            created,expiry=created_expiry(p)
            rem=(expiry-now()).total_seconds()/3600
            print(f"  {p['id']}: open | {rem:.1f}h remaining | {detail} | conf {p['confidence']}")
    if changed: save_all(preds)
    print(f"Predictions: {open_count} open, {scored_count} scored")

if __name__=='__main__':
    while True:
        try:
            score()
        except Exception as e:
            print('score predictions err', repr(e), flush=True)
        time.sleep(900)
