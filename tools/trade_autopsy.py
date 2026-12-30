"""Multi-dimensional autopsy of closed trades: MFE/MAE, capture efficiency, costs, hold time, exit type."""
import json,sys,time,statistics
from datetime import datetime,timezone
sys.path.insert(0,'tools')
from scan import candles
OUT='15_OPERATIONS/trade-autopsy.json'
LOCK_PATH='15_OPERATIONS/trade-autopsy.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass

def parse(ts):
 try:return datetime.fromisoformat(str(ts).replace('Z','+00:00')).timestamp()
 except:return None
def classify(reason):
 r=(reason or '').lower()
 if 'invalidation' in r:return 'invalidation/stop'
 if 'target' in r:return 'target'
 if 'thesis' in r:return 'thesis/manual'
 if 'manual partial' in r:return 'manual-partial'
 return 'other'
def analyze_close(t,opens):
 sym=t.get('sym');entry=float(t.get('entry') or 0);exitp=float(t.get('px') or 0);qty=float(t.get('qty') or 0)
 if not sym or not entry or not exitp or not qty:return None
 close_ts=parse(t.get('ts'))
 open_row=None
 candidates=[o for o in opens if o.get('sym')==sym and parse(o.get('opened_utc')) and parse(o.get('opened_utc'))<=close_ts+60]
 for o in candidates:
  if abs(float(o.get('qty') or 0)/qty-1)<0.02:
   open_row=o;break
 if open_row is None and candidates:
  # partial closes often have half the opening qty; use the latest same-symbol open with matching entry price
  same_entry=[o for o in candidates if entry and abs(float(o.get('entry') or 0)/entry-1)<0.002]
  open_row=(same_entry or candidates)[-1]
 open_ts=parse((open_row or {}).get('opened_utc')) or close_ts
 mfe=mae=None;capture=None;hold_min=None
 try:
  cs=candles(sym,'15m',100)
  win=[c for c in cs if open_ts*1000<=c['ts']<=close_ts*1000+60000]
  if win:
   hi=max(c['h'] for c in win);lo=min(c['l'] for c in win)
   mfe=(hi/entry-1)*100;mae=(lo/entry-1)*100
   if hi>entry:capture=(exitp-entry)/(hi-entry)
   hold_min=(close_ts-open_ts)/60
 except Exception:pass
 notional=qty*entry
 cost=(float(t.get('exit_cost') or 0)+float(t.get('entry_cost_alloc') or 0))
 gross=qty*(exitp-entry)
 return {
  'sym':sym,'qty':qty,'entry':entry,'exit':exitp,'close_ts':t.get('ts'),'reason':t.get('reason'),'exit_type':classify(t.get('reason')),
  'pnl':float(t.get('pnl') or 0),'gross_before_cost_approx':gross,'cost':cost,'cost_pct_notional':100*cost/notional if notional else None,
  'notional':notional,'hold_minutes':hold_min,'mfe_pct':mfe,'mae_pct':mae,'capture_ratio_of_mfe':capture,
 }
def cycle():
 led=json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
 opens=[t for t in led.get('trades',[]) if t.get('action')=='open']
 closes=[t for t in led.get('trades',[]) if 'close' in str(t.get('action',''))]
 rows=[x for x in (analyze_close(t,opens) for t in closes) if x]
 agg={}
 for r in rows:
  k=r['exit_type'];g=agg.setdefault(k,{'n':0,'pnl':0,'cost':0,'captures':[],'mfes':[]})
  g['n']+=1;g['pnl']+=r['pnl'];g['cost']+=r['cost']
  if r['capture_ratio_of_mfe'] is not None:g['captures'].append(r['capture_ratio_of_mfe'])
  if r['mfe_pct'] is not None:g['mfes'].append(r['mfe_pct'])
 for g in agg.values():
  g['pnl']=round(g['pnl'],4);g['cost']=round(g['cost'],4)
  g['mean_capture_ratio']=round(statistics.mean(g['captures']),3) if g['captures'] else None
  g['mean_mfe_pct']=round(statistics.mean(g['mfes']),3) if g['mfes'] else None
 out={'ts':datetime.now(timezone.utc).isoformat(),'note':'descriptive autopsy; small sample, no rule promotion','rows':rows,'aggregate_by_exit_type':agg}
 json.dump(out,open(OUT,'w'),indent=1)
 print('trade autopsy written',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('trade autopsy err',repr(e),flush=True)
  time.sleep(900)
