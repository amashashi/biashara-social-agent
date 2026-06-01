#!/usr/bin/env bash
# One-shot deploy helper for the BiasharaPOS weekly agent.
# Run this from inside the unzipped biashara-agent folder, on your computer.
#
# Prereqs: git installed, and a GitHub repo already created (empty).
# Usage:   bash deploy.sh https://github.com/<you>/<repo>.git

set -e
REPO_URL="$1"
if [ -z "$REPO_URL" ]; then
  echo "Usage: bash deploy.sh https://github.com/<you>/<repo>.git"
  exit 1
fi

git init
git add .
git commit -m "Initial commit: BiasharaPOS weekly social agent"
git branch -M main
git remote add origin "$REPO_URL"
git push -u origin main

echo ""
echo "✅ Pushed to $REPO_URL"
echo "Next: add your GitHub Secrets (see README) and run the workflow from the Actions tab."
