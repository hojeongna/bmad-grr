---
name: 'loop'
description: 'Drive a project from idea — or any later entry point (has-prd, has-epics-sprint, resume) — through implementation to an optional PR/deploy, orchestrating existing grr and native BMAD workflows (planning, design-handoff, architecture, epics, sprint setup, dev-story/code-review/qa-test retry ladder, pr-create, and land-and-deploy when installed) instead of reimplementing them. Use when the user says "grr loop", "run the full loop", "loop this project", "idea to deploy", "루프 돌려줘", "그르 루프", "아이디어부터 배포까지".'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/loop/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
