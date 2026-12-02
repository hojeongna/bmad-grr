---
name: 'refine-story'
description: 'Analyze and refine story documents after dev-story execution. Modify existing stories or create new ones based on QA feedback, bug reports, or improvement requests. Use when the user says "refine story" or "fix this story" or "story needs updating"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/refine-story/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
