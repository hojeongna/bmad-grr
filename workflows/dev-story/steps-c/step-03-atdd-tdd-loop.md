---
name: step-03-atdd-tdd-loop
description: 'For each scenario or AC: write the failing acceptance test, drill down with TDD inner loop, verify it green'
nextStepFile: '~/.claude/workflows/dev-story/steps-c/step-04-validate.md'
tddSkill: '~/.claude/skills/test-driven-development/SKILL.md'
tddAntiPatterns: '~/.claude/skills/test-driven-development/testing-anti-patterns.md'
subagentDrivenDevelopment: '~/.claude/skills/subagent-driven-development/SKILL.md'
verificationBeforeCompletion: '~/.claude/skills/verification-before-completion/SKILL.md'
canonMatch: '~/.claude/skills/test-driven-development/canon-match.md'
---

# Step 3 — ATDD-TDD Loop

## Outcome

Step-02's acceptance checks pass: BDD scenarios or named UI-track tests, with supporting units built through RED-GREEN-REFACTOR. Tasks/Subtasks reflect the implementation.

When writing or changing service/domain functions, read `~/.claude/skills/test-driven-development/code-structure-notes.md` once here.
Before implementation, fill any missing Placement / Policy / Meaning / Canon answers in the story from current code.

## Copy the canon first

Read `{canonMatch}` once. Before any code, settle the canon list as it describes and write it, with where it came from, above the Canon Map in the Dev Agent Record. If the story's Canon answers cite code outside that list, correct them first.

Read the project's review checklist from first line to last, not by keyword search: the path supplied in arguments, else the project's `checklist-*.md`. None found → say so in one line and go on.

Before writing each unit, find the canon code that does the same job and copy its shape — lock order, re-read after lock, layer inputs/outputs, column type and length, method names. Write the code from that shape, not from scratch. Record every unit in the Canon Map in the Dev Agent Record as you go; a deviation without a reason is unfinished work, not a style choice. For data produced by another module, write one test per source shape the producer allows.

## Loop Structure — scenario track

Gherkin drives acceptance; the TDD skill governs each unit. The scenario stays red until the required units exist.

For each scenario (independent groups in parallel, dependent ones sequential):

1. Write or extend the project's `.feature` file(s) with the scenario.
2. Author step definitions sufficient to make the scenario executable. They will fail because the underlying behavior doesn't exist yet.
3. Run the BDD runner. Observe RED — confirm the failure is the expected one (missing behavior, not a typo or wiring error in the test itself).
4. Drill down — for each unit needed to satisfy the scenario, apply the TDD skill's RED-GREEN-REFACTOR cycle exactly. Watch each unit test fail, write minimal code to pass, refactor without adding behavior.
5. Re-run the BDD runner. Observe GREEN. If still red, return to (4) — diagnose what the scenario still needs.
6. Update the story's Tasks/Subtasks to reflect what was actually implemented. Add tasks if reality required them. Update File List as files are touched.

When all scenarios in the group are green, write technical decisions and notable surprises to the Dev Agent Record and move to the next group.

## Loop Structure — UI track

No `.feature` files, no step definitions, no BDD runner. The AC itself is the outer loop, carried by the test step-02 named for it.

For each AC (independent groups in parallel, dependent ones sequential):

1. Write the test step-02 named — component, unit, or integration, in the file step-02 named, using whatever the project already uses.
2. Run it. Observe RED — confirm the failure is the expected one (missing behavior, not a broken render harness or a bad selector).
3. Drill down — same TDD skill, same RED-GREEN-REFACTOR, for each unit the AC needs.
4. Re-run. Observe GREEN. If still red, return to (3) — diagnose what the AC still needs.
5. Update the story's Tasks/Subtasks and File List exactly as on the scenario track.

ACs that step-02 marked for inspection have no test to run here. Leave them for step-04 — do not invent an automated check to make them look covered.

When all ACs in the group are green, write technical decisions and notable surprises to the Dev Agent Record and move to the next group.

## Operational Rules

- **TDD skill governs the inner loop.** If its directives conflict with this file, follow the skill. RED must be observed before production code — non-negotiable.
- **Mocks are a last resort.** Before introducing a mock, read `{tddAntiPatterns}`. Mocking the system under test is forbidden.
- **Stay in scope.** Implement only what the current scenario (or AC) needs. Out-of-scope behavior surfaces as its own scenario or AC in step-02 (loop back if needed), not as a silent extra here.
- **Design drift.** If implementation needs a different number of tables, a changed public contract, or a touchpoint in another layer than the story's Mini Architecture says, stop. Update the story's Mini Architecture and Canon answers first, tell the user in one line, then continue from the new design — do not patch the old one.
- **3 consecutive failures on the same unit** → stop, surface the obstacle to the user, do not thrash.
- **Parallel groups** — when developing independent scenarios (or ACs) via subagents, give each subagent: the scenario text, the `{canonMatch}` path with the canon list and the canon paths for its surface, or the AC plus the test step-02 named for it, the `{project_context}` path, the review checklist path, the TDD skill path with explicit instruction to load and follow it, and a hard scope ("do not modify code outside this one's surface"). Collect results, resolve any file conflicts, then run the full BDD suite — or, on the UI track, the project's own test suite — to verify integration.
- **Optional rigor — context-isolated inner TDD.** For non-trivial implementations where the risk of "gaming the test" is real, load `{subagentDrivenDevelopment}` and follow it: dispatch separate sub-agents for the test-writer phase and the implementer phase, where the implementer never reads the test source code. The coordinator orchestrates, runs commands, and feeds only failure messages (never test source) back to the implementer. This is overkill for tiny tweaks but valuable for complex units where you want structural protection against test-fitting.
- **Verification.** Load `{verificationBeforeCompletion}` once. Cite observed command output for the relevant RED/GREEN/REFACTOR state; its same-session reuse rule governs later checks.

## Dry-run mode — scenario track

Not the same thing as the UI track: dry-run means scenarios exist but cannot be executed, while the UI track means there are no scenarios at all. If step-01 ended in dry-run (no BDD runner available), still author scenarios and step definitions completely. Verify each scenario by reasoning and exhaustive unit-test coverage of its underlying behavior. Document the gap in Dev Notes so step-04 flags it for follow-up.

## Next

When every scenario is green (or fully authored in dry-run), or every named test is green on the UI track, load and follow `{nextStepFile}`.
