# GRR — Guardrails for Reliable Releases

Workflow collection for BMAD — adds BDD-based ATDD for story implementation, checklist-based code review, systematic debugging, multi-repo monorepo workspaces, PR lifecycle management with re-push, browser-verified QA, and LLM-judgment UI/UX passes.

**v2 highlights**:
- **Outcome-driven**, slim workflow files (Claude Opus 4.7 prompting guidance applied)
- **gstack-free** — no external `gstack/*` skill dependencies
- **11 superpowers skills bundled** (sourced from [obra/superpowers](https://github.com/obra/superpowers) v5.1.0) **+ `grr-spec-validate`** (grr-original spec-quality validator, sub-agent-dispatched)
- **dev-story is ATDD** — Gherkin scenarios drive a TDD inner loop, except on UI stories, which the project's own tests carry instead
- **set-worktree enforces monorepo style** — workspace root never becomes a git repo
- **pr-create has a re-push branch** — post-edit CI test → fix → push to existing PR
- **grr-spec-validate gate for upstream BMAD `create-*`** — optional per-project customizations gate `/bmad-create-prd`, `/bmad-create-architecture`, `/bmad-create-epics-and-stories`, and `/bmad-create-story` via `grr-spec-validate` (sub-agent-dispatched, four-rubric validator). No external plugin required. Apply with `/bmad-grr-customize`.
- **4 optional hooks bundled** — deterministic guardrails for Claude Code: refuse Edit/Write on files ≥ 500 lines, refuse dangerous Bash (`rm -rf`, `sudo`, `chmod 777`, force-push, `curl | sh`), auto-format on Edit/Write (prettier + eslint), refuse Stop while a `.grr/tests-failing` marker exists. Installed but opt-in via paste snippet.
- **Global CLAUDE.md with Karpathy 4 principles** — `~/.claude/CLAUDE.md` carrying universal coding-agent principles (Think Before Coding / Simplicity / Surgical / Goal-Driven), loaded automatically in every session. install.sh prompts Replace / Append / Skip when an existing CLAUDE.md is found.

For PRD / Architecture / Epics / Story creation, use **upstream BMAD** workflows directly (`/bmad-create-prd`, `/bmad-create-architecture`, `/bmad-create-epics-and-stories`, `/bmad-create-story`).

## Included Workflows (11)

### 1. `dev-story` — ATDD + TDD

Story implementation with an **acceptance outer loop** + a **TDD inner loop**.

- **Two acceptance tracks** — step-01 reads `change_type` from the story's frontmatter. Anything but `ui` takes the **scenario track** (Gherkin under a BDD runner). `change_type: ui` takes the **UI track**: no scenarios, no `.feature` files, no runner — each AC names the component / unit / integration test that proves it, or is marked for inspection. The TDD inner loop is identical on both.
- **Universal stack** — on the scenario track, auto-detects the project's BDD runner (`@cucumber/cucumber`, `playwright-bdd`, `pytest-bdd`, `behave`, `cucumber-jvm`, `godog`, `Reqnroll`, `cucumber-rs`); on no-detection, asks once and persists the choice.
- **ATDD outer loop** — on the scenario track, every Acceptance Criterion becomes a Gherkin scenario; the scenario stays red until the implementation makes it green.
- **TDD inner loop** — driven by the bundled `test-driven-development` superpower (RED → GREEN → REFACTOR; Iron Law: no production code without a failing test first).
- **Optional context-isolated TDD** — load `subagent-driven-development` for non-trivial implementations: a test-writer sub-agent writes the tests; an implementer sub-agent writes the production code without ever reading the test source. Prevents test-fitting.
- **Verification gates** — every "tests pass" / "scenario green" claim runs the actual command via `verification-before-completion`.
- **Branch hygiene** — on completion, applies `finishing-a-development-branch` to clean up debug logs, temp files, dead helpers before review.
- **Canon first** — before each unit, finds the project's canon code doing the same job, only inside the canon list (project instructions, then `canon_sources` in config), and copies its shape; every unit lands in a Canon Map with the canon `path:line` or a reason for deviating (`test-driven-development/canon-match.md`). `check-canon-map.py` fails the story when a canon path is outside the list, and the project's review checklist is read in full before coding.
- **Resume in step-01** — in-progress story detection routes back to the right stage automatically.
- **Dry-run fallback** — on the scenario track, if no BDD runner is available, scenarios are still authored; verification falls back to reasoning + unit tests. Distinct from the UI track, where there are no scenarios to author in the first place.

### 2. `code-review` — Checklist and responsibility review

Checklist-based independent review.

- **Checklist supremacy** — must provide a checklist `.md` file; halts otherwise.
- **Canon comparison + probes** — the review first checks that the story's canon was picked from the canon list (outside it → HIGH), then reviewers re-find the canon code for each changed unit and compare shapes, then run concurrency, layer-import, copied-column, source-shape and open-question probes that fire even when the checklist is silent.
- **Contract groups:** small starts at one; full ≤3 per round, 4–5 only for high risk (permissions/payments/concurrency/external APIs). No confirmation agents.
- **3 review sources** — story, git diff, manual file list.
- **Priority × Scope** — every finding gets HIGH/MEDIUM/LOW × SMALL/LARGE.
- **Fix scope choice** — `[F]` Full / `[S]` Small / `[H]` High / `[X]` Skip.
- **Auto mode** — `auto` argument drops the scope menu and loops fix → re-collect → re-review until a review comes back clean; max 5 rounds, stops early on a recurring finding, a technical blocker, or red tests.
- **No-deferral fix policy** — items in selected scope get fixed; "too complex" needs a concrete technical blocker.
- **Auto test detection** — `tsc --noEmit`, build, project test runner; auto-retry up to 3 rounds.
- **Pushback discipline** — `receiving-code-review` is loaded when the user pushes back on findings.
- **Story doc reflection** — code-review changes are written back to the affected story documents.

### 3. `review-checklist` — Generate / validate / edit checklists

Three-mode workflow producing checklists for `code-review`.

- **Combinable modes** — `[A]` project analysis · `[P]` PR review mining · `[I]` interactive Q&A · `[U]` universal best practices · `[S]` security (OWASP/STRIDE inline) · `[R]` structural (SQL safety, race, LLM trust boundary, coupling) · `[Au]` audit (a11y / perf / theming / responsive — WCAG AA refs, Core Web Vitals thresholds, token usage, breakpoints; generated inline).
- **Parallel agents** for automatic modes (one per mode).
- **Direct compatibility** — output is structured for immediate `code-review` use.
- **Three step folders** — `steps-c/` create, `steps-v/` validate, `steps-e/` edit.

### 4. `bug-hunt` — Systematic, escalation-based debugging

For genuinely stuck bugs — when `quick-story → dev-story` isn't enough.

- **Iron Law** — no fix attempts without root cause.
- **Escalation levels** — Level 1 (code analysis) → Level 2 (debug logs + Chrome DevTools MCP) → Level 3 (web search).
- **Architecture review trigger** — 3+ failed hypotheses pivots to architectural pressure-test (step-04b).
- **Debug log lifecycle** — every `[BUG-HUNT]` log is tracked and forcibly removed at wrap-up.
- **Multi-session resume** — state file in `_bmad-output/` enables resume across days.
- **Standalone bug report** — works without a story file; produces a fresh bug report.

### 5. `set-worktree` — Multi-repo monorepo workspace

Set up a monorepo-style workspace with multiple GitHub repos under a single parent folder.

- **Monorepo-only** — workspace root is **never** turned into a git repo. If chosen root already is git, halts and asks for a different folder.
- **Inline safety checks** — clean target folders, no branch collisions, no dirty-tree clobber.
- **Parallel clone** — one sub-agent per repo via `dispatching-parallel-agents`.
- **Branch convention** — `{type}/{YYMMDD}-{description}` (feature / fix / refactor / chore).
- **Mapping document** — `worktree-map.md` for downstream `pr-create`.
- **Sibling skill** — for single-repo branch isolation, use the `using-git-worktrees` skill directly (different shape).

### 6. `pr-create` — PR lifecycle with re-push branch

Manage analyze → split → commit → test → create → track → rebase across multi-repo workspaces.

- **Smart splitting** — large changes (≥1000 lines) split by responsibility, not line count. AI-proposed or manual.
- **Local CI/test before PR** — failures route to `[A]mend` or `[N]ew` commit recovery.
- **Auto/Manual PR creation** — `gh pr create` or copy-paste command.
- **Sequential rebase** — between merged predecessors and queued successors.
- **🆕 Re-push branch (`step-04b-update-pr`)** — when you come back from `refine-story` / `dev-story` with extra edits to an OPEN PR: CI test → fix failures → `[A]mend` or `[N]ew` commit → push to existing branch (no new PR). Two entry points:
  - Auto: detected at step-01 resume when uncommitted/unpushed changes exist on a repo with an OPEN PR.
  - Manual: `[U] Update PR` option in step-05 merge loop.
- **Optional code review request** — after PR creation, `requesting-code-review` is offered for non-trivial PRs.
- **Branch hygiene at completion** — `finishing-a-development-branch` cleans up after merge.
- **Continuable** — state persists across sessions for multi-day merge cycles.

### 7. `refine-story` — Story refinement after dev-story / QA / feedback

Bridge dev-story runs when implementation results differ from expectations.

- **Multi-scope** — single story / multiple stories / entire epic (parallel sub-agent gap analysis for epic mode).
- **Visual verification** (optional) — Chrome DevTools MCP / Playwright MCP browser inspection.
- **Modify vs create** — per-story decision with explicit user checkpoint.
- **Receiving-code-review discipline** — when the situation is QA / reviewer feedback, `receiving-code-review` skill governs handling: verify before agreeing, push back with technical reasoning, no performative agreement.
- **dev-story / design-pass chaining** — `[D]` chain into dev-story, `[U]` design-pass Mode P first when an HTML mockup exists to check the story against, `[S]` end.

### 8. `quick-story` — Lightweight pre-dev story from zero

No upstream PRD / architecture / epics required. For fast solo work on a single change.

- **Existing-story detection** — auto-delegates to `refine-story` if a matching story exists in sprint-status.
- **Mini PRD (4 fields)** — Problem / Users / Success / Out-of-scope, single inline Q&A round.
- **Mini Architecture (5 fields)** — Stack / Touchpoints / Patterns / Constraints / Risks.
- **Inline 4-point Architecture Impact** — Scope Challenge / Failure Scenarios / Cross-Story Impact / Test Coverage Gap (no external skill; pressure-test in-place).
- **Inline lightweight Premise Challenge** — Premise / Existing leverage / 10x check / Hidden scope.
- **Fix-specific deepening** — `change_type == 'fix'` loads `systematic-debugging` (4-phase root-cause framework).
- **TDD-aware testing standards** — `test-driven-development` skill informs the testing section.
- **dev-story-compatible output** — chain `[D]` in the same session.

### 9. `design-pass` — Mockup fidelity verification

Checks whether what got built actually matches the HTML draft `design-handoff` produced. Runs standalone at any point after a handoff.

- **Mockup auto-discovery** — reads `design-handoff`'s own output first (`auto-draft/`, `converted/`, `redesign-spec-*.md`) before asking for paths. No mockup anywhere → offers `design-handoff` rather than falling back to generic design critique.
- **Render, never read** — both sides are extracted from a live browser render. Source-reading is explicitly rejected: computed tokens, cascade resolution, and behavior are exactly what source can't show, and source-only comparison was the failure mode this workflow was rewritten to fix.
- **Deterministic extractor** (`scripts/extract-dom-spec.js`) — one script pasted into both sides via claude-in-chrome `javascript_tool`, so the two specs are produced by identical code instead of two agents' judgment. Emits the 7 axes as JSON with normalization applied at record time (hex colors, integer px, unitless line-height, expanded shorthands), plus a readiness gate (`document.fonts.ready` + MutationObserver quiet + animation settle, never a fixed sleep), a scroll sweep for lazy content, and a fingerprint projection for interaction deltas.
- **Runs on the user's real Chrome** — claude-in-chrome throughout, so an authenticated app is reachable without anyone handling credentials. Per-screen tabs fan out in parallel; the S7 responsive pass is forced sequential because `resize_window` hits the shared window. `loading` / `error` states are reached by patching `fetch`/`XHR` from page context (the app's own branches render — no DOM injection), with the genuinely unreachable cases recorded as `not reached` rather than passed off as checked.
- **7-axis DOM spec** (`dom-spec-schema.md`) — structure tree (with DOM-vs-visual order, row-banded so baseline-aligned inline elements don't false-positive), component inventory by rendered variant, computed tokens plus CSS custom properties at source, verbatim copy, interaction traces, states, responsive at 375/768/1440. Anchors are landmark-scoped accessible names, so they survive a Tailwind→CSS-modules rewrite that would break any selector.
- **Live capture protocol** (`live-capture-protocol.md`) — the rules that make a running app comparable to a static file: ready-gate before extracting (halt on unresolved fonts), sweep for lazy/virtualized content, explicit noise exclusion (framework dev overlays filtered by default, app-specific banners passed in), template-not-instance comparison so 47 real rows vs 3 placeholder rows is never a finding, stated permission level, states reached by driving the app and never by injecting DOM, reload-between-traces resets, and destructive-action skipping with the skipped list reported.
- **Mode P (pre-dev)** — mockup spec vs story document. Walks the *spec* asking "does the story cover this?", never the reverse. Uncovered elements/interactions promote to AC **and** Task (both halves); fixed values go to Dev Notes, not AC.
- **Mode L (post-dev)** — live DOM extracted through the identical schema and diffed 1:1, then every finding adversarially re-verified on the live page by fresh sub-agents (confirmed / refuted / uncertain — refute by default).
- **Same-agent rule** — one screen's mockup spec and its live spec are extracted by the same agent, back to back. Two agents extract at different granularity and the diff becomes noise.
- **Capture parallel, edit sequential** — read-only extraction fans out one agent per screen with its own tab; fix edits run one at a time, since shared token/component files collide.
- **Fidelity rubric** (`fidelity-rubric.md`) — F0 missing capability / F1 structural / F2 token drift / F3 copy / F4 within tolerance, with numeric thresholds (colors exact, font-size ±1px, spacing ±2px-or-±10%). Asymmetric by design: mockup-only findings classify normally, implementation-only findings drop a level and are tagged `[ADDED]`, static-mockup dead buttons are never a finding.
- **Routing** — F2/F3 in ≤2 files → fix now; F0/F1 or 3+ files or new component → `quick-story`; F4 / `[ADDED]` / mockup defects → report only. One batch approval, not per-finding.
- **Re-extraction as regression gate** — after each screen's fixes, that screen is re-extracted and re-diffed. An unconfirmed fix is reported as unconfirmed, not as done.

### 10. `qa-test` — Story/Epic browser QA via Chrome DevTools

Spec-first QA testing in a real browser.

- **Spec-first** — produces a comprehensive QA Test Specification document **before** any browser action.
- **8 test dimensions** — functional / edge cases / error / navigation / regression / accessibility / responsive / UI-visual.
- **Chrome DevTools MCP** — every test case verified in a real browser with screenshot evidence.
- **Fix-as-you-go** — small-scope failures fixed inline + regression-checked; large-scope failures deferred with documented recommendations.
- **Epic mode** — sequentially tests every story, completes each cycle before moving on.
- **Verification gates** — `verification-before-completion` enforces evidence on every claim.
- **Superpowers integration** — `verification-before-completion`, `systematic-debugging`, `dispatching-parallel-agents`.
- **Persistent QA report** — named by story/epic ID for long-term reference.
- **Decision gate** — chain to `refine-story`, `dev-story`, or stop.
- **Deterministic Python scripts** — `qa-state.py` for state, `qa-spec-stats.py` for test counts (LLM context stays lean).

### 11. `design-handoff` — PRD → HTML UX/UI draft via Mobbin + Claude Design

Takes a completed PRD (optionally plus an existing screen) and turns it into a detailed handoff prompt for Claude Design (claude.ai/design), informed by Mobbin MCP reference research.

- **Three entry modes** — Greenfield (PRD only), Brownfield (PRD + existing screen), Improvement-only (existing screen, no PRD). If neither a PRD nor an existing screen is available, delegates to `quick-story` first and continues as Greenfield from its output.
- **Inline PRD UX/UI gap-scan** — screen inventory, IA, per-interaction states, responsive, accessibility, microcopy, design-system anchoring; unresolved gaps tagged `[ASSUMPTION]` (same convention as `bmad-ux`) rather than blocking. **Never edits the PRD** — findings go into a standalone UX/UI Guide document instead.
- **Persisted UX/UI Guide document** (`ux-ui-guide-{date}.md`) — a living doc this workflow builds step by step (product context, screens & flows, gap-scan, design system, Mobbin references, handoff log), the same "living document" treatment `bmad-ux` gives `DESIGN.md`/`EXPERIENCE.md`. The handoff prompt is rendered *from* this doc, not from scratch — it stays useful on its own, editable, and resumable across runs.
- **Brownfield capture handling** — accepts `.mhtml` (browser "Webpage, Single File" save), `.html`, screenshot, or URL. `.mhtml` is converted to a clean, self-contained `.html` via a bundled deterministic script (`mhtml_to_html.py`).
- **Dual design-system check** — asks the user directly whether a local design system exists (no file-hunting through `.impeccable.md`/`DESIGN.md`; falls back to `frontend-design` general guidance only if they say no) **and** checks the target Claude Design project's own design system via the native `DesignSync` tool — recorded into the guide's Design System section.
- **Mobbin MCP research** — curated, user-confirmed reference patterns tied to specific screens/PRD locations, never keyword-matched; halts (doesn't silently skip) if Mobbin MCP isn't connected.
- **One composed handoff prompt** — rendered from the UX/UI Guide (product context, screen-by-screen spec, IA, design tokens, Mobbin call-outs, brownfield base, `[ASSUMPTION]` list), bundled into a single copy-paste block for claude.ai/design.
- **Sub-agent draft verification** — the returned HTML draft is checked against the UX/UI Guide by a fresh Review + Verify sub-agent pipeline (`Workflow` tool), never the same context that wrote the prompt.
- **Closes the loop** — standalone fix-prompts per surviving finding, optional `DesignSync` push of the approved draft into the Claude Design project, both logged into the guide's Handoff Log, then routes to `quick-story` / `dev-story` or stops.

## Included Skills (11 superpowers + 1 grr-original)

**11 superpowers** synced from [obra/superpowers](https://github.com/obra/superpowers) v5.1.0:

| Skill | Description |
|---|---|
| `test-driven-development` | RED-GREEN-REFACTOR + testing anti-patterns guide |
| `systematic-debugging` | 4-phase debugging + root cause tracing + defense-in-depth + condition-based-waiting |
| `dispatching-parallel-agents` | Parallel agent dispatch patterns for independent tasks |
| `verification-before-completion` | Evidence-before-claims gate; run command, read output, then claim |
| `subagent-driven-development` | Context-isolated test-writer ↔ implementer split (with prompt templates) |
| `finishing-a-development-branch` | Branch-finishing discipline: cleanup, options (merge/PR/keep/discard) |
| `using-git-worktrees` | Single-repo branch isolation via `git worktree add` (different shape from multi-repo `set-worktree`) |
| `requesting-code-review` | Dispatch code-reviewer sub-agent with crafted context (with template) |
| `receiving-code-review` | Verify before implementing, push back with reasoning, no performative agreement |
| `writing-plans` | Plan-document drafting with reviewer prompt template |
| `executing-plans` | Plan-document execution discipline (mark progress, defer, verify) |

**1 grr-original skill:**

| Skill | Description |
|---|---|
| `grr-spec-validate` | Sub-agent-dispatched spec/story validator. Five rubrics: ambiguity score (≤ 0.2), AC measurability (Gherkin-convertible), three-stage coherence (concept/structure/detail ≥ 0.7), codebase-convention checklist conformance, and **brownfield grounding** (validator independently reads real source to verify the spec's claims about existing code — catches "spec describes the codebase as imagined, not as it is"). Output is structured JSON (PROCEED / REVISE). Replaces the previous ouroboros plugin dependency. |

## Installation

```bash
git clone https://github.com/hojeongna/bmad-grr.git
cd bmad-grr
bash install.sh                       # global install only
# OR:
bash install.sh /path/to/your/bmad-project   # global + apply customizations to that project
bash install.sh .                            # ... or current dir if it's a BMAD project
bash install.sh --force /path/to/project     # also overwrite existing project customizations
```

`bash install.sh` is **clean reinstall** by design — each grr-managed folder under `~/.claude/` is wiped and re-created from this repo on every run. User's other skills / workflows / commands / hooks are NOT touched.

The script will:
- Clean up any deprecated grr-fork workflows from prior versions.
- Install the 12 skills to `~/.claude/skills/` (11 superpowers + `grr-spec-validate`) — each skill folder wiped first.
- Install the 10 workflows to `~/.claude/workflows/` — each workflow folder wiped first.
- Install the 11 commands to `~/.claude/commands/` (10 grr workflows + `/bmad-grr-customize`).
- Install 4 hook scripts to `~/.claude/hooks/grr/` (opt-in — `~/.claude/settings.json` is NOT auto-modified; install.sh prints a JSON snippet to paste).
- Install **global CLAUDE.md** with Karpathy's 4 principles (Think Before Coding / Simplicity / Surgical / Goal-Driven) to `~/.claude/CLAUDE.md`. If an existing CLAUDE.md is found, install.sh **prompts** to Replace / Append / Skip — never overwrites without consent. Non-interactive shells skip with manual-install instructions.
- (If a project path was given) Apply the four `customizations/*.toml` files to that project's `_bmad/custom/` — existing files preserved unless `--force`.

### Update

```bash
bash install.sh                       # global only
bash install.sh /path/to/project      # global + re-apply customizations to that project
```

Re-running is safe — clean reinstall guarantees the result matches the repo state exactly.

Every `/bmad-grr-*` workflow command checks for updates once per conversation: `~/.claude/bmad-grr/check-update.sh` fetches `origin/main` in the clone you installed from and compares it with the installed commit. If newer commits exist, it updates automatically — fast-forwards `main`, re-runs `install.sh`, and tells you which commits came in — before the workflow starts. A clone on another branch or with uncommitted changes is never touched — you get a message to update it by hand. Offline or non-git installs skip the check silently.

### Uninstall

```bash
bash uninstall.sh
```

Removes everything, including any deprecated leftovers.

## grr-spec-validate Gate (Optional)

grr ships customizations that gate the four upstream BMAD `create-*` workflows with `grr-spec-validate` — a sub-agent-dispatched, five-rubric spec validator. No external plugin or MCP server is required; the validator is dispatched via Claude Code's Task / Agent mechanism against the locally-installed skill.

In **brownfield mode** (extending existing code), each `create-*` workflow asks greenfield-vs-brownfield up front and, when brownfield, the validator additionally runs the **brownfield-grounding** rubric — it reads the real source to confirm every "currently X / no existing Y / file F does Z" claim in the spec is actually true. This is the deterministic backstop against specs written without reading the code.

**What gets gated:**

| Workflow | Pre-flight | Mid-workflow guidance | Post-flight (on_complete) |
| --- | --- | --- | --- |
| `/bmad-create-prd` | skill + checklist | measurable goals/ACs | one validator, all rubrics |
| `/bmad-create-architecture` | skill | numeric NFRs, trade-offs | one validator, AC skipped |
| `/bmad-create-epics-and-stories` | skill | measurable ACs, no overlap | one validator per story |
| `/bmad-create-story` | skill + checklist | measurable ACs, atomic tasks, edge cases | one validator, all rubrics |

Results include every criterion/score/verdict; return missing scores. Add a second validator only for code contradictions, wider scope or higher risk. Revalidate affected/new criteria.

These are **per-project** because BMAD's `resolve_customization.py` only merges from `<project-root>/_bmad/custom/`.

### Setup

Three equivalent ways to apply the gate to a BMAD project:

**1. During global install** (one-shot)

```bash
bash install.sh /path/to/your/bmad-project
# adds --force to overwrite existing tomls
```

**2. After install, from inside Claude Code with the project as cwd**

```
/bmad-grr-customize
```

To target a different project, pass the path: `/bmad-grr-customize /path/to/other-project`. Add `--force` to overwrite.

**3. CI / scripted bulk apply across projects**

```bash
bash install-customizations.sh /path/to/your/bmad-project
```

All three preserve existing `<project>/_bmad/custom/*.toml` files unless `--force` is set. The four toml files install to `<project>/_bmad/custom/` and BMAD's `resolve_customization.py` picks them up automatically on the next workflow run.

After setup, running `/bmad-create-prd` (or any of the other three) inside the project automatically activates the gate. The upstream BMAD workflows are not modified.

### Disabling per workflow

```bash
rm <project>/_bmad/custom/<workflow>.toml
# Restores unmodified upstream behavior for that workflow.
```

### Strength of each hook

| Hook | Strength | Notes |
| --- | --- | --- |
| `activation_steps_prepend` / `activation_steps_append` | **strong** | Deterministic — the workflow runs the step explicitly. |
| `on_complete` | **strong** | Deterministic — runs at the terminal stage. The validator dispatch lives here. |
| `persistent_facts` | **best-effort** | LLM autonomous decision based on workflow-specific trigger rules; more reliable than generic rules but not guaranteed. |

See [`customizations/README.md`](customizations/README.md) for the full hook map, override layering rules, and per-workflow specifics.

## Hooks (Optional)

grr bundles 4 Claude Code hooks as small Python scripts. `install.sh` copies them to `~/.claude/hooks/grr/` but does **not** auto-modify `~/.claude/settings.json` — install printed the integration snippet at the end. Paste it (and merge with any existing `hooks` block) to activate. Each hook also has a per-session env-var override.

| Hook | Event | Behavior |
| --- | --- | --- |
| `pretool-file-size.py` | `PreToolUse(Edit\|Write)` | Refuse edits to files ≥ 500 lines (`GRR_HOOK_MAX_LINES`) |
| `pretool-bash-safety.py` | `PreToolUse(Bash)` | Refuse `rm -rf` / `sudo` / `chmod 777` / `git push --force` / `curl \| sh` / `dd` / fork bomb (`GRR_HOOK_BASH_SAFETY`) |
| `posttool-format.py` | `PostToolUse(Edit\|Write)` | Run `npx prettier --write` + `eslint --fix` if config exists; silent otherwise (`GRR_HOOK_AUTOFORMAT`) |
| `stop-test-gate.py` | `Stop` | Refuse Stop while `.grr/tests-failing` marker exists anywhere from cwd upward (`GRR_HOOK_STOP_GATE`) |

See [`hooks/README.md`](hooks/README.md) for the full snippet, env-var values, and authoring guidance for adding more hooks.

## LSP (Optional, but recommended for typed codebases)

Anthropic's [Claude Code in large codebases](https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start) post notes that LSP integration gives Claude symbol-level navigation (go-to-definition, find-references) instead of grep-style pattern matching. For typed codebases this is a major accuracy win — Claude reads fewer wrong files, types catch errors at edit time, and refactors stay coherent across files.

bmad-grr does not bundle LSP — install it once and it benefits every workflow that touches code.

### TypeScript / React Native (the most common stack here)

Official Anthropic plugin — fastest setup:

```bash
claude plugins marketplace add claude-plugins-official
claude plugins install typescript-lsp@claude-plugins-official
npm install -g typescript typescript-language-server
```

Supports `.ts .tsx .js .jsx .mts .cts .mjs .cjs`. After every edit, the LSP runs diagnostics and reports errors back to Claude automatically.

Requires **Claude Code 2.1.50+**. On Windows, see the [Kavoir setup guide](https://www.kavoir.com/2026/02/install-typescript-lsp-for-claude-code-on-windows.html) for path/quoting specifics.

### Other languages

For Rust / Python / Go / Java / etc., the community marketplace covers 30+ languages:

```bash
claude plugins marketplace add Piebald-AI/claude-code-lsps
claude plugins        # enable per-language
```

### Known issues

If you see *"No LSP server available"* after install: [issue #14803](https://github.com/anthropics/claude-code/issues/14803). The current workaround is restarting the session; the underlying recognition bug is being tracked.

## Installed File Structure

```
~/.claude/
├── commands/                              # 12 grr commands
│   ├── bmad-grr-dev-story.md
│   ├── bmad-grr-code-review.md
│   ├── bmad-grr-review-checklist.md
│   ├── bmad-grr-bug-hunt.md
│   ├── bmad-grr-set-worktree.md
│   ├── bmad-grr-pr-create.md
│   ├── bmad-grr-refine-story.md
│   ├── bmad-grr-quick-story.md
│   ├── bmad-grr-design-pass.md
│   ├── bmad-grr-qa-test.md
│   ├── bmad-grr-design-handoff.md
│   └── bmad-grr-customize.md              # applies grr-spec-validate gate to a BMAD project
├── workflows/                             # 11 workflows
│   ├── dev-story/        (5 step files + checklist)
│   ├── code-review/      (7 step files including step-04a-auto-loop)
│   ├── review-checklist/ (5 + 3 + 2 step files across modes)
│   ├── bug-hunt/         (7 step files + bug-report template)
│   ├── set-worktree/     (3 step files)
│   ├── pr-create/        (7 step files including step-04b-update-pr)
│   ├── refine-story/     (5 step files)
│   ├── quick-story/      (5 step files + story template)
│   ├── design-pass/      (5 step files + 4 data files + DOM extractor script)
│   ├── qa-test/          (5 step files + 2 templates + 2 scripts + tests)
│   └── design-handoff/   (8 step files + 3 data files + mhtml converter script + test)
└── skills/                                # 12 skills (11 superpowers + 1 grr-original)
    ├── test-driven-development/
    ├── systematic-debugging/
    ├── dispatching-parallel-agents/
    ├── verification-before-completion/
    ├── subagent-driven-development/
    ├── finishing-a-development-branch/
    ├── using-git-worktrees/
    ├── requesting-code-review/
    ├── receiving-code-review/
    ├── writing-plans/
    ├── executing-plans/
    └── grr-spec-validate/                  # grr-original, sub-agent-dispatched

~/.claude/hooks/grr/                        # 4 hook scripts (opt-in — see hooks/README.md)
├── pretool-file-size.py
├── pretool-bash-safety.py
├── posttool-format.py
└── stop-test-gate.py
```

## Usage

In any project with BMAD installed:

```
# Story creation (lightweight, from zero)
/bmad-grr-quick-story

# Story implementation (BDD-ATDD + TDD)
/bmad-grr-dev-story

# Story refinement after dev-story / QA / feedback
/bmad-grr-refine-story

# Browser-verified QA testing
/bmad-grr-qa-test

# Mockup fidelity check (story doc or live screen vs the HTML draft)
/bmad-grr-design-pass

# PRD -> HTML UX/UI draft via Mobbin MCP + Claude Design handoff
/bmad-grr-design-handoff

# Stuck bug — systematic escalation-based debugging
/bmad-grr-bug-hunt

# Code review (checklist-based)
/bmad-grr-code-review

# Generate / validate / edit code review checklists
/bmad-grr-review-checklist

# Multi-repo monorepo workspace setup
/bmad-grr-set-worktree

# PR lifecycle (with re-push for post-edit updates)
/bmad-grr-pr-create

# Apply grr-spec-validate gate to upstream BMAD create-* workflows (per-project, one-time)
/bmad-grr-customize
```

For PRD / Architecture / Epics / Story creation use upstream BMAD:

```
/bmad-create-prd
/bmad-create-architecture
/bmad-create-epics-and-stories
/bmad-create-story
```

## Requirements

- [Claude Code](https://claude.com/claude-code) CLI
- [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) installed in your project (`config.yaml` required)

## Workflow Flows

### dev-story

```
step-01-init (also handles resume)
    │ Find/resume story · Settle track from change_type · Detect BDD runner
    │ (scenario track only) · Load TDD skill · Mark in-progress
    ↓
step-02-analyze
    │ Scenario track: convert ACs → Gherkin scenarios
    │ UI track:       map each AC → named test (or inspection)
    │ Group by independence
    ↓
step-03-atdd-tdd-loop ← ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐
    │ For each scenario (or AC on UI track):   │
    │   • Scenario track: .feature + step defs │
    │     UI track:       test named in step-02│
    │   • RED (runner fails)                   │
    │   • Drill down: TDD inner loop           │
    │     (optional: subagent-driven-          │
    │      development for context isolation)  │
    │   • GREEN (runner passes)                │
    │ Verification-before-completion enforced  │
    ↓                                          │ (loop until all green)
step-04-validate
    │ Acceptance green (scenarios, or named tests on the UI track)
    │ Full regression · Inline health check (types/lint)
    ↓
step-05-complete (END)
    │ Verification-before-completion on every DoD item
    │ finishing-a-development-branch cleanup
    │ Status → review · Sprint-status updated · Summary
```

### code-review

```
step-01-init                  Load checklist (HALT if none) · Pick source [S/D/M]
   ↓
step-02-collect               Collect files + per-file diffs
   ↓
step-03-review                Independent contract groups vs full checklist
   │ small: 1 reviewer; concurrent maximum: 5
   ↓
step-04-report                Priority × Scope · Receiving-code-review on pushback
   │ [F]ull / [S]mall / [H]igh / [X]Skip     (interactive)
   │ auto mode → step-04a
   ↓
step-04a-auto-loop            Round gate: budget 5 · recurrence / blocker / red tests → stop
   │ otherwise fixScope = ALL
   ↓
step-05-fix                   Developer / independent groups · Checks + retry
   │ auto mode → back to step-02 (git diff {base_sha}, working tree included)
   ↓
step-06-complete (END)        Story-status update · Reflect changes back to story doc
```

### review-checklist

```
Create:    step-01-init → step-02-execute (parallel agents) → step-03-interactive → step-04-integrate → step-05-finalize
Validate:  step-01-validate → step-02-report
Edit:      step-01-assess → step-02-edit → step-03-complete
```

### bug-hunt

```
step-01-init (also handles resume)
   ↓
step-02-code-analysis (Level 1)        Found? → step-05-fix · else escalate
   ↓
step-03-debug-logs (Level 2)           DevTools evidence · Found? → step-05-fix · else escalate
   ↓
step-04-web-search (Level 3)           Found? → step-05-fix · 3+ failures? → step-04b-architecture
   ↓
step-04b-architecture                  Architecture review · Restart from Level 1 with new direction
   ↓
step-05-fix                            Implement + verify in real environment
   ↓
step-06-wrapup (END)                   Remove every tracked debug log · Document in story or bug report
```

### set-worktree

```
step-01-init                 Confirm root (NOT git) · Gather repos / branches
   ↓
step-02-execute              Inline safety checks · Parallel clone (1 sub-agent / repo)
   ↓
step-03-document-complete    Generate worktree-map.md (END)
```

### pr-create

```
step-01-init (also handles resume)
   │ Auto-routes:
   │   • OPEN PR + uncommitted/unpushed → step-04b-update-pr
   │   • PLANNED → step-02-plan
   │   • PUSHED → step-04-test-create
   │   • OPEN clean → step-05-merge-loop
   │   • All MERGED → step-06-complete
   ↓
step-02-plan                  Per-repo single PR or split by responsibility
   ↓
step-03-commit-push           Stage by PR plan · Commit · Push
   ↓
step-04-test-create           Test → fix-loop → PR (auto/manual) · Optional: requesting-code-review
   ↓
step-05-merge-loop ← ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐
   │ Poll status · On merge of predecessor:    │
   │   rebase next PR → route to step-04        │ (loop)
   │ [U] Update an OPEN PR → step-04b           │
   │ All merged → step-06                       │
   ↓                                            │
step-04b-update-pr ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘ (returns to step-05)
   │ For OPEN PR with extra edits: CI test → fix → amend/new → push (no new PR)
   ↓
step-06-complete (END)        Verify all merged · finishing-a-development-branch cleanup
```

### refine-story

```
step-01-init                  Collect situation · Discover stories · Receiving-code-review on QA/review feedback
   ↓
step-02-verify (optional)     Server check · Chrome DevTools / Playwright visual inspection
   ↓
step-03-analyze               Gap analysis (parallel for epic) · Modify vs create · CHECKPOINT
   ↓
step-04-execute               Update AC / Tasks (reset [ ]) / Dev Notes · Sprint-status
   ↓
step-05-complete (END)        [D] dev-story / [U] design-pass Mode P (if mockup exists) / [S] save
```

### quick-story

```
step-01-init                  Capture intent · Detect existing → delegate to refine-story
   ↓
step-02-analyze               project-context · Touchpoint discovery · Observed patterns
   ↓
step-03-architect             5-field Mini Architecture · Inline 4-point Impact · Fix-deep dive (if change_type='fix')
   ↓
step-04-compose               Inline 4-Q Mini PRD · Inline Premise Challenge · Render template · Write file · Sprint-status
   ↓
step-05-route (END)           [D] dev-story / [U] design-pass Mode P (if mockup exists) / [S] save
```

### design-pass

```
step-01-init                  Find mockup (design-handoff output first) · Mode [P] doc / [L] live · Screen map · Browser MCP
   ↓
step-02-mockup-spec           Serve mockups · 1 agent per screen (parallel, own tab) · inject extractor → ready → sweep → extract
   ↓
[P] step-03p-doc-diff         Walk spec vs story AC/Tasks/Dev Notes · Promote uncovered → AC + Task · Approve · Edit-insert
[L] step-03l-live-diff        Fix capture conditions (env/role/noise/data) · same agent extracts live side · 1:1 diff · Adversarial re-verify · Classify + map to source
   ↓
step-04-route (END)           One batch approval · Fix sequentially · Re-extract as regression gate · quick-story handoff · Report
```

### qa-test

```
step-01-init (also handles resume)         Scope [S/E] · App URL · Detect BDD-runner-equivalent
   ↓
step-02-test-plan ← ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐
   │ Generate QA Test Spec (8 dimensions)   │ (epic loop:
   │ User reviews + approves                │  next story)
   ↓                                        │
step-03-execute-and-fix                     │
   │ Chrome DevTools MCP per case           │
   │ PASS → screenshot · Continue           │
   │ FAIL (small) → fix → re-test → regress │
   │ FAIL (large) → defer + document        │
   ↓                                        │
step-04-story-wrapup ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘
   │ Write deferred to story · More stories? → loop
   ↓ (all done)
step-05-final-report (END)
   │ [R] refine-story / [D] dev-story / [S] stop
```

### design-handoff

```
step-01-init                   [A] greenfield / [B] brownfield / [C] improvement-only → resolve has_prd/has_existing_screen
   │                                  (neither PRD nor screen → delegate to quick-story, resume as [A] with its output)
   ↓
step-02-gap-scan (skip if !has_prd)   Read full PRD · Inline UX/UI gap-scan · [ASSUMPTION] tags · user confirms/corrects
   │                                  → seeds ux-ui-guide-{date}.md (sections 1–3)
   ↓
step-03-design-systems          Ask user directly re: local design system (no file-hunting) · Claude Design project via DesignSync
   │                                  → creates guide doc if Branch C (no step-02) · writes section 4
   ↓
step-04-brownfield-prep (skip if !has_existing_screen)   mhtml → html (bundled script) / html passthrough / image or url fallback
   ↓
step-05-mobbin-research         Mobbin MCP search per screen/flow · curated + user-confirmed references
   │                                  → writes section 5
   ↓
step-06-compose-prompt          Read the guide doc · fill handoff-prompt-template FROM it · present as copy-paste block · save to disk
   ↓
   (user pastes prompt into claude.ai/design, pastes HTML draft back)
   ↓
step-07-receive-and-verify      Fresh sub-agent Review + Verify (Workflow tool) vs the guide doc (screens/design-system/assumptions)
   ↓
step-08-route (END)             Fix-prompts per finding · optional DesignSync push · logs Handoff Log (section 6) · status: draft/final · [Q] quick-story / [D] dev-story / [S] stop
```

## License

MIT — see install.sh / uninstall.sh for the actual file inventory the scripts manage.
