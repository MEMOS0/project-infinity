# boot resilience: start all PROJECT_INFINITY + LEVERAGE_LAB daemons after VM restart
Start-Sleep -Seconds 45  # let network/services settle
$pi = "C:\Users\Administrator\repos\PROJECT_INFINITY"
$ll = "C:\Users\Administrator\repos\LEVERAGE_LAB"
$py = "C:\Program Files\Python313\python.exe"
function running($pat) {
    return (Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match $pat }).Count -gt 0
}
Set-Location $pi
if (-not (running 'scanloop.py')) { Start-Process -FilePath $py -ArgumentList '-u','tools/scanloop.py' -WorkingDirectory $pi -WindowStyle Hidden }
Set-Location $ll
if (-not (running 'monitor_v2')) { Start-Process -FilePath $py -ArgumentList '-u','tools/monitor_v2.py','loop' -WorkingDirectory $ll -WindowStyle Hidden }
if (-not (running 'strategy_daemon')) { Start-Process -FilePath $py -ArgumentList '-u','tools/strategy_daemon.py','loop' -WorkingDirectory $ll -WindowStyle Hidden }
if (-not (running 'shadow_loop')) { Start-Process -FilePath $py -ArgumentList '-u','tools/shadow_loop.py' -WorkingDirectory $ll -WindowStyle Hidden }
