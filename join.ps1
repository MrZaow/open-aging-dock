$ErrorActionPreference = "Stop"

$RepoUrl = "https://github.com/MrZaow/open-aging-dock.git"
$ZipUrl = "https://github.com/MrZaow/open-aging-dock/archive/refs/heads/main.zip"
$DefaultDir = Join-Path $env:USERPROFILE "open-aging-dock"

Write-Host "=== OpenAgingDock - Rejoindre le calcul 3D distribue (Windows) ===" -ForegroundColor Cyan

# 1. Resolve, clone, or download repository (works with or without Git)
if (Test-Path "src\worker_dock_24_7.py") {
    $WorkDir = (Get-Location).Path
} elseif ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "src\worker_dock_24_7.py"))) {
    $WorkDir = $PSScriptRoot
} elseif ($PSScriptRoot -and (Test-Path (Join-Path (Split-Path -Parent $PSScriptRoot) "src\worker_dock_24_7.py"))) {
    $WorkDir = Split-Path -Parent $PSScriptRoot
} else {
    $gitCmd = Get-Command git -ErrorAction SilentlyContinue
    if ($gitCmd) {
        if (Test-Path (Join-Path $DefaultDir ".git")) {
            Write-Host "[0/4] Mise a jour du depot existant..."
            git -C $DefaultDir checkout -- docs/ results/ 2>$null | Out-Null
            git -C $DefaultDir pull --ff-only origin main 2>$null | Out-Null
        } else {
            Write-Host "[0/4] Clonage du depot dans $DefaultDir..."
            git clone $RepoUrl $DefaultDir
        }
    } else {
        Write-Host "[0/4] Telechargement sans Git via archive GitHub..."
        New-Item -ItemType Directory -Force -Path $DefaultDir | Out-Null
        $tmpZip = Join-Path $env:TEMP "open-aging-dock-main.zip"
        $tmpExtract = Join-Path $env:TEMP "open-aging-dock-extract"
        if (Test-Path $tmpExtract) { Remove-Item -Recurse -Force $tmpExtract }
        Invoke-WebRequest -Uri $ZipUrl -OutFile $tmpZip -UseBasicParsing
        Expand-Archive -Path $tmpZip -DestinationPath $tmpExtract -Force
        $inner = Get-ChildItem -Path $tmpExtract -Directory | Select-Object -First 1
        if (-not $inner) { throw "Archive GitHub invalide." }
        Copy-Item -Path (Join-Path $inner.FullName "*") -Destination $DefaultDir -Recurse -Force
        Remove-Item -Force $tmpZip -ErrorAction SilentlyContinue
        Remove-Item -Recurse -Force $tmpExtract -ErrorAction SilentlyContinue
    }
    $WorkDir = $DefaultDir
}

Set-Location $WorkDir

# 2. Ensure uv is installed
$env:Path = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:Path"
$uvCmd = Get-Command uv -ErrorAction SilentlyContinue
if (-not $uvCmd) {
    Write-Host "[1/4] Installation rapide de uv..."
    powershell -NoProfile -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    $env:Path = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:Path"
}
$uvExe = (Get-Command uv -ErrorAction Stop).Source

# 3. Create Python 3.12 x64 + RDKit / Meeko / Gemmi venv if missing (works on x64 and ARM64 Windows)
$VenvPython = Join-Path $WorkDir ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    Write-Host "[2/4] Installation Python 3.12 + RDKit / Meeko / Gemmi..."
    & $uvExe venv --python cpython-3.12-windows-x86_64 .venv
    & $uvExe pip install --python $VenvPython rdkit meeko gemmi numpy scipy requests
}

# 4. Download native AutoDock Vina 1.2.7 Windows binary if missing
$VinaExe = Join-Path $WorkDir "bin\vina.exe"
if (-not (Test-Path $VinaExe)) {
    Write-Host "[3/4] Telechargement d'AutoDock Vina 1.2.7 (Windows)..."
    New-Item -ItemType Directory -Force -Path (Join-Path $WorkDir "bin") | Out-Null
    $VinaUrl = "https://github.com/ccsb-scripps/AutoDock-Vina/releases/download/v1.2.7/vina_1.2.7_win.exe"
    Invoke-WebRequest -Uri $VinaUrl -OutFile $VinaExe -UseBasicParsing
}

# 5. Launch safe-by-default low-priority worker (leaves 2 CPU cores free, opt-in GitHub submit & auto-update)
$LogicalCpu = (Get-CimInstance Win32_ComputerSystem).NumberOfLogicalProcessors
if (-not $LogicalCpu -or $LogicalCpu -lt 2) { $LogicalCpu = 4 }
$DefaultWorkers = if ($LogicalCpu -gt 3) { $LogicalCpu - 2 } else { 2 }
$Workers = if ($env:OAD_WORKERS) { [int]$env:OAD_WORKERS } else { $DefaultWorkers }
$NodeName = if ($env:OAD_NODE) { $env:OAD_NODE } else { "" }
$DisplayNode = if ($NodeName) { $NodeName } else { "auto-anonyme" }
$Shards = if ($env:OAD_SHARDS) { $env:OAD_SHARDS } else { "auto" }

$env:OPENBLAS_CORETYPE = "SANDYBRIDGE"
$env:OAD_WRAPPER = "1"

$WorkerArgs = @("-u", "src\worker_dock_24_7.py", "--workers", "$Workers", "--shards", "$Shards", "--low-priority")
if ($NodeName) { $WorkerArgs += @("--node-name", $NodeName) }
if ($env:OAD_GITHUB_SUBMIT -eq "1") { $WorkerArgs += "--auto-submit" }
if ($env:OAD_AUTO_UPDATE -eq "1") { $WorkerArgs += "--auto-update" }

Write-Host ""
Write-Host "[4/4] Lancement du worker : node=$DisplayNode | coeurs=$Workers/$LogicalCpu | shards=$Shards" -ForegroundColor Green
Write-Host "      Mode sur par defaut : alias anonyme | 0 acces GitHub | 0 auto-update distant (OAD_OFFLINE=1 supporte)."
Write-Host "      Appuie sur Ctrl+C a tout moment pour arreter proprement."
Write-Host ""

while ($true) {
    & $VenvPython @WorkerArgs
    if ($env:OAD_AUTO_UPDATE -eq "1" -and $LASTEXITCODE -eq 42) {
        Write-Host "[auto-update] Mise a jour detectee sur origin/main, redemarrage automatique..." -ForegroundColor Yellow
        if (Test-Path (Join-Path $WorkDir ".git")) {
            git -C $WorkDir checkout -- docs/ results/ state/gpu_md_results.json state/audited.json state/finalist_enrichment.json 2>$null | Out-Null
            git -C $WorkDir pull --ff-only origin main 2>$null | Out-Null
        }
        Start-Sleep -Seconds 2
        continue
    }
    break
}
