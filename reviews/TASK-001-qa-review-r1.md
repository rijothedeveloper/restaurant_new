# TASK-001 — QA review, round 1

| | |
|---|---|
| **Task ID** | [TASK-001](../tasks/TASK-001-project-skeleton-and-quality-checks.md) |
| **Review type** | QA |
| **Round** | 1 (full) |
| **Reviewer** | qa-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-001-project-skeleton-and-quality-checks` |
| **Base commit** | `c9f9558c9a195c9284c5f9ac53cc4adcfd7ab8e8` |
| **Reviewed commit** | `bd7cbe426fbfd6166da6a5fb627e9a2afc218678` |
| **Verdict** | Approve with notes |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

The branch tip is `1af0083f0262189b34fe21aaeb801d6088de6b5b`. `git diff --name-only bd7cbe426fbfd6166da6a5fb627e9a2afc218678..1af0083f0262189b34fe21aaeb801d6088de6b5b` lists only `docs/discovery-notes.md`, `reviews/TASK-001-code-review-r2.md` and the task file, so `bd7cbe4…` is the last implementation commit. The branch did not move during the review.

## Summary

Every locally verifiable criterion (AC-1 to AC-10, AC-12, AC-14 to AC-16, AC-18) is met at the reviewed commit, and each has an automated test that I saw fail when I broke the behaviour in a scratch copy. All seven commands pass in a fresh clone. I found no Blocker or Major defect; there are two Minor findings and three Notes.

**The verdict does not make the task ready to merge.** AC-11, AC-13 and AC-17 are not met, because no remote run exists. The task's owner-confirmed "First-run sequence" schedules that evidence after this review, so I record them as not yet met and not as implementation defects (see Spec issues, S-2). Nothing has been observed on a Linux runner; every result below is from macOS arm64.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 2 |
| Note | 3 |

## Reviewed against

- Requirements: no `REQ` (foundations work). NFR-020 as it applies to test data — `docs/requirements.md`, Approved 2026-12-13.
- Specs:
  - `docs/architecture.md` §2, §8.4, §8.5 — Approved 2026-12-14.
  - `docs/security.md` §1, §8, §12 — Approved 2026-12-13.
  - `docs/workflow.md`, "Automated quality checks" and "Production and real-world actions" — Approved.
  - `tasks/PLAN-A0-foundations.md` (decision F-1) — Approved 2026-12-14.
- ADRs: ADR-0002, ADR-0003, ADR-0005, ADR-0006, ADR-0013 — all Accepted.
- Task status: the header says `In Progress`, not `In Review` (see Spec issues, S-1).

## Test results

All checks were run by me in a fresh clone at the reviewed commit, at `/private/tmp/claude-501/s/098181174388/scratchpad/qa-task-001/clone`. Nothing was run in the repository's working directory.

- **Environment:** macOS 27.2 arm64, GNU Make 3.81, Node 26.13.0, npm 11.20.0, Python 3.14.10 (Homebrew).
- **uv:** 0.13.15, installed by the method in `AGENTS.md` into a scratch target, with scratch uv and npm caches.
- **CI:** no GitHub Actions run exists for any commit.

| Check | Command or CI run | Result |
|---|---|---|
| Install | `make install` | Exit 0. `uv sync --locked` installed 32 packages; `npm ci` added 54. `uv sync --locked --check` afterwards: "Would make no changes" |
| Unit tests | `make unit` | Exit 0. pytest 1 passed; Vitest 1 passed |
| Integration tests | `make integration` | Exit 0. 75 passed (8.8 s). Run three times in all: 75 passed each time, nothing flaky |
| Lint | `make lint` | Exit 0. Ruff passed; 12 files already formatted; Import Linter 3 kept, 0 broken; Biome checked 4 files |
| Type check | `make typecheck` | Exit 0. mypy: no issues in 12 source files; `tsc --noEmit`: no diagnostics |
| Build | `make build` | Exit 0. Vite transformed 15 modules; non-empty `dist/index.html` |
| Migration validation | — | n/a — no migrations in this task |
| GitHub Actions | — | **Not run.** Nothing pushed, no authorisation |

- `git status` in the clone was clean after all of the above; the checks rewrite no tracked file.
- No test is skipped, expected to fail, or disabled.
- The Homebrew uv 0.13.9 on this Mac is refused: "Required uv version `==0.13.15` does not match the running version `0.13.9`".

## Requirement coverage

"C" is `tests/integration/test_checks.py`; "W" is `tests/integration/test_workflow.py`. Each "mutation" was made in a scratch copy and the integration suite re-run; none was made in the repository.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | Architecture §8.5; security §1 | Yes | `Makefile:5-8`; C `test_locked_install` (C:166-201), `test_locked_recipes` (C:204-210). Fresh-clone install observed. Probes: an edited direct pin or an added dependency in either manifest fails with "uv.lock disagrees with pyproject.toml" or "frontend/package-lock.json disagrees with package.json"; a transitive version edited in either lock makes `uv sync --locked` or `npm ci` fail. In every case the lock file was left unmodified and no packages were installed | The automated test exercises only the preflight script — QA-2 |
| AC-2 | ADR-0003; ADR-0006; §8.5 | Yes | `.python-version` (3.14.10), `.node-version` (26.13.0), `pyproject.toml:4,22`, `frontend/package.json:5`, `frontend/.npmrc:1`; C `test_versions` (C:41-50). I compared both lock files with §8.5's table: every tool is at the listed version. Probe: `npm ci` refuses a different `engines.node` (EBADENGINE). The table of pins is in the implementation notes | That the notes' compatibility claims are true was not re-checked against the registries |
| AC-3 | Workflow, quality checks | Yes | `AGENTS.md` Commands table; `Makefile`; C `test_empty_input` (8 cases, C:53-74); `tests/unit/test_skeleton.py`; `frontend/src/App.test.tsx`. All five checks exit 0. Probes beyond the tests: each of `engine`, `web`, `tests` emptied fails lint and typecheck; a test file with zero tests fails `make unit` in both languages; no integration test files fails `make integration`; an empty `main.tsx` fails build, lint and typecheck | — |
| AC-4 | Workflow, "a check that can fail" | Yes | C `test_diagnostics` (8 cases, C:77-95); fixtures under `fixtures/`. Mutations each failed exactly the matching test: removed Ruff lint line, removed `ruff format --check`, removed `strict`, removed the Pydantic plug-in, removed the mypy line, removed the front-end lint line, removed `tsc`, either Biome rule set to off, removed `--error-on-warnings`. Control: `mypy --strict` without the plug-in passes `fixtures/model.py`; with the project configuration it reports `[pydantic-field]` | Fixtures are checked through the real `Makefile`, `pyproject.toml` and front-end configuration, not a copy |
| AC-5 | ADR-0002 rules 1–3; ADR-0005 rule 1; §8.5 | Yes | `pyproject.toml:36-62`; C `test_imports` (12 cases, C:129-150) covers (a) to (i), each naming the broken contract; C `test_missing_package_marker` (6 cases). Removing `lint-imports` from the recipe failed the forbidden cases. 16 further import shapes probed, all correct (from-imports, sub-modules, nested packages, imports inside functions, an indirect HTTP import through `tests`) | Limits of the contract — QA-4 |
| AC-6 | ADR-0003; §8.5 | Yes | C `test_template_string` (C:98-107); `fixtures/template.py`. With the target changed to `py313` the test fails, and Ruff reports "Cannot use t-strings on Python 3.13" on the fixture, so the fixture does exercise 3.14 syntax | — |
| AC-7 | §8.5, flag 1 | Yes | Biome 2.6.11 with TypeScript 7.0.2 (option a). C `test_diagnostics` cases `hook.tsx` (useHookAtTopLevel) and `alt.tsx` (useAltText); `frontend/src/App.test.tsx`; `make typecheck`. Choice and evidence recorded in the notes under VO-2 | The notes' statement about typescript-eslint's version range was not re-checked |
| AC-8 | ADR-0013 rule 5; security §12 | Yes | `.gitignore:2-5`; C `test_credentials` (C:153-163). Plain `git check-ignore -v` confirms `.env` and `.env.tools` ignored, both examples not ignored and tracked; each example is one comment line. Mutations: removing `!.env.tools.example` or `.env.*` fails the test | — |
| AC-9 | F-1 runners, no paid usage | Yes | `.github/workflows/ci.yml:16-20`; W `test_workflow`, `test_valid_timeout`, `test_reject_mutation` (runner ×2, timeout ×3, jobs, job-name). File also parsed with a YAML parser: one job `checks`, `ubuntu-24.04`, 15 minutes | Structure only; no run observed |
| AC-10 | F-1 triggers | Yes | `ci.yml:2-7`; W triggers assertion (W:43-48) and five trigger mutations. My probes — extra branch, `types`, `paths-ignore`, flow-style `on` — all rejected | — |
| AC-11 | F-1 no duplicate runs | No — not yet observable | Trigger shape only (AC-10) | Needs the run list of AC-17; both halves outstanding |
| AC-12 | F-1 cancel superseded runs | Yes (by reading) | `ci.yml:12-14`; W:50-59 and four mutations. Group is `ci-pull_request-<number>` for a pull request and unique per run otherwise; cancellation is on only for `pull_request` | The test pins the exact expression text; GitHub's evaluation of it was not observed |
| AC-13 | F-1 caching | No — not yet observable | Cache inputs present: `ci.yml:28-29,35-36`; W:93-104 and two mutations | A cache hit on a second run has not been observed |
| AC-14 | F-1 least privilege | Yes, as written | `ci.yml:9-10,22,25,32`; W:49,63,77-79 and mutations. Probes rejected: `read-all`, an extra scope, a duplicate `permissions` key, a short SHA, a tag reference | I did not verify that each SHA is the commit of the version in its comment — S-3 |
| AC-15 | F-1 consistency; workflow | Yes | `ci.yml:37-53` beside the `AGENTS.md` Commands table, read side by side; W:105-126 compares them automatically. Probes rejected: `make lint \|\| true`, `continue-on-error` on a step or the job, `if: always()`, a removed step | — |
| AC-16 | F-1 databases, credentials, no deploy; NFR-020 | Yes | W `check_workflow` and 29 mutations in `test_reject_mutation` (W:146-195), all passing; 32 further mutations of mine, all rejected. Fixtures and tests read in full: only generic placeholder values, no person or business named | Two named rules are narrower than they read — QA-1 |
| AC-17 | F-1 first functioning workflow | No — not yet observable | None. Nothing pushed | Both halves outstanding; VO-4 also open |
| AC-18 | F-1 manual checks documented | Yes | `AGENTS.md` "Checks not run in CI" with the four columns, no entries; W `test_manual_table` (W:198-206) | — |

Definition-of-done items specific to this task:

- **`AGENTS.md` changed only in its Commands section:** yes — the diff from the base has one hunk, inside that section.
- **Check results recorded twice:** the local record exists and matches what I observed (75 integration tests); the GitHub Actions record does not exist.
- **Every verification obligation has a finding:** VO-1 to VO-3 are recorded; VO-4 is open.

## Findings

### QA-1 — The "secrets" and "credentials" rules are narrower than they read · Minor

- **Location:** `tests/integration/test_workflow.py:32-36`
- **Reference:** AC-16; Specification item 10 ("no `secrets.` reference and no literal value for a password or connection variable appears")
- **What:** The workflow test has two layers: named rules, and an exact allow-list of steps. Two things the named rules are meant to refuse are today refused only by the allow-list.
  - `run: echo ${{ secrets['VALUE'] }}` — GitHub's bracket form of a secret reference — was rejected with the reason `commands`, not `secrets`. The rule looks for the text `secrets.` only.
  - `run: DB=postgres://u:p@h/db make integration` was rejected with the reason `commands`, not `credentials`. The rule matches variable names such as `PASSWORD` or `DATABASE_URL`, not a connection address carrying a password.
- **Why it matters:** The criterion holds today. But TASK-002 must loosen the allow-list to add a database, and the task's specification relies on this test so that "TASK-002 can only add its database with credentials that exist for one run". Once the allow-list is opened, these two rules are the only guard, and both have a gap.
- **Suggested direction:** Make the secrets rule cover any reference to the `secrets` context. Make the credentials rule also refuse an address of the form `scheme://user:password@host`. Add a mutation for each that must fail for its own reason.

### QA-2 — The locked-install test proves the preflight script, not the installers · Minor

- **Location:** `tests/integration/test_checks.py:166-210`; `tests/check_locks.py`
- **Reference:** AC-1; Required tests ("AC-1: the locked-install failure")
- **What:** `test_locked_install` edits a direct pin and asserts the message "… disagrees", which comes from `tests/check_locks.py`. `uv sync --locked` and `npm ci` never run in that test. That they are the installers is asserted only as recipe text by `test_locked_recipes`.
  - A lock edit the preflight does not look at — a transitive package — has no automated test.
  - I checked it by hand in scratch copies: starlette changed to 1.9.0 in `uv.lock` made `uv sync --locked` fail with "Failed to parse `uv.lock`"; scheduler changed in `package-lock.json` made `npm ci` fail. Neither installed any package or rewrote the lock.
- **Why it matters:** The behaviour is correct, and the task allows a recorded manual run for AC-1, so this is not a missing test for the criterion. But most of a lock file is transitive packages, and the proof for that part is a text comparison plus this review's manual run.
- **Suggested direction:** Either add one offline case that edits a transitive entry and expects the installer's own refusal, or state in the implementation notes that the transitive case is covered by a recorded manual run, with the commands.

### QA-3 — The front-end format check has no failing fixture · Note

- **Location:** `frontend/package.json:8`; `tests/integration/test_checks.py:77-89`
- **Reference:** Specification item 4 (lint covers "the front-end lint and format check"); item 6
- **What:** Item 6 does not list a front-end format fixture, so none is missing against the criteria. I probed it: a badly formatted `src/bad.ts` made `make lint` exit non-zero with "Formatter would have printed the following content", and the file was not rewritten; `make format` then rewrote it.
- **Why it matters:** It is the one part of the lint command whose ability to fail is shown only by this review.
- **Suggested direction:** One more fixture case in `test_diagnostics`, when the file is next touched.

### QA-4 — What the import contract cannot see · Note

- **Location:** `pyproject.toml:36-62`; `Makefile:1`
- **Reference:** AC-5; ADR-0002 rules 1–3; architecture §8.5
- **What:** Probes that passed lint, none of them covered by a criterion of this task:
  - A new top-level package (`tools/`) importing `asyncpg` and `engine.transaction`: 3 kept, 0 broken. Such a package is also outside Ruff and mypy, because the package list is fixed in the `Makefile`.
  - `web` importing a module in `tests` that imports `engine.data_access`: passes, because the web contract allows indirect imports.
  - `importlib.import_module("asyncpg")` in the engine: passes; no static tool can see it.
- **Why it matters:** §8.5 says founder commands also "import only the engine's command interface". If a later task puts them in a new top-level package, nothing fails until someone adds that package to the contracts and to the `Makefile` list. Codex's response to CR-7 acknowledges this.
- **Suggested direction:** The task that adds a top-level package extends the three lists and adds fixture cases for it; its acceptance criteria could say so.

### QA-5 — Remote evidence and Linux execution are outstanding · Note

- **Location:** Task file, "First-run sequence"; implementation notes, "Check results"
- **Reference:** AC-11, AC-13, AC-17; VO-4; definition of done ("check results are recorded twice")
- **What:** There is no pull-request run, no manual run, no cache hit, no run count and no displayed status-check name. Every check has run on macOS only. I read the workflow for anything specific to Linux and found nothing that should behave differently — the integration tests need only `make`, `git`, `node`, `npm` and `uv` on the path — but that is a reading, not an observation.
- **Why it matters:** The purpose of this task is that the checks run in GitHub Actions. That has not yet been seen.
- **Suggested direction:** Follow the first-run sequence. Record the three criteria as met only when the run addresses, the commit SHA and the displayed name are in the implementation notes.

## Review level and scope check

Standard is the right level. The diff contains no payment, authentication, migration or customer-facing AI code. It adds no route, table, screen, setting or engine command, and no tool outside §8.5's table. `tests/check_locks.py` is a standard-library script, not a new tool. The notes declare no deviations and I found none undeclared.

## Spec issues

- **S-1 — Status.** The task is `In Progress`, not `In Review`; the workflow has reviews run on `In Review` tasks. The task explains this (owner's request, "Review of an `In Progress` task (S-3)"). Recorded so the status is corrected before `Reviewed`.
- **S-2 — Unmet criteria and the verdict rule.** The workflow makes an unmet acceptance criterion a Blocker. The owner-confirmed first-run sequence places the evidence for AC-11, AC-13 and AC-17 after the reviews, and says a half not observed is "recorded as not yet met, never as met". I followed the sequence: the three are "No" in the coverage table and are not counted as findings against the implementation. If the owner reads the rule the other way, this verdict becomes `Changes Requested` on those three criteria alone.
- **S-3 — Action SHAs against their version tags.** The "Before the push" row requires each action's commit SHA to be compared with its version tag in the publisher's repository. The structure test can check only the format. The implementation notes say the first lookups matched and that there was "No fresh remote lookup this round". I was instructed to perform no remote operation, so I did not verify it. The before-push condition therefore rests on Codex's record alone.
- **S-4 — Who verifies the remote evidence.** The run addresses will arrive in a documentation-only commit, which by the workflow triggers no review. Nothing says who confirms that the recorded runs belong to the reviewed commit and succeeded.
- **S-5 — "Literal value for a password" (item 10).** The current rule refuses any variable whose name contains `password`, whatever its value — including one generated inside the run. TASK-002 will need such a variable for a disposable database, so its specification should say which form is allowed and how the test tells them apart. Related to QA-1.

## Worth learning from

- **Tests that run the real command.** Each fixture is copied into a temporary project that links to the real `Makefile`, `pyproject.toml` and environment, and the test runs `make lint` or `make typecheck` there. That is why each of my sixteen configuration mutations failed a test: nothing in the tests is a second copy of the configuration that could drift from the first.
- **A control for the plug-in.** `[pydantic-field]` is an error only Pydantic's plug-in can produce, so one fixture proves the plug-in is loaded. A plug-in that silently fails to load is otherwise invisible, because mypy still passes.
- **An allow-list beats a block-list.** The workflow test states exactly which steps and keys may exist, so 32 attempts to widen the file were all refused, including ones no rule was written for. The cost is that every legitimate edit must also edit the test — and QA-1 shows where the block-list rules behind it are thinner than the allow-list in front of them.
- **"Nothing to check" is a failure.** Biome and Ruff both exit 0 when given no files. The small `sources` guard in the `Makefile` turns that into an error; when I removed it, two tests caught the removal.

Scratch material from this review, outside the repository: `/private/tmp/claude-501/s/098181174388/scratchpad/qa-task-001/` (the clone, the probe copies `p-*`, and `wf_probe.py`). The repository at `/Users/rijogeorge/logicshades/restaurant-ai` was not modified.
