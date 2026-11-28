$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PidFile = Join-Path $ProjectRoot "state\dock_worker.pid"

function Stop-ProcessTree([int]$ParentId) {
    $children = Get-CimInstance Win32_Process -Filter "ParentProcessId = $ParentId" -ErrorAction SilentlyContinue
    foreach ($c in $children) {
        Stop-ProcessTree -ParentId ([int]$c.ProcessId)
    }
    Stop-Process -Id $ParentId -Force -ErrorAction SilentlyContinue
}

if (Test-Path $PidFile) {
    $pidStr = (Get-Content $PidFile -ErrorAction SilentlyContinue | Select-Object -First 1).Trim()
    if ($pidStr -match '^\d+$') {
        Stop-ProcessTree -ParentId ([int]$pidStr)
        Write-Output "Stopped OpenAgingDock worker tree (PID=$pidStr)."
    }
    Remove-Item $PidFile -Force -ErrorAction SilentlyContinue
} else {
    Write-Output "No dock_worker.pid found."
}
