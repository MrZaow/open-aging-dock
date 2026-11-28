param(
    [int]$Workers = 10,
    [string]$Shards = "even",
    [string]$NodeName = "windows-arm64"
)
$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PythonExe = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$LoopScript = Join-Path $PSScriptRoot "run_worker_loop.ps1"
$StopScript = Join-Path $PSScriptRoot "stop_dock_bg.ps1"
$StateDir = Join-Path $ProjectRoot "state"
$LogDir = Join-Path $ProjectRoot "logs"
$PidFile = Join-Path $StateDir "dock_worker.pid"

if (-not (Test-Path $PythonExe)) { throw "Python x64 venv not found at $PythonExe" }
New-Item -ItemType Directory -Force -Path $StateDir, $LogDir | Out-Null

# Automatically stop any previous worker/loop so 1 click cleanly replaces it
if (Test-Path $PidFile) {
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $StopScript | Out-Null
    Start-Sleep -Seconds 1
}

$env:OPENBLAS_CORETYPE = "SANDYBRIDGE"
$proc = Start-Process `
    -FilePath "powershell.exe" `
    -ArgumentList @("-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden", "-File", $LoopScript, "-Workers", "$Workers", "-Shards", "$Shards", "-NodeName", "$NodeName") `
    -WorkingDirectory $ProjectRoot `
    -WindowStyle Hidden `
    -PassThru

Set-Content -Path $PidFile -Value $proc.Id -Encoding ascii
Write-Output "Started OpenAgingDock auto-updating 24/7 loop (PID=$($proc.Id), Workers=$Workers, Shards=$Shards)."
