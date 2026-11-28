#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "=== OpenAgingDock — Setup natif MacBook M1 (Apple Silicon) ==="

if ! command -v uv >/dev/null 2>&1; then
  echo "[1/4] Installation de uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
else
  echo "[1/4] uv déjà installé : $(uv --version)"
fi

echo "[2/4] Environnement Python 3.12 arm64 + RDKit/Meeko/Gemmi..."
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python rdkit meeko gemmi numpy scipy requests

echo "[3/4] Téléchargement d'AutoDock Vina 1.2.7 natif macOS arm64..."
mkdir -p bin
VINA_URL="https://github.com/ccsb-scripps/AutoDock-Vina/releases/download/v1.2.7/vina_1.2.7_mac_aarch64"
curl -L -o bin/vina "$VINA_URL"
chmod +x bin/vina

echo "[4/4] Vérification binaire & Python..."
./bin/vina --version
.venv/bin/python -c "import rdkit, meeko, gemmi; print('RDKit:', rdkit.__version__, '| Meeko:', meeko.__version__)"

echo ""
echo "Setup terminé ! Pour lancer le worker 24/7 sur ton MacBook M1 (shards impairs) :"
echo "  caffeinate -is .venv/bin/python -u src/worker_dock_24_7.py --workers 6 --shards odd --node-name macbook-m1"
