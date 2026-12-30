"""MFE/MAE analytics dashboard.
Turns raw excursion tracking into stop/target diagnostics. Does not promote new stop/target rules until enough closed forward samples exist.
"""
import json, os, statistics, time
from datetime import datetime, timezone

STATE='15_OPERATIONS/position-excursions.json'
ARCHIVE='15_OPERATIONS/position-excursion-archive.jsonl'
AUTOPSY='15_OPERATIONS/trade-autopsy.json'
OUT_JSON='15_OPERATIONS/mfe-mae-dashboard.json'
OUT_MD='15_OPERATIONS/mfe-mae-dashboard.md'

def risk_pct(entry,inv):
    try:return (entry/inv-1)*100 if entry and inv and entry>inv else None
    except Exception:return None

def rows_open():
    try:st=json.load(open(STATE))
    except Exception:return []
    out=[]
    for rec in st.values():
        entry=rec.get('entry');last=rec.get('last_px');inv=rec.get('invalidation')
        cur=(last/entry-1)*100 if entry and last else None
        mfe=rec.get('mfe_pct');mae=rec.get('mae_pct')
        rp=risk_pct(entry,inv)
        out.append({**rec,
            'current_return_pct':cur,
            'capture_of_mfe':(cur/mfe) if mfe and mfe>0 and cur is not None else None,
            'adverse_used_of_stop':(abs(mae)/rp) if mae is not None and rp else None,
            'dist_to_inv_pct':((last/inv)-1)*100 if last and inv else None,
            'dist_to_t1_pct':((rec.get('t1')/last)-1)*100 if last and rec.get('t1') else None,
            'dist_to_t2_pct':((rec.get('t2')/last)-1)*100 if last and rec.get('t2') else None,
        })
    return out

def archived_rows():
    rows=[]
    if os.path.exists(ARCHIVE):
        for line in open(ARCHIVE):
            try:rows.append(json.loads(line))
            except Exception:pass
    return rows

def autopsy_rows():
    try:x=json.load(open(AUTOPSY));return x.get('rows',[])
    except Exception:return []

def summarize_closed():
    rows=[]
    # new high-resolution archive is preferred once it exists
    for r in archived_rows():
        final_ret=(r.get('exit_px')/r.get('entry')-1)*100 if r.get('exit_px') and r.get('entry') else None
        rows.append({'source':'excursion_archive','sym':r.get('sym'),'mfe_pct':r.get('mfe_pct'),'mae_pct':r.get('mae_pct'),'entry':r.get('entry'),'exit':r.get('exit_px'),'final_return_pct':final_ret,'capture_ratio_of_mfe':(final_ret/r.get('mfe_pct') if final_ret is not None and r.get('mfe_pct') else None),'inv':r.get('invalidation'),'t1':r.get('t1'),'t2':r.get('t2')})
    # backward-compatible lower-resolution autopsy rows
    for r in autopsy_rows():
        if r.get('mfe_pct') is not None or r.get('mae_pct') is not None:
            rows.append({'source':'trade_autopsy_15m','sym':r.get('sym'),'mfe_pct':r.get('mfe_pct'),'mae_pct':r.get('mae_pct'),'entry':r.get('entry'),'exit':r.get('exit'),'inv':r.get('invalidation'),'t1':r.get('t1'),'t2':r.get('t2'),'pnl':r.get('pnl'),'capture_ratio_of_mfe':r.get('capture_ratio_of_mfe')})
    mfes=[r['mfe_pct'] for r in rows if isinstance(r.get('mfe_pct'),(int,float))]
    maes=[r['mae_pct'] for r in rows if isinstance(r.get('mae_pct'),(int,float))]
    captures=[r['capture_ratio_of_mfe'] for r in rows if isinstance(r.get('capture_ratio_of_mfe'),(int,float))]
    return {
        'n':len(rows),
        'mfe_mean_pct':statistics.mean(mfes) if mfes else None,
        'mfe_median_pct':statistics.median(mfes) if mfes else None,
        'mae_mean_pct':statistics.mean(maes) if maes else None,
        'mae_median_pct':statistics.median(maes) if maes else None,
        'capture_ratio_mean':statistics.mean(captures) if captures else None,
        'capture_ratio_median':statistics.median(captures) if captures else None,
        'rows':rows,
    }

def build():
    closed=summarize_closed();op=rows_open()
    enough=closed['n']>=10
    rec={
        'ts':datetime.now(timezone.utc).isoformat(),
        'open_positions':op,
        'closed_summary':closed,
        'optimization_status':'insufficient closed high-quality samples; need at least 10 before stop/target grid claims' if not enough else 'ready for exploratory grid analysis',
        'hard_rule':'MFE/MAE diagnostics may generate hypotheses only; no stop/target promotion without forward validation and multiple-comparison control'
    }
    json.dump(rec,open(OUT_JSON,'w'),indent=1)
    lines=['# MFE/MAE Dashboard',rec['ts'],'','## Open positions']
    for r in op:
        lines.append(f"- {r['sym']} {r['position_id']}: now {r.get('current_return_pct'):+.2f}%, MFE {r.get('mfe_pct'):+.2f}%, MAE {r.get('mae_pct'):+.2f}%, capture {((r.get('capture_of_mfe') or 0)*100):.0f}% of MFE, adverse used {((r.get('adverse_used_of_stop') or 0)*100):.0f}% of stop distance")
    lines += ['','## Closed-trade excursion summary',f"- n={closed['n']}; MFE mean {closed['mfe_mean_pct']}; MAE mean {closed['mae_mean_pct']}; capture mean {closed['capture_ratio_mean']}",f"- Optimization status: {rec['optimization_status']}",'']
    for r in closed['rows']:
        if r.get('final_return_pct') is not None:
            lines.append(f"- {r['sym']} {r['source']}: final {r['final_return_pct']:+.2f}%, MFE {r.get('mfe_pct'):+.2f}%, MAE {r.get('mae_pct'):+.2f}%, capture {((r.get('capture_ratio_of_mfe') or 0)*100):.0f}%")
    lines += ['',rec['hard_rule']]
    open(OUT_MD,'w').write('\n'.join(lines))
    print('mfe/mae dashboard written',flush=True)

if __name__=='__main__':
    while True:
        try:build()
        except Exception as e:print('excursion analyzer err',repr(e),flush=True)
        time.sleep(300)
