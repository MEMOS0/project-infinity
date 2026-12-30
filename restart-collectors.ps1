$names=@('collector.py','flow_collector.py','derivatives_collector.py','multi_flow_collector.py','feature_builder.py','outcome_labeler.py')
$procs=Get-CimInstance Win32_Process -Filter "name like 'python%'"
foreach($p in $procs){
  foreach($n in $names){
    if($p.CommandLine -like ('*'+$n+'*')){ Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue }
  }
}
foreach($n in $names){
  Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList ('tools/'+$n) -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
}
Start-Sleep -Seconds 1
Get-CimInstance Win32_Process -Filter "name like 'python%'" | Select-Object ProcessId,CommandLine | Format-Table -AutoSize
