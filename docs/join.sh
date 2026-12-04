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

echo "=== OpenAgingLab — Rejoindre le calcul 3D distribué ==="

# 1. Resolve, clone, or download repository (no Xcode CLT required on macOS)
if [ -f "src/worker_dock_24_7.py" ]; then
  cd "$(pwd)"
elif [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/src/worker_dock_24_7.py" ]; then
  cd "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
elif [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." 2>/dev/null && pwd)/src/worker_dock_24_7.py" ]; then
  cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
else
  if has_real_git; then
    if [ -d "$DEFAULT_DIR/.git" ]; then
      git -C "$DEFAULT_DIR" checkout -- docs/ results/ 2>/dev/null || true
      git -C "$DEFAULT_DIR" pull --ff-only origin main || true
    elif [ -d "$DEFAULT_DIR" ]; then
      echo "[0/4] Dossier tarball existant détecté — mise à jour via archive GitHub..."
      curl -fsSL "$TARBALL_URL" | tar -xz --strip-components=1 -C "$DEFAULT_DIR"
    else
      git clone "$REPO_URL" "$DEFAULT_DIR"
    fi
  else
    echo "[0/4] Téléchargement sans Git/Xcode CLT via archive GitHub..."
    mkdir -p "$DEFAULT_DIR"
    curl -fsSL "$TARBALL_URL" | tar -xz --strip-components=1 -C "$DEFAULT_DIR"
  fi
  cd "$DEFAULT_DIR"
fi

# 2. Ensure uv is installed (prepend ~/.local/bin before checking)
export PATH="$HOME/.local/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
  echo "[1/4] Installation rapide de uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi

# 3. Create native Python 3.12 + RDKit/Meeko/Gemmi venv if missing
if [ ! -x ".venv/bin/python" ]; then
  echo "[2/4] Installation Python 3.12 + RDKit / Meeko / Gemmi..."
  uv venv --python 3.12 .venv
  uv pip install --python .venv/bin/python rdkit meeko gemmi numpy scipy requests
fi

# 4. Download native AutoDock Vina 1.2.7 binary if missing
if [ ! -x "bin/vina" ]; then
  OS="$(uname -s)"
  ARCH="$(uname -m)"
  case "${OS}_${ARCH}" in
    Darwin_arm64)  ASSET="vina_1.2.7_mac_aarch64" ;;
    Darwin_x86_64) ASSET="vina_1.2.7_mac_x86_64" ;;
    Linux_x86_64)  ASSET="vina_1.2.7_linux_x86_64" ;;
    *)
      echo "Plateforme non supportée automatiquement: ${OS}_${ARCH}" >&2
      exit 1
      ;;
  esac
  echo "[3/4] Téléchargement d'AutoDock Vina 1.2.7 ($ASSET)..."
  mkdir -p bin
  curl -fsSL -o bin/vina "https://github.com/ccsb-scripps/AutoDock-Vina/releases/download/v1.2.7/$ASSET"
  chmod +x bin/vina
fi

# 5. Safe-by-default node, intensity level (light/balanced/max), & shard settings
NCPU="$(sysctl -n hw.ncpu 2>/dev/null || nproc 2>/dev/null || echo 4)"
LEVEL="$(printf '%s' "${OAD_LEVEL:-balanced}" | tr '[:upper:]' '[:lower:]')"
case "$LEVEL" in
  light|low|eco)
    DEFAULT_WORKERS=$(( (NCPU + 2) / 4 ))
    [ "$DEFAULT_WORKERS" -lt 1 ] && DEFAULT_WORKERS=1
    DEFAULT_GPU_MAX=5
    DEFAULT_GPU_EXPLICIT=0
    ;;
  max|full|turbo)
    DEFAULT_WORKERS=$(( (NCPU * 8 + 5) / 10 ))
    [ "$NCPU" -gt 3 ] && [ "$DEFAULT_WORKERS" -gt $((NCPU - 2)) ] && DEFAULT_WORKERS=$((NCPU - 2))
    [ "$DEFAULT_WORKERS" -lt 2 ] && DEFAULT_WORKERS=2
    DEFAULT_GPU_MAX=20
    DEFAULT_GPU_EXPLICIT=1
    ;;
  *)
    LEVEL="balanced"
    DEFAULT_WORKERS=$(( (NCPU + 1) / 2 ))
    [ "$NCPU" -gt 3 ] && [ "$DEFAULT_WORKERS" -gt $((NCPU - 2)) ] && DEFAULT_WORKERS=$((NCPU - 2))
    [ "$DEFAULT_WORKERS" -lt 2 ] && DEFAULT_WORKERS=2
    DEFAULT_GPU_MAX=10
    DEFAULT_GPU_EXPLICIT=0
    ;;
esac
[ "$DEFAULT_WORKERS" -gt "$NCPU" ] && DEFAULT_WORKERS="$NCPU"
WORKERS="${OAD_WORKERS:-$DEFAULT_WORKERS}"
NODE_NAME="${OAD_NODE:-}"
SHARDS="${OAD_SHARDS:-auto}"

# 6. Auto-detect GPU (Apple Silicon Mac or Linux NVIDIA/AMD) and run a GPU MD pass automatically
OS_SYS="$(uname -s)"
ARCH_SYS="$(uname -m)"
if [ "${OAD_NO_GPU:-0}" != "1" ] && [ -f "src/worker_gpu_md.py" ]; then
  GPU_CANDIDATE=0
  if [ "${OS_SYS}_${ARCH_SYS}" = "Darwin_arm64" ]; then
    GPU_CANDIDATE=1
  elif command -v nvidia-smi >/dev/null 2>&1 || [ -e /dev/kfd ]; then
    GPU_CANDIDATE=1
  fi
  if [ "$GPU_CANDIDATE" -eq 1 ]; then
    set +e
    .venv/bin/python -c "import openmm, pdbfixer" >/dev/null 2>&1
    if [ "$?" -ne 0 ]; then
      echo "[GPU] GPU détecté (${OS_SYS}/${ARCH_SYS}) — installation légère OpenMM + PDBFixer..."
      uv pip install --python .venv/bin/python openmm pdbfixer >/dev/null 2>&1
    fi
    .venv/bin/python -c "import openmm; plats=[openmm.Platform.getPlatform(i).getName() for i in range(openmm.Platform.getNumPlatforms())]; assert any(p in ('CUDA','OpenCL') for p in plats)" >/dev/null 2>&1
    if [ "$?" -eq 0 ]; then
      GPU_MAX="${OAD_GPU_MAX:-$DEFAULT_GPU_MAX}"
      GPU_PS="${OAD_GPU_PS:-50.0}"
      GPU_EXPLICIT_EFFECTIVE="${OAD_GPU_EXPLICIT:-$DEFAULT_GPU_EXPLICIT}"
      GPU_ARGS=(-u src/worker_gpu_md.py --max-candidates "$GPU_MAX" --ps "$GPU_PS")
      if [ "${OAD_MODE:-auto}" = "gpu" ]; then
        GPU_ARGS+=(--perpetual --allow-explicit)
      elif [ "$GPU_EXPLICIT_EFFECTIVE" = "1" ]; then
        GPU_ARGS+=(--allow-explicit)
      fi
      if [ -n "$NODE_NAME" ]; then
        GPU_ARGS+=(--node-name "$NODE_NAME")
      fi
      if [ "${OAD_OFFLINE:-0}" = "1" ]; then
        GPU_ARGS+=(--no-desk)
      fi
      echo "[GPU] Validation MD 310 K ($GPU_PS ps, niveau=$LEVEL, max=$GPU_MAX candidats) sur ${NODE_NAME:-auto-anonyme}..."
      if [ "$OS_SYS" = "Darwin" ]; then
        caffeinate -is .venv/bin/python "${GPU_ARGS[@]}" || echo "[GPU] Bascule silencieuse vers CPU..."
      else
        .venv/bin/python "${GPU_ARGS[@]}" || echo "[GPU] Bascule silencieuse vers CPU..."
      fi
    else
      echo "[GPU] Plateforme OpenCL/CUDA indisponible — bascule silencieuse vers CPU."
    fi
    set -e
  fi
  if [ "${OAD_MODE:-auto}" = "gpu" ]; then
    exit 0
  fi
fi

EXTRA_ARGS=()
if [ -n "$NODE_NAME" ]; then
  EXTRA_ARGS+=(--node-name "$NODE_NAME")
fi
if [ -n "${OAD_TARGETS:-}" ]; then
  EXTRA_ARGS+=(--targets "$OAD_TARGETS")
fi
if [ "${OAD_OFFLINE:-0}" = "1" ]; then
  EXTRA_ARGS+=(--no-desk)
fi
if [ "${OAD_GITHUB_SUBMIT:-0}" = "1" ]; then
  EXTRA_ARGS+=(--auto-submit)
fi
if [ "${OAD_AUTO_UPDATE:-0}" = "1" ]; then
  EXTRA_ARGS+=(--auto-update)
fi

echo ""
echo "[4/4] Lancement du worker : node=${NODE_NAME:-auto-anonyme} | niveau=$LEVEL | coeurs=$WORKERS/$NCPU | shards=$SHARDS"
echo "      Mode sûr par défaut : alias anonyme · 0 accès GitHub · 0 auto-update distant (OAD_OFFLINE=1 supporté)."
echo "      Ctrl+C pour arrêter proprement."
echo ""
while true; do
  set +e
  if [ "$(uname -s)" = "Darwin" ]; then
    caffeinate -is .venv/bin/python -u src/worker_dock_24_7.py --workers "$WORKERS" --shards "$SHARDS" "${EXTRA_ARGS[@]}"
  else
    nice -n 10 .venv/bin/python -u src/worker_dock_24_7.py --workers "$WORKERS" --shards "$SHARDS" "${EXTRA_ARGS[@]}"
  fi
  rc=$?
  set -e
  if [ "${OAD_AUTO_UPDATE:-0}" = "1" ] && [ "$rc" -eq 42 ]; then
    echo "[auto-update] Mise à jour détectée sur origin/main, redémarrage automatique..."
    if has_real_git && [ -d ".git" ]; then
      git checkout -- docs/ results/ 2>/dev/null || true
      git pull --ff-only origin main || true
    else
      curl -fsSL "$TARBALL_URL" | tar -xz --strip-components=1
    fi
    sleep 2
    continue
  fi
  exit "$rc"
done
