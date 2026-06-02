#!/bin/bash
# Daily auto-push: only commits and pushes if there are new/modified files.

TOKEN="${GH_TOKEN}"
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"

cd "$REPO_DIR"

# Init git if not already done
if [ ! -d ".git" ]; then
  echo "Git not initialised — run push_to_github.sh first."
  exit 1
fi

# Stage everything and check if there's anything to commit
git add -A

if git diff --cached --quiet; then
  echo "$(date): No changes — nothing to push."
  exit 0
fi

# Commit and push
DATE=$(date "+%Y-%m-%d")
git commit -m "Auto-push: updates on $DATE"
git push origin main

echo "$(date): Pushed changes to GitHub."
