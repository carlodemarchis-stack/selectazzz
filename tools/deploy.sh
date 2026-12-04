#!/bin/sh
# Rebuild docs/ and publish it to Cloudflare Pages (project "selectazzz"), which serves
# https://selectazzz.carlodemarchis.it since 2026-12-04 (GoDaddy CNAME -> selectazzz.pages.dev).
# A git push alone does NOT update the live site. Commit and push first, then run this.
# --force is required: without it wrangler scaffolds a Workers project (wrangler.jsonc, .gitignore
# edits), and Workers custom domains don't work while DNS stays at GoDaddy.
set -e
cd "$(dirname "$0")/.."
python3 build.py
npx -y wrangler@latest pages deploy docs --project-name selectazzz --branch main --commit-dirty=true --force
rm -rf .wrangler
if git status --short | grep -E 'wrangler|\.gitignore'; then
  echo "warning: wrangler left the files above; remove or revert them"
fi
