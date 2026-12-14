# TASK-001 — Code review, round 2

| | |
|---|---|
| **Task ID** | [TASK-001](../tasks/TASK-001-project-skeleton-and-quality-checks.md) |
| **Review type** | Code |
| **Round** | 2 (delta from `87455ff0957ad7a9f8cc19b1292666225f6619c5`) |
| **Reviewer** | code-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-001-project-skeleton-and-quality-checks` |
| **Base commit** | `c9f9558c9a195c9284c5f9ac53cc4adcfd7ab8e8` |
| **Reviewed commit** | `bd7cbe426fbfd6166da6a5fb627e9a2afc218678` |
| **Verdict** | Approve |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

## Summary

I reviewed the diff `87455ff..bd7cbe4` and confirmed by my own mutation probes that both Major findings (CR-1, CR-2) and all three Minor findings (CR-3, CR-4, CR-5) are resolved. All seven recorded commands exit 0 in a fresh clone at the reviewed commit, and I found no regression; the three new findings are Notes.

Four things the owner should know:

- **This verdict does not make the task `Reviewed`.** AC-11, AC-13 and AC-17 still have no remote run, the QA review has not been run, and the first-run sequence in the task file still awaits the owner's confirmation.
- **CR-9 is still unverified.** Nobody has compared the three action SHAs with their version tags this round; the proposed first-run sequence requires that before the push.
- **The task header reads `In Progress`, not `In Review`.** The task file records this as the owner's request (S-3); I reviewed on the brief's instruction.
- **The branch tip is `9ee998d4ac9d298fdca32f394f54f06bec20d6c2`.** The only file changed after the reviewed commit is `tasks/TASK-001-project-skeleton-and-quality-checks.md`, so the verdict covers the tip. The branch did not move during the review, and the repository's working tree was clean before and after.

The changed implementation files are `AGENTS.md` (Commands section only), `Makefile`, `fixtures/namespace/probe.py`, `fixtures/warning.ts`, `tests/check_locks.py`, `tests/integration/test_checks.py` and `tests/integration/test_workflow.py`. Nothing else was touched, so the changes do not materially affect other components and I did not repeat the round-1 review.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 0 |
| Note | 3 |

## Reviewed against

- Requirements: NFR-020 (fictional test data). The task implements no `REQ`.
- Task specification: `tasks/TASK-001-project-skeleton-and-quality-checks.md`, specification half. A "First-run sequence — one-time bootstrap exception" section was added after round 1 (commit `9650d38`); it states that it changes when evidence is gathered, not what any criterion requires, and that the split awaits the owner's confirmation.
- Specs: `docs/architecture.md` §2, §8.4, §8.5; `docs/security.md` §1, §12; `docs/workflow.md` "Automated quality checks" (all Approved).
- ADRs: ADR-0002, ADR-0003, ADR-0005 rule 1, ADR-0006 (all Accepted).
- Round-1 report: `reviews/TASK-001-code-review-r1.md`, and Codex's "Review responses" in the task file.

## Test results

All commands ran in a fresh local clone at `bd7cbe426fbfd6166da6a5fb627e9a2afc218678`, at `/private/tmp/claude-501/s/098181174388/scratchpad/review-task-001-r2/clone`, not in the repository's working directory. Environment: macOS arm64, Node 26.13.0, npm 11.20.0, GNU Make 3.81. The uv on `PATH` is Homebrew 0.13.9, so I obtained uv 0.13.15 by the method now documented in `AGENTS.md:191-199`, with a scratch target directory in place of `$HOME/.local/uv-0.13.15`, and put it first on `PATH`.

| Check | Command or CI run | Result |
|---|---|---|
| Install | `make install` | Exit 0. npm added 54 packages; the `fsevents@2.3.3` install-script warning is unchanged from round 1. |
| Lint | `make lint` | Exit 0. Ruff default rules passed; the new INP001 pass passed; format check passed; Import Linter 3 kept, 0 broken; Biome checked 4 files. |
| Type check | `make typecheck` | Exit 0. mypy: no issues in 12 source files; `tsc --noEmit` silent. |
| Unit tests | `make unit` | Exit 0. pytest 1 passed; Vitest 1 passed. |
| Integration tests | `make integration` | Exit 0. 75 passed in 9.15s (41 in `test_checks.py`, 34 in `test_workflow.py`). |
| Build | `make build` | Exit 0. `dist/index.html` and a 218.94 kB bundle. |
| Format | `make format` | Exit 0. Working tree stayed clean. |
| Migration validation | — | n/a: the diff contains no migrations. |
| GitHub Actions | — | **Not run.** Nothing has been pushed and no remote operation was permitted. Linux behaviour remains unverified. |

Mutation and probe checks I ran myself, in scratch copies only (`.../review-task-001-r2/mut` and `.../p2`), each restored afterwards. "Caught" means `pytest tests/integration` failed.

| Probe | Change | Outcome |
|---|---|---|
| M1 | Delete the `ruff check $(packages)` line from `Makefile` | Caught: `test_diagnostics[lint-unused.py-F401]` (1 failed, 74 passed) |
| M2 | Delete the `ruff format --check` line | Caught: `test_diagnostics[lint-format.py-…]` (1 failed) |
| M3 | Delete the `mypy` line | Caught: both mypy cases (2 failed) |
| M4 | Delete the `npm run lint` line | Caught: `hook.tsx`, `alt.tsx`, `warning.ts` (3 failed) |
| M5 | Delete the `npm run typecheck` line | Caught: `type.ts` TS2322 (1 failed) |
| M6 | Remove `--error-on-warnings` from the Biome script | Caught: `warning.ts` (1 failed) |
| M7 | Delete the INP001 line | Caught: all six `test_missing_package_marker` cases |
| M8 | Remove only `--preview` from the INP001 line | Caught: all six cases |
| M9 | `uv sync --locked` → `uv sync` | Caught: `test_locked_recipes` |
| M10 | `npm ci` → `npm install` | Caught: `test_locked_recipes` |
| M11 | Delete the `lint-imports` line (regression control) | Caught: `test_imports` |
| M12 | Delete the `check_locks.py` preflight line | Caught: both `test_locked_install` cases and `test_locked_recipes` |
| W1–W5 | Delete, one at a time, the assertions for top-level permissions, job-level permissions, `secrets.`, `pull_request_target` and `services:` in `test_workflow.py` | Each caught by exactly the one mutation case named for that rule |
| W6, W7 | In `ci.yml`: `contents: write`; `timeout-minutes: 30` | Caught: `test_workflow` fails with "permissions" and "timeout" respectively |

Other probes:

- **Implicit-namespace probes through `make lint`** (eight cases). The two round-1 scenarios (`engine/orders/probe.py` importing asyncpg and fastapi, and `web/routes/probe.py` importing `engine.data_access`, both without `__init__.py`) now exit 2 with `implicit-namespace-package`. A two-level namespace, a regular package under a missing parent, and a regular package under a missing grandparent are all rejected. A file-level `# ruff: noqa: INP001` is rejected by the first Ruff pass as an unused directive (RUF100). A regular package with a forbidden import still reports "Driver restricted to data access BROKEN"; a clean regular package passes.
- **Twenty of my own workflow mutations** against `check_workflow`. Nineteen were rejected, each for a sensible reason: inline `permissions: write-all`, extra `id-token: write`, list-form `on:`, added `types:`, step and workflow `env:`, `continue-on-error` at step and job level, `|| true`, a second job, a macOS runner, `persist-credentials: true`, a short SHA, a branch ref, a `docker://` step, a dropped step, a duplicate `permissions` key, `PGPASSWORD`, and a different `actions/` action in place of checkout. One was accepted: a different well-formed 40-character SHA (see CR-12).
- **Codex's justification for keeping the lock preflight.** In a scratch directory I changed only the root `react` requirement in `package-lock.json` to 19.3.0; `npm ci --offline` exited 0 and installed. The claim is true. For the equivalent first-occurrence edit of `uv.lock`, `uv sync --locked --offline` exited 2, after creating an empty `.venv`.
- **Tests started from another directory.** `pytest <clone>/tests/integration --rootdir <clone>` run from outside the clone: 75 passed.

## Requirement coverage

Only the rows the delta changes are listed. Every other row stands as recorded in round 1.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | Architecture §8.5; security §1 | Yes | `Makefile:5-8`; `tests/integration/test_checks.py:166-201` and `:204-210`; M9, M10, M12 | The round-1 caveat is closed: dropping `--locked` or `npm ci` now fails a test |
| AC-3 | Workflow, quality checks | Yes | `test_checks.py:53-74` now includes the front-end halves of lint and type check (eight cases) | Those two cases fail at the `sources` guard (`Makefile:17-19`), which is sufficient |
| AC-4 | Workflow, "a check that can fail" | Yes (was Partly) | `test_checks.py:77-95` runs `make lint` or `make typecheck` on each of eight fixtures and requires the file name and diagnostic; M1–M6 | |
| AC-5 | ADR-0002 rules 1–3; ADR-0005 rule 1 | Yes | `Makefile:23-24`; `test_checks.py:110-121` (six cases); my eight probes; M7, M8 | The bypass from round 1 is closed |
| AC-7 | §8.5 flag 1 | Yes | Biome cases now run through `make lint` (`test_checks.py:84-87`), plus a warning-level fixture | |
| AC-9 | F-1 runners, no paid usage | Yes | `test_workflow.py:65-70`; time limits 1, 10 and 15 accepted, 0, 16 and absent rejected | |
| AC-16 | F-1 no database, credentials, deploy; NFR-020 | Yes | `test_workflow.py:30-71`, `:146-195`: 29 mutations, each required to fail for its named rule; W1–W5 | New fixtures hold only `const unused = 1;` and an `asyncpg` import — no data |
| AC-11 | F-1 no duplicate runs | Cannot be verified without a remote run | Unchanged | Not met |
| AC-13 | F-1 caching | Cannot be verified without a remote run | Unchanged | Not met |
| AC-17 | F-1 first functioning run | No | Nothing pushed; no run exists | Not met; see S-1 |

Definition-of-done item "`AGENTS.md` is changed only in its Commands section": confirmed; the single new hunk is at `AGENTS.md:191-199`, under `## Commands` (line 188). The specification half of the task file is not changed by Codex's commits.

## Previous findings

| Finding | Codex's response | Verified? | Evidence |
|---|---|---|---|
| CR-1 (Major) | Fixed | Resolved | `tests/integration/test_checks.py:77-95` copies each fixture into `engine/` or `frontend/src` and runs the recorded Make target. M1–M6: every deletion I made in round 1 now fails a named test. `fixtures/warning.ts` covers `--error-on-warnings`. |
| CR-2 (Major) | Fixed | Resolved | `Makefile:23-24` adds `ruff check --preview --select INP001`. Both round-1 scenarios now fail `make lint`; six further probes behave correctly. `test_checks.py:110-121` covers both shapes in all three packages; M7 and M8 fail all six. |
| CR-3 (Minor) | Kept, with justification and a guard | Resolved (justified) | I reproduced the justification: `npm ci` accepts a stale root requirement that the preflight rejects. `test_checks.py:204-210` fails when `--locked` or `npm ci` is dropped (M9, M10). `tests/check_locks.py:19-23,34` now gives a named mismatch, not a `KeyError`. The script still sits in the `tests` package; see CR-13. |
| CR-4 (Minor) | Fixed | Resolved | `Makefile:1-8` and `test_checks.py:190-197` no longer mention `.cache/bootstrap`. `AGENTS.md:191-199` documents one way to get uv 0.13.15; I used it (with a scratch target) and it produced `uv 0.13.15`. I did not write to `$HOME`. |
| CR-5 (Minor) | Fixed | Resolved | `test_workflow.py:30-71` asserts each policy separately with its own message; `:194` requires each mutation to fail for its named rule. W1–W5 confirm single assertions are individually load-bearing. Both modules anchor paths to the file (`test_checks.py:10`, `test_workflow.py:6`); 75 passed from another directory. |
| CR-6 (Note) | Acknowledged; no change | Unchanged, as intended | `pyproject.toml` is not in the delta. Carried to TASK-002 (S-2). |
| CR-7 (Note) | Acknowledged; no change | Unchanged | The suggested comment beside `root_packages` was not added. No action required in this task. |
| CR-8 (Note) | Acknowledged; no change | Unchanged | The uv pin is now also stated in `AGENTS.md:195-196`. |
| CR-9 (Note) | Says earlier tag lookups matched; no fresh lookup | Unverified | `ci.yml` is unchanged. I was permitted no remote operation, so the SHA-to-tag correspondence and the runner's npm version remain unconfirmed by any reviewer. |
| CR-10 (Note) | Preserved | Confirmed | `uv.lock`, `frontend/package-lock.json`, `ci.yml` and `pyproject.toml` are untouched by the delta. |
| S-1 (spec) | Raised the same question | Open — waiting on the owner | The task file now proposes a first-run sequence; it says the split "awaits the owner's confirmation". |
| S-2 (spec) | Agrees | Open — for TASK-002 | No code bears on it in this task. |
| S-3 (spec) | Status kept `In Progress` | Recorded | The task file's new section records the owner's request. |
| S-4 (spec) | Fixed with CR-5 | Resolved | `test_workflow.py:68-69` accepts 1 to 15; `:134-143` and the three timeout mutations confirm it. |

## Findings

### CR-11 — The namespace check depends on a Ruff preview behaviour · Note

- **Location:** `Makefile:23-24`; `tests/integration/test_checks.py:121`
- **Reference:** CR-2; ADR-0002 rule 3; architecture §8.5
- **What:** Detection of a regular package under a parent with no `__init__.py` exists only in Ruff's preview mode, so the Makefile runs a second pass with `--preview --select INP001`. The test asserts the preview-mode wording `implicit-namespace-package`. The recipe's explanatory comment is tab-indented, so Make prints it on every `make lint`.
- **Why it matters:** Preview behaviour is not covered by Ruff's stability promise and can change in any release. The exact pin (0.17.7) and the six tests mean a change will fail loudly at the next Ruff upgrade, not silently. Scoping preview to this one rule keeps the default rules stable, which is the right trade.
- **Suggested direction:** None required. At the next Ruff upgrade, expect to revisit this line; if the behaviour has become stable, drop `--preview`.

### CR-12 — The workflow test no longer fixes the three action SHAs · Note

- **Location:** `tests/integration/test_workflow.py:77-87`
- **Reference:** AC-14; Specification item 10; CR-9
- **What:** In round 1 the setup steps were compared as literal text, so the exact SHAs were part of the test. Now any 40-character hexadecimal SHA with a `# vX.Y.Z` comment is accepted for the three named actions. My probe replacing the checkout SHA with forty zeros passed `check_workflow`.
- **Why it matters:** This is a consequence of the change CR-5 asked for, not a defect: a test cannot prove that a SHA belongs to the publisher's tag. The protection against a swapped SHA is the diff and the tag comparison in CR-9, which is still outstanding.
- **Suggested direction:** None for the code. Do the CR-9 comparison before the first push, as the proposed first-run sequence already requires.

### CR-13 — The lock preflight still lives in the `tests` package · Note

- **Location:** `tests/check_locks.py`; `Makefile:6`
- **Reference:** CR-3; workflow "Keep it simple"
- **What:** The script is install tooling but sits in `tests/`, and the response to CR-3 does not address that part. The behaviour of the real installers on a disagreeing lock has no behavioural test; `test_locked_recipes` guards the recipe text only.
- **Why it matters:** Low. The recipe guard does fail when the locked forms are dropped (M9, M10), and the script's reason to exist is now verified. A reader may still look for a test in a file that is not one.
- **Suggested direction:** None required. If a tooling directory appears in a later task, move the script there.

## Architecture compliance

The delta adds no dependency, service, configuration file or pattern, and needs no ADR. `pyproject.toml`, both lock files, `.github/workflows/ci.yml` and all engine, web and front-end source are unchanged. The INP001 pass uses Ruff, which §8.5 already names, and strengthens the mechanical enforcement that ADR-0002 rule 3 and ADR-0005 rule 1 require. The CI "Lint" step still runs `make lint`, so the new pass runs in CI without a workflow change.

## Review level and scope check

Standard remains correct. The delta touches no payments, authentication, migration or customer-facing AI code, so no focused review is needed. Every changed implementation file is accounted for by a round-1 finding. I found no undeclared deviation; the notes' counts (75 tests, 29 mutations) match what I observed.

Outside the code: the Standard level also requires a QA review, which has not been run for any commit.

## Spec issues

- **S-1 (carried) — the first-run sequence awaits the owner.** The task file now contains a proposed split of AC-11 and AC-17 into before-merge and after-merge halves, marked as awaiting confirmation. Until the owner confirms it, the task is "waiting on the owner" under the ready-to-merge conditions.
- **S-2 (carried) — asyncpg typing must be decided in TASK-002's specification** before implementation starts.
- **S-3 (carried) — status.** The header reads `In Progress`. The workflow has Codex set `In Review` after responding to findings; the task file records the owner's instruction to do otherwise for this task only.
- **S-5 (new) — AC-1 and the lock preflight.** The preflight rejects a lock whose root metadata is stale even when the resolved tree is correct and `npm ci` would install exactly what the manifest asks for. That is stricter than the installers. If the architect wants AC-1 to mean "the installers refuse" and nothing more, say so; otherwise the current behaviour is a reasonable reading.

## Worth learning from

- **A test of a check must go through the command people actually run.** Round 1's tests proved the tools worked; these prove the one command still calls them. The way to tell the difference is the one used here: delete the line and see whether anything goes red.
- **Name the reason a negative test fails.** `test_reject_mutation` requires each mutation to fail with its own rule's message. Without that, a test that "expects a failure" passes for any failure, including the wrong one.
- **Evaluating a finding instead of applying it.** Codex kept the lock preflight against my suggestion and gave a concrete, reproducible case where `npm ci` accepts what the preflight rejects. I reproduced it. That is how a disputed Minor finding should be answered.
- **Contain an unstable feature.** Running preview mode for one rule in its own pass keeps every other lint result independent of Ruff's experimental behaviour.
