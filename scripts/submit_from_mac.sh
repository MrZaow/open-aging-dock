#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [ -z "$(git status --porcelain submissions/)" ]; then
  echo "Aucun nouveau fichier dans submissions/ à soumettre."
  exit 0
fi

BRANCH="node/macbook-m1-$(date -u +%Y%m%d-%H%M%S)"
git checkout -B "$BRANCH"
git add submissions/*.json
git commit -m "Add 3D verified candidates from macbook-m1"
git push -u origin "$BRANCH"

if command -v gh >/dev/null 2>&1; then
  gh pr create --fill
else
  echo ""
  echo "Branche poussée ! Ouvre ta Pull Request pour lancer la vérif GitHub Actions CI :"
  echo "  https://github.com/MrZaow/open-aging-dock/compare/main...${BRANCH}?expand=1"
fi
