$scripts = @('feature_builder.py','derivatives_collector.py','multi_flow_collector.py','flow_collector.py','outcome_labeler.py','collector.py','guardian.py')
$procs = Get-CimInstance Win32_Process -Filter "name like 'python%'"
foreach ($p in $procs) {
  foreach ($s in $scripts) {
    if ($p.CommandLine -like ('*tools/' + $s + '*') -or $p.CommandLine -like ('*tools\' + $s + '*')) { Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue }
  }
}
foreach ($s in $scripts) {
  Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList ('tools/' + $s) -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
}
