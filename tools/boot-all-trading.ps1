# boot resilience: resurrect full trading measurement chain after VM restart
Start-Sleep -Seconds 60
$pi = "C:\Users\Administrator\repos\PROJECT_INFINITY"
$ll = "C:\Users\Administrator\repos\LEVERAGE_LAB"
$py = "C:\Program Files\Python313\python.exe"
# PI daemon fleet (script kills stale tools* pythons first — harmless at boot)
& powershell -ExecutionPolicy Bypass -File "$pi\restart-all-daemons.ps1"
# core measurement chain (NOT covered by the fleet script)
Start-Process -FilePath $py -ArgumentList '-u','tools/scanloop.py' -WorkingDirectory $pi -WindowStyle Hidden
Start-Process -FilePath $py -ArgumentList '-u','tools/monitor_v2.py','loop' -WorkingDirectory $ll -WindowStyle Hidden
Start-Process -FilePath $py -ArgumentList '-u','tools/strategy_daemon.py','loop' -WorkingDirectory $ll -WindowStyle Hidden
Start-Process -FilePath $py -ArgumentList '-u','tools/shadow_loop.py' -WorkingDirectory $ll -WindowStyle Hidden
