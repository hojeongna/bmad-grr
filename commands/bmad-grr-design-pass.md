---
name: 'design-pass'
description: 'Mockup-fidelity pass. Renders the HTML draft design-handoff produced, extracts it into a normalized DOM spec (structure / components / computed tokens / verbatim copy / interaction traces / states / responsive), then checks what was actually built against it. Mode P compares the mockup spec to a story document and promotes uncovered elements into AC + Tasks; Mode L extracts the running screen through the same schema and diffs 1:1, fixing token/copy drift on the spot and routing structural gaps to quick-story. Use when the user says "design pass", "디자인 패스", "목업대로 됐는지 확인", "시안 대조", "HTML 목업 검증", "mockup fidelity".'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/design-pass/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
