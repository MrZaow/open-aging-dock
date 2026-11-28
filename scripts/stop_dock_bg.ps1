$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PidFile = Join-Path $ProjectRoot "state\dock_worker.pid"
if (-not (Test-Path $PidFile)) {
    Write-Output "No dock_worker.pid found."
    exit 0
}
$pidStr = (Get-Content $PidFile -ErrorAction SilentlyContinue | Select-Object -First 1).Trim()
if ($pidStr -match '^\d+$') {
    $mainPid = [int]$pidStr
    $children = Get-CimInstance Win32_Process -Filter "ParentProcessId = $mainPid" -ErrorAction SilentlyContinue
    foreach ($c in $children) {
        Stop-Process -Id $c.ProcessId -Force -ErrorAction SilentlyContinue
    }
    Stop-Process -Id $mainPid -Force -ErrorAction SilentlyContinue
    Write-Output "Stopped OpenAgingDock worker (PID=$mainPid)."
}
Remove-Item $PidFile -Force -ErrorAction SilentlyContinue
