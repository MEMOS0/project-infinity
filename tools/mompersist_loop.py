import subprocess,time,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
while True:
 try:subprocess.run([sys.executable,os.path.join(HERE,'mompersist_snapshot.py')],capture_output=True,timeout=120)
 except Exception:pass
 time.sleep(4*3600)
