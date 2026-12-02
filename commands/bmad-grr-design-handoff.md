---
name: 'design-handoff'
description: 'PRD → HTML UX/UI draft via Mobbin MCP reference research + Claude Design (claude.ai/design) handoff. Gap-scans the PRD for UX/UI completeness, resolves the target Claude Design project (whose design system that tool reads for itself), optionally fills the gaps a design system leaves tacit with SEED (daangn) norms via the seed-docs MCP, converts brownfield screen captures (mhtml/html), composes one detailed paste-ready prompt, and verifies the returned draft against the PRD via sub-agent dispatch. Also runs PRD-less on an existing screen (improvement-only mode). Use when the user says "design handoff", "PRD를 화면으로", "HTML 시안 만들어줘", "목업 만들어줘", "SEED 규범으로".'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/design-handoff/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
