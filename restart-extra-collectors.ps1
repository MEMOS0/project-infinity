foreach($n in @('zec_shielded_collector.py','tao_burn_collector.py','near_revenue_collector.py','intents_health_collector.py')){
  Start-Process -FilePath 'C:\Program Files\Python313\python.exe' -ArgumentList ('tools/'+$n) -WorkingDirectory 'C:\Users\Administrator\repos\PROJECT_INFINITY' -WindowStyle Hidden
}
Start-Sleep -Seconds 1
Get-CimInstance Win32_Process -Filter "name like 'python%'" | Select-Object ProcessId,CommandLine | Format-Table -AutoSize
