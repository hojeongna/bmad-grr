---
name: 'quick-story'
description: 'Quickly draft a lightweight unified story doc (mini PRD + mini architecture + story + tasks) before dev-story execution. Use when the user says "quick story", "빠른 스토리 만들어줘", "간단하게 스토리 짜자", or wants a lightweight pre-dev plan without a full PRD/architecture pipeline.'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, run it again with `--apply` without asking, then tell the user in one line its last line and the listed commits. On any other result, continue without comment.

Read `~/.claude/workflows/quick-story/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
