#!/bin/bash
set -e

TOKEN="${GH_TOKEN}"
REPO_NAME="InGaN"

# Get GitHub username
echo "Fetching GitHub username..."
USERNAME=$(curl -s -H "Authorization: token $TOKEN" https://api.github.com/user | python3 -c "import sys,json; print(json.load(sys.stdin)['login'])")
echo "Logged in as: $USERNAME"

# Create the GitHub repo
echo "Creating GitHub repository '$REPO_NAME'..."
curl -s -X POST \
  -H "Authorization: token $TOKEN" \
  -H "Content-Type: application/json" \
  https://api.github.com/user/repos \
  -d "{\"name\": \"$REPO_NAME\", \"description\": \"InGaN supercell structure preparation using pymatgen\", \"private\": false}" \
  | python3 -c "import sys,json; r=json.load(sys.stdin); print('Repo created:', r.get('html_url', r.get('message','')))"

# Init git and push
cd "$(dirname "$0")"

git init
git config user.name "$USERNAME"
git config user.email "$(curl -s -H "Authorization: token $TOKEN" https://api.github.com/user | python3 -c "import sys,json; u=json.load(sys.stdin); print(u.get('email') or '$USERNAME@users.noreply.github.com')")"

git add README.md GaN_struc.py GaN_2x2x2.vasp
git commit -m "Initial commit: GaN supercell structure and build script"

git branch -M main
git remote add origin "https://$USERNAME:$TOKEN@github.com/$USERNAME/$REPO_NAME.git"
git push -u origin main

echo ""
echo "Done! View at: https://github.com/$USERNAME/$REPO_NAME"

# Clean up token from remote URL
git remote set-url origin "https://github.com/$USERNAME/$REPO_NAME.git"
