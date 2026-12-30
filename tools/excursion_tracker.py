"""Position-level MFE/MAE tracker.
Tracks maximum favorable/adverse excursion for every open PT1 position using live prices plus 1m candles.
Archives final excursion state when positions close so stop/target geometry can be validated instead of narrated.
"""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
import portfolios
from scan import candles

LEDGER='09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
BASE='15_OPERATIONS'
STATE=f'{BASE}/position-excursions.json'
ARCHIVE=f'{BASE}/position-excursion-archive.jsonl'
SNAP=f'{BASE}/position-excursion-snapshots.jsonl'
LOCK_PATH=f'{BASE}/excursion-tracker.lock'

try:
    import msvcrt
    try:_lock=open(LOCK_PATH,'w+b')
    except (PermissionError,OSError):sys.exit(0)
    _lock.write(b'0');_lock.flush();_lock.seek(0)
    try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
    except OSError:sys.exit(0)
except ImportError:
    pass


def nowiso():return datetime.now(timezone.utc).isoformat()

def load_state():
    try:return json.load(open(STATE))
    except Exception:return {}

def save_state(x):
    tmp=STATE+'.tmp';json.dump(x,open(tmp,'w'),indent=1);os.replace(tmp,STATE)

def parse_open_ts(p):
    try:return datetime.fromisoformat(str(p.get('opened_utc')).replace('Z','+00:00')).timestamp()*1000
    except Exception:return 0

def seed_from_candles(sym,entry,opened_ms):
    max_px=entry;min_px=entry;max_ts=None;min_ts=None
    try:
        # Latest 300 1m candles cover five hours, enough for current short-term mandate.
        cs=candles(sym,'1m',300)
        for c in cs:
            if c['ts'] < opened_ms-60000:continue
            if c['h']>max_px:max_px=c['h'];max_ts=c['ts']
            if c['l']<min_px:min_px=c['l'];min_ts=c['ts']
    except Exception:
        pass
    return max_px,min_px,max_ts,min_ts

def init_rec(p):
    entry=float(p['entry']);opened=parse_open_ts(p)
    max_px,min_px,max_ts,min_ts=seed_from_candles(p['sym'],entry,opened)
    return {
        'position_id':p.get('id'),'sym':p['sym'],'entry':entry,'opened_utc':p.get('opened_utc'),
        'max_px':max_px,'min_px':min_px,'max_ts':max_ts,'min_ts':min_ts,
        'mfe_pct':(max_px/entry-1)*100,'mae_pct':(min_px/entry-1)*100,
        'invalidation':p.get('invalidation'),'t1':p.get('t1'),'t2':p.get('t2'),
        'last_px':entry,'last_ts':nowiso(),'status':'open','updates':0
    }

def update_with_price(rec,px,tsms=None):
    entry=rec['entry']
    if px>rec.get('max_px',entry):rec['max_px']=px;rec['max_ts']=tsms or int(time.time()*1000)
    if px<rec.get('min_px',entry):rec['min_px']=px;rec['min_ts']=tsms or int(time.time()*1000)
    rec['mfe_pct']=(rec['max_px']/entry-1)*100
    rec['mae_pct']=(rec['min_px']/entry-1)*100
    rec['last_px']=px;rec['last_ts']=nowiso();rec['updates']=rec.get('updates',0)+1

def update_extreme(rec, px, tsms=None):
    entry = rec['entry']
    if px > rec.get('max_px', entry):
        rec['max_px'] = px; rec['max_ts'] = tsms or int(time.time() * 1000)
    if px < rec.get('min_px', entry):
        rec['min_px'] = px; rec['min_ts'] = tsms or int(time.time() * 1000)
    rec['mfe_pct'] = (rec['max_px'] / entry - 1) * 100
    rec['mae_pct'] = (rec['min_px'] / entry - 1) * 100


def update_with_recent_candles(rec):
    try:
        cs=candles(rec['sym'],'1m',4)
        for c in cs:
            update_extreme(rec,c['h'],c['ts'])
            update_extreme(rec,c['l'],c['ts'])
    except Exception:
        pass

def close_archive(rec,led):
    # annotate final close information if findable
    sym=rec['sym']
    closes=[t for t in led.get('trades',[]) if t.get('sym')==sym and str(t.get('action','')).startswith('close')]
    if closes:
        rec['final_close']=closes[-1]
    rec['status']='closed';rec['closed_detected_utc']=nowiso()
    with open(ARCHIVE,'a') as f:f.write(json.dumps(rec)+'\n')

def cycle():
    led=json.load(open(LEDGER))
    open_positions=[p for p in led.get('positions',[]) if p.get('status')=='open']
    open_ids={p.get('id') for p in open_positions}
    st=load_state()
    for p in open_positions:
        pid=p.get('id')
        if pid not in st or st[pid].get('status')!='open':
            if pid not in st:
                st[pid]=init_rec(p)
            else:
                st[pid]['status']='open'
        rec=st[pid]
        try:
            px=portfolios.px(rec['sym'])
            if px:update_with_price(rec,px)
        except Exception:pass
        update_with_recent_candles(rec)
    # archive positions no longer open
    remove=[]
    for pid,rec in list(st.items()):
        if rec.get('status')=='open' and pid not in open_ids:
            close_archive(rec,led)
            remove.append(pid)
    for pid in remove:st.pop(pid,None)
    if open_positions:
        with open(SNAP,'a') as f:
            for p in open_positions:
                rec=st.get(p.get('id'))
                if rec:
                    f.write(json.dumps({'ts':nowiso(),'position_id':rec['position_id'],'sym':rec['sym'],'px':rec.get('last_px'),'mfe_pct':rec.get('mfe_pct'),'mae_pct':rec.get('mae_pct'),'max_px':rec.get('max_px'),'min_px':rec.get('min_px')})+'\n')
    save_state(st)
    print('excursions updated',len(open_positions),flush=True)

if __name__=='__main__':
    while True:
        try:cycle()
        except Exception as e:print('excursion tracker err',repr(e),flush=True)
        time.sleep(60)
