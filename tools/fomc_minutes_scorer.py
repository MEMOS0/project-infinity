"""FOMC minutes language scorer for Dec30 2026 release.
Downloads official minutes PDF once available, extracts hawkish/dovish counting language.
Research telemetry only; final interpretation still requires committee review.
"""
import json,os,re,subprocess,sys,tempfile,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/fomc-minutes-score.jsonl';LOCK=f'{BASE}/fomc-minutes-score.lock'
URL='https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20261209.pdf'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
PATTERNS={
 'hawkish':[
  r'almost all participants[^.]{0,180}(further increases|additional increases|higher)',
  r'most participants[^.]{0,180}(further increases|additional increases|higher)',
  r'inflation[^.]{0,120}(elevated|urgent|persistent|unacceptable)',
  r'(larger|50 basis point)[^.]{0,120}(increase|move)',
  r'upside risks[^.]{0,120}inflation',
  r'labor market[^.]{0,120}(tight|strong)'
 ],
 'dovish':[
  r'(some|several|a few) participants[^.]{0,180}(pause|hold|patient)',
  r'uncertainty[^.]{0,120}(elevated|high)',
  r'labor market[^.]{0,120}(cool|loosen|soften)',
  r'downside risks[^.]{0,120}(employment|activity|growth)',
  r'ample reserves',
  r'data[- ]dependent'
 ]}
def cycle():
 try:
  req=urllib.request.Request(URL,headers={'User-Agent':'Mozilla/5.0'})
  data=urllib.request.urlopen(req,timeout=20).read()
 except Exception as e:
  print('minutes not available',type(e).__name__,flush=True);return
 fd,path=tempfile.mkstemp(suffix='.pdf');os.close(fd);open(path,'wb').write(data)
 txtpath=path+'.txt'
 try:
  subprocess.run(['pdftotext','-layout',path,txtpath],check=True,timeout=20)
  text=open(txtpath,errors='ignore').read()
 except Exception as e:
  print('pdf extract err',repr(e),flush=True);return
 low=re.sub(r'\s+',' ',text.lower())
 res={'ts':datetime.now(timezone.utc).isoformat(),'url':URL,'available':True,'matches':{},'hawkish_count':0,'dovish_count':0}
 for side,pats in PATTERNS.items():
  hits=[]
  for pat in pats:
   for m in re.finditer(pat,low):hits.append(low[max(0,m.start()-90):m.end()+140])
  res['matches'][side]=hits[:30];res[side+'_count']=len(hits)
 res['net_language_score']=res['hawkish_count']-res['dovish_count']
 open(OUT,'a').write(json.dumps(res)+'\n')
 print('minutes scored hawk/dove/net',res['hawkish_count'],res['dovish_count'],res['net_language_score'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('fomc scorer err',repr(e),flush=True)
  time.sleep(1800)
