---
name: 'set-worktree'
description: 'Set up multiple GitHub repos as git worktrees in a monorepo-style workspace with branches and mapping documentation. Use when the user says "set worktree" or "setup repos" or "init workspace"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/set-worktree/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
