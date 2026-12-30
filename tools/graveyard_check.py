"""Check a proposed hypothesis against the hypothesis graveyard keyword fingerprint."""
import json,re,sys
G=json.load(open('02_RESEARCH/hypothesis-graveyard.json',encoding='utf-8'))
def stem(w):
 for suf in ('ing','ed','es','s'):
  if len(w)>4 and w.endswith(suf):return w[:-len(suf)]
 return w
def tokens(s):return set(stem(w) for w in re.findall(r'[a-z0-9]+',s.lower()))
def check(text):
 tt=tokens(text);out=[]
 for e in G['entries']:
  kw=set()
  for k in e.get('keywords',[]):kw |= tokens(k)
  hits=len(tt&kw);overlap=hits/(len(kw) or 1)
  if overlap>=0.3 or hits>=2:out.append({'id':e['id'],'overlap':round(overlap,2),'status':e['status'],'hypothesis':e['hypothesis'],'surviving_variant':e.get('surviving_variant')})
 return sorted(out,key=lambda x:x['overlap'],reverse=True)
if __name__=='__main__':
 print(json.dumps(check(' '.join(sys.argv[1:])),indent=1))
