---
name: 'refine-story'
description: 'Analyze and refine story documents after dev-story execution. Modify existing stories or create new ones based on QA feedback, bug reports, or improvement requests. Use when the user says "refine story" or "fix this story" or "story needs updating"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, run it again with `--apply` without asking, then tell the user in one line its last line and the listed commits. On any other result, continue without comment.

Read `~/.claude/workflows/refine-story/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
