$procs = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'news_collector|data_health' }
foreach($p in $procs){ Stop-Process -Id $p.ProcessId -Force }
Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList 'tools/news_collector.py' -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList 'tools/data_health.py' -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
