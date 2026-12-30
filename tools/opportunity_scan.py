"""Broad top-volume opportunity scan: funding extremes and large movers. Logs candidates only; execution still requires validation gates."""
import json,time,requests,datetime,sys,statistics
sys.path.insert(0,'tools')
OUT='03_MARKET_INTELLIGENCE/timeseries/opportunity-scan.jsonl'

KNOWN_FUNDING_VALIDATION = {
 'STRK': 'negative funding not standalone edge in current rally regime; positive funding marked stronger continuation',
 'PEPE': '1-4h broad negative funding refuted cost-adjusted; 24h effect mostly right-tail/median-negative',
 'ZEC': 'negative funding after prior 24h strength historically bearish in current sample',
 'UNI': 'negative funding historically bearish in validation screen',
 'NEAR': 'extreme negative funding refuted as standalone bullish evidence',
 'WLD': 'negative funding candidate rejected after validation screen',
 'DOGE': 'negative funding right-tail only, no robust median edge'
}


def scan():
    tick=requests.get('https://www.okx.com/api/v5/market/tickers?instType=SPOT',timeout=10).json()['data']
    rows=[]
    for x in tick:
        if not x['instId'].endswith('-USDT'):continue
        try:
            vol=float(x['volCcy24h']);ch=(float(x['last'])/float(x['open24h'])-1)*100
            rows.append((vol,x['instId'].replace('-USDT',''),ch,float(x['last'])))
        except Exception:pass
    rows.sort(reverse=True)
    out=[]
    for vol,sym,ch,last in rows[:25]:
        if sym in ['USDC','USDT']:continue
        fund=None;fund8=None;interval_h=None;fund_z=None;fund_pct=None;fund_mean=None
        try:
            f=requests.get(f'https://www.okx.com/api/v5/public/funding-rate?instId={sym}-USDT-SWAP',timeout=5).json()['data'][0]
            fund=float(f['fundingRate'])*1e4
            h=requests.get(f'https://www.okx.com/api/v5/public/funding-rate-history?instId={sym}-USDT-SWAP&limit=100',timeout=5).json().get('data',[])
            if len(h)>=2:
                interval_h=max(1,round((int(h[0]['fundingTime'])-int(h[1]['fundingTime']))/3600000))
                fund8=fund*8/interval_h
            try:
                vals=[float(z['fundingRate'])*1e4 for z in h]
                if len(vals)>=20:
                    fund_mean=statistics.mean(vals)
                    sd=statistics.pstdev(vals) or 1e-9
                    fund_z=(fund-fund_mean)/sd if fund is not None else None
                    fund_pct=sum(v<=fund for v in vals)/len(vals) if fund is not None else None
            except Exception:pass
        except Exception:pass
        rec={'sym':sym,'vol24h_usdt':vol,'chg24h_pct':ch,'px':last,'funding_bp_raw':fund,'funding_interval_h':interval_h,'funding_bp_per8h':fund8,'funding_mean100_bp':fund_mean,'funding_z100':fund_z,'funding_percentile100':fund_pct}
        norm=fund8 if fund8 is not None else fund
        abnormal_negative=(fund_z is not None and fund_z<=-1.5 and (fund_pct or 1)<=0.1)
        if abnormal_negative or (norm is not None and abs(norm)>=1.0) or abs(ch)>=5:
            rec['flag']='abnormal_negative_funding' if abnormal_negative else ('funding_extreme_normed' if norm is not None and abs(norm)>=1.0 else 'large_mover')
            rec['research_only']=True
            rec['execution_gate']='no trade implied; requires asset-specific validation, cost hurdle, regime/catalyst committee, and setup-registry active status'
            if sym in KNOWN_FUNDING_VALIDATION:
                rec['known_funding_validation']=KNOWN_FUNDING_VALIDATION[sym]
            out.append(rec)
    row={'ts':datetime.datetime.now(datetime.timezone.utc).isoformat(),'candidates':out}
    with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
    print(json.dumps(row),flush=True)

if __name__=='__main__':
    while True:
        try:scan()
        except Exception as e:print('opportunity scan error',repr(e),flush=True)
        time.sleep(1800)
