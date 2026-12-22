---
name: step-04-validate
description: 'Verify acceptance green, run regression, inline health check, confirm AC satisfaction'
nextStepFile: '~/.claude/workflows/dev-story/steps-c/step-05-complete.md'
---

# Step 4 — Validate

## Outcome

Confirm acceptance, regression, code health and inspection ACs. Use valid same-session results under the loaded verification skill; run missing or invalidated checks below. Reconcile tasks with the implementation.

## Approach

### Acceptance verification

**Scenario track** — Run the full BDD suite for this story (or all scenarios if scoping by tag/path is awkward). Every scenario authored in step-02 must be green.

**UI track** — Run every test step-02 named for an AC. All must be green. There is no BDD suite to run; do not go looking for one.

Either way, anything still red is a step-03 escape — return to step-03 and finish it.

### Regression

Run the project's complete test suite (unit + integration, plus BDD where the project has it). All previously-passing tests must still pass. Regressions are blockers — fix before continuing, do not mark the story for review with regressions outstanding.

### Inline health check

Verify the project's configured type/lint/dead-code checks, citing commands and results. Skip unconfigured tools; do not invent commands.

### Inspection-only AC verification

Some ACs have no test by design — non-executable ACs on the scenario track, and ACs step-02 marked for inspection on the UI track. Verify each by inspection now: read the relevant code, docs, or rendered screen, confirm the AC is met, and write a one-line note in the Dev Agent Record explaining how it was verified.

An AC that step-02 left with neither a test nor an inspection note is a step-02 escape, not something to wave through here.

### Canon Map check

Run the Canon Map script from `~/.claude/skills/test-driven-development/canon-match.md` with the canon list as sources and cite its output. `failed` is a step-03 escape: pick the canon again and rework the code, not just the path.

Every new or changed function, repository, entity column and shared file has a Canon Map row with a canon `path:line` or `없음`, and every deviation has a reason. Re-open the canon file for each row and confirm the copied shape really matches — lock order, re-read, imports, column length. A row that does not match is a step-03 escape.

### Task ledger reconciliation

Re-read the story's Tasks/Subtasks. Every checked item must correspond to working code. Every unchecked item must be either irrelevant (and explicitly noted as such) or done. The File List must reflect every file touched.

## On failure

If any of the above gates fail, document the specific failure in the Dev Agent Record and HALT — do not proceed to step-05 with a half-done story.

## Next

Load and follow `{nextStepFile}`.
