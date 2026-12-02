---
name: 'pr-create'
description: 'Manage PR lifecycle: analyze changes, split large PRs by responsibility, commit/push/test, create PRs, track merges and rebase. Pass `auto` to run unattended through review rounds to merge. Use when the user says "pr create" or "create pr" or "submit prs"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, run it again with `--apply` without asking, then tell the user in one line its last line and the listed commits. On any other result, continue without comment.

Read `~/.claude/workflows/pr-create/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

`auto` runs the workflow unattended: no confirmation stops, and after each PR opens it waits for the reviews to land, acts on what they flag, pushes, waits again, and merges once CI is green with nothing unresolved. Anything else runs interactively.
