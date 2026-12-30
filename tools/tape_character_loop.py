import subprocess, sys, time
while True:
    try:
        subprocess.run([sys.executable, 'tools/tape_character.py'], timeout=120, capture_output=True)
    except Exception:
        pass
    time.sleep(900)
