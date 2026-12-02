#!/bin/bash
# check-update.sh — Compare the installed bmad-grr against origin/main of the
# clone it was installed from. install.sh copies this script to
# ~/.claude/bmad-grr/ and records the clone path and installed commit there.
#
# Usage:
#   bash ~/.claude/bmad-grr/check-update.sh           # print GRR_UPDATE status
#   bash ~/.claude/bmad-grr/check-update.sh --apply   # pull origin/main and re-run install.sh
#
# The first output line is always one of:
#   GRR_UPDATE: up-to-date
#   GRR_UPDATE: available <N> commits    (followed by the commit list)
#   GRR_UPDATE: skipped <reason>
# Never fails the caller — a workflow must run even when the check cannot.

STATE_DIR="$HOME/.claude/bmad-grr"
SRC="$(cat "$STATE_DIR/source" 2>/dev/null)"
INSTALLED="$(cat "$STATE_DIR/installed-commit" 2>/dev/null)"

if [ -z "$SRC" ] || [ ! -d "$SRC/.git" ] || [ -z "$INSTALLED" ]; then
  echo "GRR_UPDATE: skipped (source clone not found — re-run install.sh from a git clone)"
  exit 0
fi

export GIT_TERMINAL_PROMPT=0

if ! git -C "$SRC" fetch -q origin main 2>/dev/null; then
  echo "GRR_UPDATE: skipped (could not reach origin)"
  exit 0
fi

BEHIND="$(git -C "$SRC" rev-list --count "$INSTALLED..origin/main" 2>/dev/null || echo 0)"

if [ "$1" != "--apply" ]; then
  if [ "$BEHIND" = "0" ]; then
    echo "GRR_UPDATE: up-to-date"
  else
    echo "GRR_UPDATE: available $BEHIND commits"
    git -C "$SRC" log --oneline -10 "$INSTALLED..origin/main"
  fi
  exit 0
fi

BRANCH="$(git -C "$SRC" rev-parse --abbrev-ref HEAD)"
if [ "$BRANCH" != "main" ] || [ -n "$(git -C "$SRC" status --porcelain)" ]; then
  echo "GRR_UPDATE: skipped ($SRC is not a clean main checkout — update it by hand, then run install.sh)"
  exit 0
fi

git -C "$SRC" merge -q --ff-only origin/main || {
  echo "GRR_UPDATE: skipped (main has diverged from origin/main — update it by hand)"
  exit 0
}
bash "$SRC/install.sh" </dev/null >/dev/null || {
  echo "GRR_UPDATE: failed (pulled, but install.sh errored — run it by hand: bash $SRC/install.sh)"
  exit 0
}
echo "GRR_UPDATE: updated to $(git -C "$SRC" rev-parse --short HEAD)"
