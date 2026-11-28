$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/MrZaow/open-aging-dock.git"
$TargetDir = Join-Path $HOME "open-aging-dock"
$LocalCheck = Join-Path (Get-Location) "src\worker_dock_24_7.py"

if (Test-Path $LocalCheck) {
    $TargetDir = (Get-Location).Path
} elseif (Test-Path (Join-Path $TargetDir ".git")) {
    git -C $TargetDir pull --ff-only origin main
} else {
    git clone $RepoUrl $TargetDir
}

Set-Location $TargetDir

$VenvPy = Join-Path $TargetDir ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPy)) {
    $UvCmd = Get-Command uv -ErrorAction SilentlyContinue
    if (-not $UvCmd) {
        $UvLocal = Join-Path $HOME ".local\bin\uv.exe"
        if (Test-Path $UvLocal) { $UvExe = $UvLocal } else {
            powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
            $UvExe = Join-Path $HOME ".local\bin\uv.exe"
        }
    } else {
        $UvExe = $UvCmd.Source
    }
    & $UvExe venv --python cpython-3.12-windows-x86_64 .venv
    & $UvExe pip install --python $VenvPy rdkit meeko gemmi numpy scipy requests
}

$VinaExe = Join-Path $TargetDir "bin\vina.exe"
if (-not (Test-Path $VinaExe)) {
    New-Item -ItemType Directory -Force -Path (Join-Path $TargetDir "bin") | Out-Null
    Invoke-WebRequest -Uri "https://github.com/ccsb-scripps/AutoDock-Vina/releases/download/v1.2.7/vina_1.2.7_win.exe" -OutFile $VinaExe
}

$StartScript = Join-Path $TargetDir "scripts\start_dock_bg.ps1"
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $StartScript
