param([string]$name)
$procs=Get-CimInstance Win32_Process -Filter "name like 'python%'"
foreach($p in $procs){ if($p.CommandLine -like ('*'+$name+'*')){ Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue } }
Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList ('tools/'+$name) -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
