param([int]$Workers = 10, [string]$Shards = "even", [string]$NodeName = "windows-arm64")
$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PythonExe = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$WorkerScript = Join-Path $ProjectRoot "src\worker_dock_24_7.py"
$StateDir = Join-Path $ProjectRoot "state"
$LogDir = Join-Path $ProjectRoot "logs"
$PidFile = Join-Path $StateDir "dock_worker.pid"
$StdoutLog = Join-Path $LogDir "dock_stdout.log"
$StderrLog = Join-Path $LogDir "dock_stderr.log"

if (-not (Test-Path $PythonExe)) { throw "Python x64 venv not found at $PythonExe" }
New-Item -ItemType Directory -Force -Path $StateDir, $LogDir | Out-Null

if (Test-Path $PidFile) {
    $existingPid = (Get-Content $PidFile -ErrorAction SilentlyContinue | Select-Object -First 1).Trim()
    if ($existingPid -match '^\d+$') {
        $proc = Get-CimInstance Win32_Process -Filter "ProcessId = $existingPid" -ErrorAction SilentlyContinue
        if ($proc -and $proc.CommandLine -like "*worker_dock_24_7.py*") {
            Write-Output "OpenAgingDock worker already running (PID=$existingPid)."
            exit 0
        }
    }
}

$env:OPENBLAS_CORETYPE = "SANDYBRIDGE"
$proc = Start-Process `
    -FilePath $PythonExe `
    -ArgumentList @("-u", $WorkerScript, "--workers", "$Workers", "--shards", "$Shards", "--node-name", "$NodeName", "--low-priority") `
    -WorkingDirectory $ProjectRoot `
    -WindowStyle Hidden `
    -RedirectStandardOutput $StdoutLog `
    -RedirectStandardError $StderrLog `
    -PassThru

Set-Content -Path $PidFile -Value $proc.Id -Encoding ascii
Write-Output "Started OpenAgingDock 24/7 worker (PID=$($proc.Id), Workers=$Workers)."
