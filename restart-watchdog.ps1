$procs = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'watchdog.py' }
foreach($p in $procs){ Stop-Process -Id $p.ProcessId -Force }
Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList 'tools/watchdog.py' -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
