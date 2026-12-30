import json, sys
sys.path.insert(0,'.')
def norm_ct(x):
    return str(x or '').replace(' UTC','').strip()

def load_outcomes():
    rows=[]
    for l in open('03_MARKET_INTELLIGENCE/timeseries/violence-print-outcomes.jsonl'):
        try: rows.append(json.loads(l))
        except: pass
    return rows

def cluster_key(p):
    import datetime
    t=p.get('candle_ts') or 0
    return (p.get('sym'), int(t//86400))  # same asset same day = same cluster

def report(mark=8):
    rows=[p for p in load_outcomes() if p.get('mark_h')==mark and p.get('fwd_xs') is not None]
    clusters={}
    for p in rows:
        clusters.setdefault(cluster_key(p),[]).append(p)
    pos_c=sum(1 for v in clusters.values() if sum(x['fwd_xs'] for x in v)/len(v)>0)
    print(f'mark h{mark}: raw prints {len(rows)} | independent clusters {len(clusters)} | positive clusters {pos_c} ({round(pos_c/max(len(clusters),1)*100)}%)')
    print('cluster detail:')
    for (sym,day),v in sorted(clusters.items(), key=lambda kv: kv[0][1]):
        mxs=sum(x['fwd_xs'] for x in v)/len(v)
        print(f'  {sym} day{day}: {len(v)} prints, mean xs {round(mxs,2)}%')
if __name__=='__main__':
    for m in (8,12):
        report(m); print()
