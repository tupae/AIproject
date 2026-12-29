#!/usr/bin/env bash
set -euo pipefail

# Bridge: stages lightweight review bundle from daily-video-posting-v2 -> AIproject/review/blind_test/YYYY-MM-DD/
DATE="${1:-$(date '+%Y-%m-%d')}"
SRC_ROOT="/Users/taeung.pae/Documents/TUpreneur/비주얼바이브코딩/daily-video-posting-v2/runs/${DATE}"
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DST_DIR="${REPO_DIR}/review/blind_test/${DATE}"

if [[ ! -d "$SRC_ROOT" ]]; then
  echo "[ERROR] Run folder not found: $SRC_ROOT"
  exit 1
fi

mkdir -p "$DST_DIR"
[[ -f "${SRC_ROOT}/all_scenes_contact.jpg" ]] && cp "${SRC_ROOT}/all_scenes_contact.jpg" "${DST_DIR}/all_scenes_contact.jpg"
[[ -f "${SRC_ROOT}/narration_script.md" ]] && cp "${SRC_ROOT}/narration_script.md" "${DST_DIR}/narration_script.md"
[[ -f "${SRC_ROOT}/out/caption.txt" ]] && cp "${SRC_ROOT}/out/caption.txt" "${DST_DIR}/caption.txt"
[[ -f "${SRC_ROOT}/out/platform_posts.json" ]] && cp "${SRC_ROOT}/out/platform_posts.json" "${DST_DIR}/platform_posts.json"
[[ -f "${SRC_ROOT}/out/confirm_grid.jpg" ]] && cp "${SRC_ROOT}/out/confirm_grid.jpg" "${DST_DIR}/confirm_grid.jpg"

# Copy thumbnail if present (first jpg/png)
THUMB="$(find "${SRC_ROOT}/thumbnail" -maxdepth 1 -type f \( -name '*.jpg' -o -name '*.png' \) 2>/dev/null | head -n 1 || true)"
if [[ -n "$THUMB" ]]; then
  EXT="${THUMB##*.}"
  cp "$THUMB" "${DST_DIR}/thumbnail.${EXT}"
fi

echo "[OK] Staged blind-test bundle for ${DATE} -> ${DST_DIR}"
ls -lh "$DST_DIR"
