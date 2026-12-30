Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'setup_watcher' } | Select-Object ProcessId,CommandLine | Format-List
