$procs = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'intuition_shadow_v03' }
foreach($p in $procs){ Stop-Process -Id $p.ProcessId -Force }
Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList 'tools/intuition_shadow_v03.py' -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
