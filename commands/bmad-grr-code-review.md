---
name: 'code-review'
description: 'Checklist-based code review with responsibility-based inspection and optional fix. Pass `auto` to fix every finding and re-review until the checklist comes back clean. Use when the user says "review this code" or "run code review"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/code-review/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

`auto` fixes confirmed findings and re-reviews, at most five rounds. Supply checklist/source/base in arguments; ask only for missing inputs. Other calls are interactive.
