param(
    [int]$Workers = 10,
    [string]$Shards = "even",
    [string]$NodeName = "windows-arm64"
)
$ErrorActionPreference = "Continue"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$PythonExe = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$WorkerScript = Join-Path $ProjectRoot "src\worker_dock_24_7.py"
$LogDir = Join-Path $ProjectRoot "logs"
$StdoutLog = Join-Path $LogDir "dock_stdout.log"
$StderrLog = Join-Path $LogDir "dock_stderr.log"

$env:OPENBLAS_CORETYPE = "SANDYBRIDGE"
$env:OAD_WRAPPER = "1"
Set-Location $ProjectRoot
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null

while ($true) {
    if (Test-Path (Join-Path $ProjectRoot ".git")) {
        try {
            git checkout -- docs/ results/ state/gpu_md_results.json state/audited.json state/finalist_enrichment.json 2>$null | Out-Null
            git pull --ff-only origin main 2>&1 | Out-File -FilePath $StdoutLog -Append -Encoding utf8
        } catch {
            "[auto-update] git pull skipped: $_" | Out-File -FilePath $StderrLog -Append -Encoding utf8
        }
    }

    $proc = Start-Process `
        -FilePath $PythonExe `
        -ArgumentList @("-u", $WorkerScript, "--workers", "$Workers", "--shards", "$Shards", "--node-name", "$NodeName", "--low-priority", "--auto-submit", "--auto-update") `
        -WorkingDirectory $ProjectRoot `
        -WindowStyle Hidden `
        -RedirectStandardOutput $StdoutLog `
        -RedirectStandardError $StderrLog `
        -Wait `
        -PassThru

    if ($proc.ExitCode -eq 42) {
        "[auto-update] Restarting worker on updated main..." | Out-File -FilePath $StdoutLog -Append -Encoding utf8
        Start-Sleep -Seconds 2
        continue
    }
    break
}
