#!/usr/bin/env bash
set -euo pipefail

REPO_NAME="people-first-ai-observatory"
GH_USER="bsdkijc-dev"

git init -b main
git config user.name "Cecep Mustafa"
git config user.email "cecepmustafa97@gmail.com"
git add .
git commit -m "Initial release: People First AI Observatory (2026-2045)"

# Create GitHub repo and push
gh repo create "${GH_USER}/${REPO_NAME}" --public --source=. --remote=origin --push

# Enable GitHub Pages from main branch root
gh api -X POST "repos/${GH_USER}/${REPO_NAME}/pages" \
  -f "source[branch]=main" -f "source[path]=/" || true

echo "GitHub Pages URL: https://${GH_USER}.github.io/${REPO_NAME}/"

# Push Kaggle dataset
kaggle datasets create -p kaggle --dir-mode zip
