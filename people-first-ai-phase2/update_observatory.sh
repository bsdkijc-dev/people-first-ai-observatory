#!/usr/bin/env bash
set -euo pipefail

TARGET_REPO="${HOME}/people-first-ai-observatory"
cp -f index.html "${TARGET_REPO}/index.html"
cp -f data/*.csv "${TARGET_REPO}/data/"
cp -f docs/*.md "${TARGET_REPO}/docs/"
cp -f kaggle/* "${TARGET_REPO}/kaggle/"

cd "${TARGET_REPO}"
git add .
git commit -m "Phase 2: All 38 provinces coverage & 2027 fiscal impact simulator"
git push origin main

source "${HOME}/JPAIS/venv/bin/activate"
kaggle datasets version -p kaggle -m "Phase 2: All 38 provinces + 2027 fiscal costing" --dir-mode zip
echo "Phase 2 deployed to GitHub, GitHub Pages, and Kaggle!"
