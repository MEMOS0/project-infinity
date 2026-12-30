"""Auto-backup daemon: commits PROJECT_INFINITY state every 2h, pushes if origin exists."""
import subprocess, time, os

os.chdir(r'C:\Users\Administrator\repos\PROJECT_INFINITY')

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

while True:
    run('git add -A')
    msg = time.strftime('backup snapshot %Y-%m-%d %H:%M UTC', time.gmtime())
    r = run(f'git commit -m "{msg}"')
    has_remote = 'origin' in run('git remote').stdout
    if has_remote:
        p = run('git push origin main')
        status = 'pushed' if p.returncode == 0 else 'push-fail'
    else:
        status = 'no-remote'
    committed = 'nothing' if 'nothing to commit' in (r.stdout + r.stderr) else 'committed'
    print(time.strftime('%H:%M'), committed, status, flush=True)
    time.sleep(7200)
