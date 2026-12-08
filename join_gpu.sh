#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/MrZaow/open-aging-dock.git"
TARBALL_URL="https://github.com/MrZaow/open-aging-dock/archive/refs/heads/main.tar.gz"
DEFAULT_DIR="$HOME/open-aging-dock"

has_real_git() {
  if [ "$(uname -s)" = "Darwin" ]; then
    xcode-select -p >/dev/null 2>&1 && command -v git >/dev/null 2>&1
  else
    command -v git >/dev/null 2>&1
  fi
}

clean_and_pull() {
  if has_real_git && [ -d ".git" ]; then
    git checkout -- docs/ state/gpu_md_results.json state/audited.json state/finalist_enrichment.json 2>/dev/null || true
    git pull --ff-only origin main || true
  else
    curl -fsSL "$TARBALL_URL" | tar -xz --strip-components=1
  fi
}

echo "=== OpenAgingDock — Worker GPU MD 24/7 (OpenMM 310 K) ==="

if [ -f "src/worker_gpu_md.py" ]; then
  cd "$(pwd)"
elif [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/src/worker_gpu_md.py" ]; then
  cd "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
elif [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." 2>/dev/null && pwd)/src/worker_gpu_md.py" ]; then
  cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
else
  if has_real_git; then
    if [ -d "$DEFAULT_DIR/.git" ]; then
      git -C "$DEFAULT_DIR" checkout -- docs/ state/gpu_md_results.json state/audited.json state/finalist_enrichment.json 2>/dev/null || true
      git -C "$DEFAULT_DIR" pull --ff-only origin main || true
    elif [ -d "$DEFAULT_DIR" ]; then
      curl -fsSL "$TARBALL_URL" | tar -xz --strip-components=1 -C "$DEFAULT_DIR"
    else
      git clone "$REPO_URL" "$DEFAULT_DIR"
    fi
  else
    mkdir -p "$DEFAULT_DIR"
    curl -fsSL "$TARBALL_URL" | tar -xz --strip-components=1 -C "$DEFAULT_DIR"
  fi
  cd "$DEFAULT_DIR"
fi

export PATH="$HOME/.local/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
  echo "[1/3] Installation rapide de uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi

if [ ! -x ".venv/bin/python" ]; then
  echo "[2/3] Installation Python 3.12 + RDKit / Meeko / Gemmi..."
  uv venv --python 3.12 .venv
  uv pip install --python .venv/bin/python rdkit meeko gemmi numpy scipy requests
fi
uv pip install --python .venv/bin/python openmm pdbfixer >/dev/null

NODE_NAME="${OAD_NODE:-}"
EXTRA_ARGS=(--perpetual)
if [ -n "$NODE_NAME" ]; then
  EXTRA_ARGS+=(--node-name "$NODE_NAME")
fi
if [ "${OAD_AUTO_UPDATE:-0}" = "1" ]; then
  EXTRA_ARGS+=(--auto-update)
fi

export OAD_WRAPPER=1

echo ""
echo "[3/3] Lancement worker GPU MD perpétuel : node=${NODE_NAME:-auto-anonyme} | auto-update=${OAD_AUTO_UPDATE:-0}"
echo "      Ctrl+C pour arrêter proprement."
echo ""

while true; do
  set +e
  if [ "$(uname -s)" = "Darwin" ]; then
    caffeinate -is .venv/bin/python -u src/worker_gpu_md.py "${EXTRA_ARGS[@]}"
  else
    nice -n 10 .venv/bin/python -u src/worker_gpu_md.py "${EXTRA_ARGS[@]}"
  fi
  rc=$?
  set -e
  if [ "${OAD_AUTO_UPDATE:-0}" = "1" ] && [ "$rc" -eq 42 ]; then
    echo "[auto-update] Mise à jour détectée sur origin/main, redémarrage GPU MD..."
    clean_and_pull
    sleep 2
    continue
  fi
  exit "$rc"
done
