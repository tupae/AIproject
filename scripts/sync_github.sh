#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

echo "[1/4] Pulling latest updates from GitHub (metamuse & pickle inbox)..."
git pull --rebase origin main || true

echo "[2/4] Running multi-platform CTR & growth analysis..."
python3 scripts/analyze_metrics.py

echo "[3/4] Staging processed data & reports..."
git add data/processed reports

if git diff --cached --quiet; then
  echo "[4/4] No new changes to commit."
  exit 0
fi

STAMP="$(date '+%Y-%m-%d %H:%M')"
git commit -m "[antigravity] sync & CTR analysis report (${STAMP})"

echo "[4/4] Pushing to GitHub..."
git push origin main
echo "[DONE] Synced with https://github.com/tupae/AIproject.git"
