"""github repo activity monitor — key catalyst repos"""
import json, urllib.request, os
def getx(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=12).read())
REPOS = [('anthropics/crypto-notes','evidence/audit updates'),('bitcoin/bips','PQ BIP draft watch')]
STATE = '12_PREDICTIONS/repo_seen.json'
def scan():
    seen = json.load(open(STATE)) if os.path.exists(STATE) else {}
    out = []
    for repo, why in REPOS:
        try:
            d = getx(f'https://api.github.com/repos/{repo}/commits?per_page=1')
            if d:
                latest = d[0]['sha'][:10]
                key = repo
                if seen.get(key) != latest:
                    if key in seen: out.append((repo, why, latest))
                    seen[key] = latest
        except Exception: pass
    json.dump(seen, open(STATE,'w'))
    return out
if __name__ == '__main__':
    r = scan()
    print('repo changes:', r if r else 'none (seeded)')
