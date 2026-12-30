import sys,statistics,datetime,json
sys.path.insert(0,'tools')
from candle_cache import hist
sys.stdout.reconfigure(encoding='utf-8')
start=datetime.datetime(2026,12,27,20,0,36,tzinfo=datetime.timezone.utc)
end=datetime.datetime(2026,12,27,21,0,0,tzinfo=datetime.timezone.utc)
tt=hist('TAO','1m',pages=3,max_age_sec=30);bb=hist('BTC','1m',pages=3,max_age_sec=30)
minute=60000
smin=int(start.timestamp()*1000)//minute*minute;emin=int(end.timestamp()*1000)
keys=[k for k in sorted(tt) if smin<=k<emin]
if not keys:print('no data');raise SystemExit
base_tao=tt[smin]['o'] if smin in tt else tt[keys[0]]['o'];last=tt[keys[-1]]['c']
bkeys=[k for k in sorted(bb) if smin<=k<emin];base_btc=bb[smin]['o'] if smin in bb else bb[bkeys[0]]['o'];blast=bb[bkeys[-1]]['c']
tr=(last/base_tao-1)*100;br=(blast/base_btc-1)*100
vols=[tt[k]['vol'] for k in keys]
prior=[tt[k]['vol'] for k in sorted(tt) if smin-72*3600000<=k<smin]
pct=sum(v<=sum(vols)/len(vols) for v in prior)/len(prior)*100 if prior else None
res={'activation_utc':start.isoformat(),'window_end_utc':end.isoformat(),'minutes':len(keys),'tao_start':base_tao,'tao_last':last,'tao_ret_pct':tr,'btc_ret_pct':br,'tao_btc_adj_pp':tr-br,'total_tao_volume':sum(vols),'avg_minute_volume':sum(vols)/len(vols),'prior72h_avgvol_percentile':pct,'max_high':max(tt[k]['h'] for k in keys),'min_low':min(tt[k]['l'] for k in keys)}
print(json.dumps(res,indent=2))
