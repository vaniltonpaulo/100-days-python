#!/usr/bin/env bash
# Stage everything, commit, and push in one step.
#
# Usage:
#   ./save.sh "Fizz Buzz Sum"   # commit with your own message
#   ./save.sh                   # commit message is built from the changed files
set -euo pipefail

cd "$(dirname "$0")"

git add -A

if git diff --cached --quiet; then
  echo "Nothing to commit."
  exit 0
fi

if [ $# -gt 0 ] && [ -n "$*" ]; then
  msg="$*"
else
  # e.g. "update loops/easy/day1.py, strings/easy/day2.py"
  msg="update $(git diff --cached --name-only | paste -sd ',' - | sed 's/,/, /g')"
fi

git commit -m "$msg"
git push
