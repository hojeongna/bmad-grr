---
name: step-03-review
description: 'Independent checklist review grouped by responsibility and contract; confirm candidate findings against evidence'
nextStepFile: '~/.claude/workflows/code-review/steps-c/step-04-report.md'
canon_match: '~/.claude/skills/test-driven-development/canon-match.md'
---

# Step 3 — Independent Review

## Outcome

Every changed responsibility is independently reviewed against the full checklist. Confirmed, refuted and uncertain findings are ready for the report. Reviewers do not modify files.

## Approach

### Group the work

Keep a contract's producers/consumers with one reviewer. Small starts with one for the whole diff; full uses at most three per round, sharing groups as needed. Permissions, payments, concurrency, external APIs or comparable risk may justify four or five; otherwise stay within three. File counts only balance load.

Use fresh reviewers who did not implement the change, without the writing conversation. Give each the full checklist, `{canon_match}`, the canon source paths, the story's Canon Map and script output if any, assigned paths/diffs including deletions, and related source. Read callers/consumers together; report only defects introduced by the diff. Return checklist item, location, evidence, impact and fix, or PASS.

### Check the canon choice first

Every path the Canon Map script reports outside the canon sources is a HIGH finding: the code was copied from the wrong place. A canon list in the story that differs from the sources found in step-01 is HIGH too. Reviewers compare those units with the right canon below, so the report says what differs, not only that the path is wrong. A story with no Canon Map gets one MEDIUM finding for that. This check counts as a probe: cite the script line or the two lists.

Each reviewer, for every changed function, repository, entity column and shared file in its group: name the job it does, find the canon code doing the same job inside the canon sources on its own (the Canon Map is a claim — re-search, do not trust it), open both, and compare the shape. A difference with no written reason in the story or PR body is a finding that cites the canon `path:line`. For a `없음` row, search the canon sources again by layer and job; a match found there is a finding. If there is none, give it the probes below with extra care. Return the canon `path:line` compared for each unit, PASS included.

### Probes (run even when the checklist is silent)

- **Concurrency** — every read-then-write, create-if-missing and unique-key insert: what is locked first, and is the re-read after the lock (or after a unique conflict) a locking read? Compare with the canon's lock order.
- **Layer boundaries** — grep each changed layer's imports against what the canon file of the same layer imports.
- **Copied values** — for every column that stores a value taken from another table, compare type and length with the source column and the deploy DDL.
- **Source shapes** — for data produced by another module, list the shapes its producer allows (request schema, validators, legacy converters) and run the changed code on each, or on a real read-only sample. A run that breaks is a reproduction.
- **Open questions** — every new table, shared-file change and canon deviation needs its reason in the story or PR body. Missing reason → LOW finding, so the reason is written before an outside reviewer asks.

### Confirm candidates

Deduplicate `candidate_findings`; confirm by reproduction or static/code check first. Keep confirmed items as `primary_findings`, refuted/uncertain items with reasons and evidence. Do not spawn confirmation agents; assigned reviewers handle independent acceptance below.

Refuting any HIGH candidate requires a new reproduction command/result, static check, or independent confirmation. The original or another independent reviewer must accept the evidence; the fix owner alone cannot dismiss it. Otherwise keep it unresolved.

## Next

Load and follow `{nextStepFile}`.
