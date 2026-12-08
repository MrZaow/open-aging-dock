$ErrorActionPreference = "Stop"

$RepoUrl = "https://github.com/MrZaow/open-aging-dock.git"
$ZipUrl = "https://github.com/MrZaow/open-aging-dock/archive/refs/heads/main.zip"
$DefaultDir = Join-Path $env:USERPROFILE "open-aging-dock"

Write-Host "=== OpenAgingDock - Validation GPU (Dynamique Moleculaire 310 K / OpenMM) ===" -ForegroundColor Cyan

# 1. Resolve, clone, or update repository
if (Test-Path "src\worker_gpu_md.py") {
    $WorkDir = (Get-Location).Path
} elseif ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "src\worker_gpu_md.py"))) {
    $WorkDir = $PSScriptRoot
} else {
    $gitCmd = Get-Command git -ErrorAction SilentlyContinue
    if ($gitCmd) {
        if (Test-Path (Join-Path $DefaultDir ".git")) {
            git -C $DefaultDir pull --ff-only origin main 2>$null | Out-Null
        } else {
            git clone $RepoUrl $DefaultDir
        }
    } else {
        New-Item -ItemType Directory -Force -Path $DefaultDir | Out-Null
        $tmpZip = Join-Path $env:TEMP "open-aging-dock-main.zip"
        $tmpExtract = Join-Path $env:TEMP "open-aging-dock-extract"
        if (Test-Path $tmpExtract) { Remove-Item -Recurse -Force $tmpExtract }
        Invoke-WebRequest -Uri $ZipUrl -OutFile $tmpZip -UseBasicParsing
        Expand-Archive -Path $tmpZip -DestinationPath $tmpExtract -Force
        $inner = Get-ChildItem -Path $tmpExtract -Directory | Select-Object -First 1
        Copy-Item -Path (Join-Path $inner.FullName "*") -Destination $DefaultDir -Recurse -Force
        Remove-Item -Force $tmpZip -ErrorAction SilentlyContinue
        Remove-Item -Recurse -Force $tmpExtract -ErrorAction SilentlyContinue
    }
    $WorkDir = $DefaultDir
}

Set-Location $WorkDir

# 2. Ensure uv + Python 3.12 + OpenMM / PDBFixer are installed
$env:Path = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:Path"
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    powershell -NoProfile -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    $env:Path = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:Path"
}
$uvExe = (Get-Command uv -ErrorAction Stop).Source

$VenvPython = Join-Path $WorkDir ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    & $uvExe venv --python cpython-3.12-windows-x86_64 .venv
    & $uvExe pip install --python $VenvPython rdkit meeko gemmi numpy scipy requests
}
& $uvExe pip install --python $VenvPython openmm pdbfixer

$NodeName = if ($env:OAD_NODE) { $env:OAD_NODE } else { "" }
$DisplayNode = if ($NodeName) { $NodeName } else { "auto-anonyme" }
$MaxCands = if ($env:OAD_GPU_MAX) { [int]$env:OAD_GPU_MAX } else { 10 }
$PsLen = if ($env:OAD_GPU_PS) { [double]$env:OAD_GPU_PS } else { 50.0 }
$env:OPENBLAS_CORETYPE = "SANDYBRIDGE"
$env:OAD_WRAPPER = "1"

$GpuArgs = @("-u", "src\worker_gpu_md.py", "--max-candidates", "$MaxCands", "--ps", "$PsLen")
if ($NodeName) { $GpuArgs += @("--node-name", $NodeName) }
if ($env:OAD_GPU_PERPETUAL -eq "1") { $GpuArgs += "--perpetual" }
if ($env:OAD_AUTO_UPDATE -eq "1") { $GpuArgs += "--auto-update" }

Write-Host "[GPU] Lancement de la validation MD 310 K ($PsLen ps, max=$MaxCands candidats, auto-update=$($env:OAD_AUTO_UPDATE -eq '1')) sur $DisplayNode..." -ForegroundColor Green
while ($true) {
    & $VenvPython @GpuArgs
    if ($env:OAD_AUTO_UPDATE -eq "1" -and $LASTEXITCODE -eq 42) {
        Write-Host "[auto-update] Mise a jour detectee sur origin/main, redemarrage GPU MD..." -ForegroundColor Yellow
        if (Test-Path (Join-Path $WorkDir ".git")) {
            git -C $WorkDir checkout -- docs/ results/ state/gpu_md_results.json state/audited.json state/finalist_enrichment.json 2>$null | Out-Null
            git -C $WorkDir pull --ff-only origin main 2>$null | Out-Null
        }
        Start-Sleep -Seconds 2
        continue
    }
    break
}
