# TASK-001 — Code review, round 1

| | |
|---|---|
| **Task ID** | [TASK-001](../tasks/TASK-001-project-skeleton-and-quality-checks.md) |
| **Review type** | Code |
| **Round** | 1 (full) |
| **Reviewer** | code-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-001-project-skeleton-and-quality-checks` |
| **Base commit** | `c9f9558c9a195c9284c5f9ac53cc4adcfd7ab8e8` |
| **Reviewed commit** | `87455ff0957ad7a9f8cc19b1292666225f6619c5` |
| **Verdict** | Changes Requested |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

## Summary

I reviewed the complete diff `c9f9558..87455ff` (50 files) and ran all seven recorded commands in a fresh clone at the reviewed commit; every one exited 0. The skeleton is small and well pinned, and the workflow is least-privilege, but two Major findings mean the checks do not yet "visibly fail when they should". The import contract is silently bypassed by any directory without an `__init__.py` (CR-2). The proof-of-failure tests for Ruff, mypy, Biome and the TypeScript compiler call the tools directly, so those lines can be deleted from the `Makefile` with all 61 tests still passing (CR-1).

Three things the owner should know apart from the findings:

- **AC-11, AC-13 and AC-17 are not met**, because no remote run exists. The task cannot become `Reviewed` on local evidence alone.
- **The task header says `In Progress`, not `In Review`.** The implementation notes say this was the owner's request; I reviewed on the brief's instruction.
- **The branch tip has moved** to `c88af3c511cd809a83ffa5093069a780cb8952cc`. The only change after the reviewed commit is `docs/discovery-notes.md`, so it is documentation-only. During the review the repository's working tree also gained an uncommitted change to that same file, which I did not make.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 2 |
| Minor | 3 |
| Note | 5 |

## Reviewed against

- Requirements: NFR-020 (fictional test data). The task implements no `REQ`.
- Task specification: `tasks/TASK-001-project-skeleton-and-quality-checks.md`, specification half (slice plan `tasks/PLAN-A0-foundations.md`: Approved 2026-12-14, with F-1).
- Specs: `docs/architecture.md` §2, §8.4, §8.5 (Approved 2026-12-14); `docs/security.md` §1, §8, §12, §18 ST-15 (Approved 2026-12-13); `docs/workflow.md` "Automated quality checks", "Production and real-world actions" (Approved).
- ADRs: ADR-0002, ADR-0003, ADR-0005 rule 1, ADR-0006 (all Accepted).

## Test results

All commands were run in a fresh clone at `87455ff0957ad7a9f8cc19b1292666225f6619c5`, at `/private/tmp/claude-501/s/098181174388/scratchpad/review-task-001/clone`, not in the repository's working directory. Environment: macOS arm64, Node 26.13.0, npm 11.20.0. The uv on `PATH` is Homebrew 0.13.9, which the project rejects, so I put the repository's untracked `.cache/bootstrap/bin/uv` (0.13.15) first on `PATH` (see CR-4).

| Check | Command or CI run | Result |
|---|---|---|
| Install | `make install` | Exit 0. uv installed 32 packages, `npm ci` added 54. npm warned that `fsevents@2.3.3` has an install script not covered by `allowScripts`. |
| Unit tests | `make unit` | Exit 0. pytest 1 passed; Vitest 1 passed. |
| Integration tests | `make integration` | Exit 0. 61 passed in 6.06s. |
| Lint | `make lint` | Exit 0. Ruff check and format check passed; Import Linter 3 kept, 0 broken; Biome checked 4 files. |
| Format | `make format` | Exit 0. Working tree stayed clean. |
| Type check | `make typecheck` | Exit 0. mypy: no issues in 12 source files; `tsc --noEmit` silent. |
| Build | `make build` | Exit 0. Vite built `dist/index.html` and a 218.94 kB bundle. |
| Migration validation | — | n/a: the diff contains no migrations. |
| GitHub Actions | — | **Not run.** Nothing has been pushed and no remote operation was permitted. Linux behaviour is unverified. |

Not verified, because no remote operation was permitted:

- That the three action commit SHAs in `.github/workflows/ci.yml:22,25,32` are the commits of the version tags in their comments.
- That uv 0.13.15 can download Python 3.14.10 on the runner.
- That the Node 26.13.0 distribution on the runner ships npm 11.20.0, which `engine-strict` and `test_versions` both require.

Additional verification I ran myself, in scratch copies only:

- **Real installers reject disagreement.** With `pydantic` re-pinned in `pyproject.toml`, `uv sync --locked` exited 1 with "The lockfile at `uv.lock` needs to be updated, but `--locked` was provided"; `uv.lock` was unchanged. With `react` re-pinned in `package.json`, `npm ci` exited 1 with the "in sync" error; the lock was unchanged and nothing was installed.
- **Pydantic plug-in control.** Strict mypy without the plug-in passes `fixtures/model.py`; with the project configuration it reports `[pydantic-field]`.
- **Python 3.14 syntax.** `ruff check --target-version py313 fixtures/template.py` reports "Cannot use t-strings on Python 3.13", so the AC-6 fixture does depend on the 3.14 target.
- **Mutations the suite catches.** Removing `plugins`, removing `strict`, and removing the `lint-imports` line each fail tests (1, 1 and 12 failures).
- **Mutations the suite misses.** See CR-1 and CR-3.
- **Sixteen extra import probes.** Results are in CR-2 and CR-7.

## Requirement coverage

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | Architecture §8.5; security §1 | Yes | `Makefile:6-9` uses `uv sync --locked` and `npm ci`; fresh-clone `make install` exit 0; `tests/integration/test_checks.py:157-194` passed; I saw both real installers reject a disagreeing manifest | The automated test proves the helper script, not the installers (CR-3) |
| AC-2 | ADR-0003; ADR-0006; §8.5 | Yes | `.python-version` 3.14.10; `.node-version` 26.13.0; `pyproject.toml:21-22` uv `==0.13.15` (0.13.9 refused, exit 2); exact pins in `pyproject.toml:5-19` and `frontend/package.json:13-28`, all at the §8.5 versions; version table present in the notes | Compatibility on Linux awaits the remote run |
| AC-3 | Workflow, quality checks | Yes | `AGENTS.md` Commands table; five checks exit 0; `test_checks.py:52-71` passed (six cases) | Empty-input for the front-end half of lint and type check is covered only by the `sources` guard at `Makefile:18-20`, not by a test |
| AC-4 | Workflow, "a check that can fail" | Partly | `test_checks.py:74-112` passed; each diagnostic observed; fixtures are outside `engine web tests`, so the ordinary run passes | The tests invoke the tools, not the recorded commands (CR-1) |
| AC-5 | ADR-0002 rules 1–3; ADR-0005 rule 1 | Yes | `pyproject.toml:36-62`; `test_checks.py:115-141` runs `make lint` for cases (a) to (i), all three HTTP packages and a bare `import engine`; all 12 passed | The contract has a bypass outside the nine cases (CR-2) |
| AC-6 | ADR-0003; §8.5 | Yes | `fixtures/template.py`; `pyproject.toml:24-25`; `test_checks.py:89-98` passed; my py313 control fails | |
| AC-7 | §8.5 flag 1 | Yes | Biome 2.6.11 reported `useHookAtTopLevel` and `useAltText` (`test_checks.py:101-112`); TypeScript 7.0.2; `tsc` and `frontend/src/App.test.tsx` passed; decision recorded in the notes | The typescript-eslint version claim in VO-2 was not re-checked; it does not affect the decision rule |
| AC-8 | ADR-0013 rule 5; security §12 | Yes | `.gitignore:2-5`; my own `git check-ignore --no-index` on all four files; both examples tracked and hold one comment line each; `test_checks.py:144-154` passed | |
| AC-9 | F-1 runners, no paid usage | Yes | `.github/workflows/ci.yml:17-20`; `test_workflow.py` | |
| AC-10 | F-1 triggers | Yes | `ci.yml:2-7`; no path filter | |
| AC-11 | F-1 no duplicate runs | Cannot be verified without a remote run | The trigger shape is consistent with one run per event | Run list needed |
| AC-12 | F-1 cancel superseded | Yes (configuration) | `ci.yml:12-14`: group is `ci-<event>-<PR number or run id>`; cancellation is on only for `pull_request` | Actual cancellation not observed |
| AC-13 | F-1 caching | Cannot be verified without a remote run | Configuration half is present: `ci.yml:28-29` and `ci.yml:35-36` key on the two lock files | Cache hits on a second run needed |
| AC-14 | F-1 least privilege | Yes | `ci.yml:9-10`; no job-level block; three `uses:` with 40-character SHAs from `actions/` and `astral-sh/`; `persist-credentials: false` | SHA-to-tag correspondence not verified (CR-9) |
| AC-15 | F-1 same commands | Yes | `ci.yml:37-53` beside the `AGENTS.md` table; `test_workflow.py:67-81` builds the expected steps from `AGENTS.md` | |
| AC-16 | F-1 no database, credentials, deploy; NFR-020 | Yes | `ci.yml` read in full; fixtures contain only `Sample` and `sample.png`; `test_workflow.py:89-127` rejects 28 mutations | The mutation cases cannot distinguish conditions (CR-5) |
| AC-17 | F-1 first functioning run | No | Nothing pushed; no run exists | Not met by its own wording; see spec issue S-1 |
| AC-18 | F-1 manual checks table | Yes | `AGENTS.md` "Checks not run in CI" with the four columns; `test_workflow.py:130-138` | |

Definition-of-done item "`AGENTS.md` is changed only in its Commands section": confirmed, both diff hunks fall inside `## Commands`. The task file's specification half is unchanged; only the Status field and the implementation notes differ.

## Findings

### CR-1 — The proof-of-failure tests bypass the recorded commands for Ruff, mypy, Biome and tsc · Major

- **Location:** `tests/integration/test_checks.py:74-86` and `:101-112`; `Makefile:22-34`
- **Reference:** AC-4; Specification items 4 and 6; task Objective ("every quality check is one command that … visibly fails when it should")
- **What:** `test_python_diagnostics` runs `.venv/bin/ruff` and `.venv/bin/mypy` directly on a fixture. `test_frontend` runs `npm run lint` and `npm run typecheck` directly. Neither goes through `make lint` or `make typecheck`, which are the commands in `AGENTS.md` and the only ones CI runs. In a scratch copy I deleted, one at a time, the `ruff check` line, the `ruff format --check` line, the `mypy` line, the `npm run lint` line and the `npm run typecheck` line from the `Makefile`, and removed `--error-on-warnings` from the Biome script. `make integration` reported 61 passed every time. Only the import-contract tests run the real command.
- **Why it matters:** The tests prove the tools and their configuration work, not that the one command still calls them. A later Makefile edit (TASK-002 to TASK-004 all touch it) can drop a tool and both the check and its proof stay green. This is the same class of problem as a linter passing on zero files, which the task exists to rule out.
- **Suggested direction:** Reuse the pattern `test_imports` already uses. Copy each fixture into the temporary `project` under a checked package (or `frontend/src`), run `make lint` or `make typecheck` there, and assert non-zero exit plus the diagnostic. Keep the control that the unmodified project passes. Decide whether `--error-on-warnings` deserves a warning-level fixture or a recorded reason.

### CR-2 — A directory without `__init__.py` escapes all three import contracts · Major

- **Location:** `pyproject.toml:36-62`; `Makefile:18-20`
- **Reference:** ADR-0002 rule 3 ("enforced mechanically"); ADR-0005 rule 1; architecture §2 and §8.5; Specification item 5
- **What:** Import Linter only analyses directories that are regular packages. In a scratch copy I added `engine/orders/probe.py`, with no `engine/orders/__init__.py`, importing both `asyncpg` and `fastapi`. Ruff check, Ruff format check and `lint-imports` all passed, with "3 kept, 0 broken" and the file count unchanged at 20. Python imports `engine.orders.probe` without complaint. The same happened for `web/routes/probe.py` importing `engine.data_access`. The `sources` guard checks only the three top-level `__init__.py` files.
- **Why it matters:** The engine boundary is the property the product's integrity rests on, and it is meant to hold without anyone remembering it. Python 3 does not need `__init__.py`, so forgetting one in a new sub-package is an easy mistake. When it happens, that whole sub-package can import the driver or the web framework with a green lint.
- **Suggested direction:** Make a missing `__init__.py` a lint failure with a tool already in the stack. Ruff's implicit-namespace-package rule (`INP001`), enabled alongside the default rules for the checked packages, is the obvious candidate. Add a fixture and a test through `make lint` for it. If the rule proves unsuitable, say so under "Questions / spec issues" rather than adding a tool.

### CR-3 — `tests/check_locks.py` duplicates the installers and hides them from the AC-1 test · Minor

- **Location:** `tests/check_locks.py:1-39`; `Makefile:7`; `tests/integration/test_checks.py:191`
- **Reference:** AC-1; Specification item 2; workflow "Keep it simple"
- **What:** The script re-implements, for direct pins only, a comparison that `uv sync --locked` and `npm ci` already make for the whole tree. I confirmed both real installers fail, name the lock file and install nothing. Because the script runs first, `test_locked_install` asserts its message (`"… disagrees"`) and never reaches the installers. In a scratch copy I changed the Makefile to plain `uv sync` and `npm install`; all 61 tests still passed. The script also lives in the `tests` package although it is install tooling, and it raises a bare `KeyError` on any requirement without a specifier.
- **Why it matters:** This is 39 lines of custom code to maintain for a guarantee the tools give for free. It also means the locked forms that security §1 relies on have no regression guard.
- **Suggested direction:** Prefer removing the script and asserting on uv's and npm's own failure output in a temporary directory. uv creates an empty `.venv` before failing, so the test's "no `.venv`" assertion would need rethinking. If the script is kept, justify it in the notes and add a guard that would fail if `--locked` or `npm ci` were dropped.

### CR-4 — The Makefile silently prefers an untracked uv binary, and nothing says how to get uv 0.13.15 · Minor

- **Location:** `Makefile:1`; `tests/integration/test_checks.py:181-185`; `AGENTS.md` Commands preamble
- **Reference:** Specification item 4 ("Whatever wraps the commands must already exist on macOS and on the runner, or be installed by the locked install"); workflow "The same commands run on a developer machine and in continuous integration"
- **What:** `UV := $(or $(wildcard .cache/bootstrap/bin/uv),uv)` picks up a binary in a git-ignored directory that exists only on this Mac. The notes do not say how it was put there. On a fresh clone with the Mac's own uv (Homebrew 0.13.9), `make install` fails with "Required uv version `==0.13.15` does not match the running version `0.13.9`" (exit 2). I could run the checks only by borrowing that binary from the original working directory. `AGENTS.md` says to use uv 0.13.15 but not where it comes from.
- **Why it matters:** The owner runs this alone. A command that works only because of an undocumented file is a trap after a re-clone or on a new machine. A hidden path preference also means "the same command" can run a different binary locally than in CI.
- **Suggested direction:** Remove the special case from the Makefile and the test, and require uv 0.13.15 on `PATH`. Add one documented way to obtain exactly that version to the Commands preamble. The failure message for a wrong version is already clear.

### CR-5 — The workflow structure test is a verbatim copy of the file, so its negative cases prove little · Minor

- **Location:** `tests/integration/test_workflow.py:10-81` and `:89-127`
- **Reference:** Specification item 10; AC-16
- **What:** `check_workflow` compares the header and the setup steps with literal text. That is safe today, because any difference fails. But the 28 mutation cases can never fail individually, since any change to the text trips the equality. Only `secrets.`, `pull_request_target`, the SHA pattern and the command comparison are asserted as named properties. Permissions, triggers, runner, time limit and "no literal password" exist only as "equals this text". TASK-002 to TASK-004 each extend the workflow, so each must rewrite the literal blocks, and at that point the named protections exist only if the editor re-creates them.
- **Why it matters:** The specification wants this test to stop a later edit from quietly widening the workflow. A test that must be rewritten alongside every edit protects by diff visibility, not by rule.
- **Suggested direction:** Keep the fail-closed allow-list for steps if wished, but assert the item 10 conditions as separate named checks that survive added steps: exact trigger set, exact permissions, runner label pattern, `timeout-minutes` at most 15, every `uses:` matching the SHA pattern and publisher list, no credential-shaped keys. Each mutation should fail on its own assertion. No YAML parser is needed. Separately, both test modules resolve paths from the current directory (`test_checks.py:10`, `test_workflow.py:6-7`); anchoring them to the file's location would stop confusing failures when pytest is started elsewhere.

### CR-6 — asyncpg fails strict mypy on first import · Note

- **Location:** `pyproject.toml:27-29`
- **Reference:** Architecture §8.5 ("the foundations task tries the checker on the first engine module"); VO-3
- **What:** In a scratch copy, a module containing `import asyncpg` made `mypy` exit 1 with `[import-untyped]` ("module is installed, but missing library stubs or py.typed marker"). Nothing in this task imports asyncpg under the type check, so `make typecheck` is green today. The implementation notes record the missing marker and defer it.
- **Why it matters:** The first line of data-access code in TASK-002 will fail the type check. The choice of answer (a per-module mypy override, a stubs package, or the Pyright fallback §8.5 names) is the architect's. See spec issue S-2.
- **Suggested direction:** None for this task.

### CR-7 — The contracts cover only the packages named today · Note

- **Location:** `pyproject.toml:37,43,49,58`; `Makefile:2`
- **Reference:** Architecture §8.5 ("adapters and founder commands import only the engine's command interface")
- **What:** A new top-level package is invisible until it is added by hand to `root_packages`, to the contracts' `source_modules` and to the Makefile's `packages`. My probe `adapters/probe.py` importing asyncpg gave "3 kept". The engine may also import the exempt `tests` package ("3 kept"), which would be an indirect route to the driver.
- **Why it matters:** Founder commands and the conversation adapter arrive later and must be added in three places. Nothing fails if one is forgotten.
- **Suggested direction:** The task that adds the next package should extend all three lists, with a fixture case. A one-line comment beside `root_packages` would help.

Probes that behaved correctly: `from engine import commands` and `from engine.commands import x` are allowed in `web`; `TYPE_CHECKING` and function-level imports of asyncpg are caught; nested sub-packages with `__init__.py` are covered; `starlette.requests` and `asyncpg.pool` are caught.

### CR-8 — Placeholder tests and duplicated pins will need edits in the next tasks · Note

- **Location:** `tests/unit/test_skeleton.py:4-6`; `tests/integration/test_checks.py:151-154`; `ci.yml:27`; `pyproject.toml:4,22`; `frontend/package.json:5`
- **Reference:** AC-2; AC-3; AC-8
- **What:** `test_empty_interface` asserts the engine has no commands, and `test_credentials` asserts the example files equal one fixed comment line. Both must be replaced as soon as TASK-002 adds anything. The uv version is written in three places (`pyproject.toml`, `ci.yml`, `test_checks.py:47`), Python in two and Node in two.
- **Why it matters:** A mismatch fails closed, so this is a maintenance cost, not a risk.
- **Suggested direction:** None required. Expect a security patch release to touch several files.

### CR-9 — Action SHAs and runner-side versions are unverified until the first run · Note

- **Location:** `.github/workflows/ci.yml:22,25,32`; `frontend/package.json:5`; `frontend/.npmrc:1`
- **Reference:** AC-14; AC-17; Specification item 9
- **What:** I could not confirm that the three 40-character SHAs are the commits of v6.0.2, v7.3.1 and v6.3.0 in the publishers' own repositories. A SHA can exist in a fork's network, so format alone is not proof. I also could not confirm that the runner's Node 26.13.0 ships npm 11.20.0, which the exact `engines.npm` pin with `engine-strict` requires.
- **Why it matters:** These are the remaining ways the first remote run can fail or be subtly wrong.
- **Suggested direction:** Before the first authorised push, compare each SHA with its tag (for example `git ls-remote --tags` on each action repository) and record the result with the AC-17 evidence.

### CR-10 — What was done well · Note

- **Location:** `uv.lock`; `frontend/package-lock.json`; `.github/workflows/ci.yml`; `fixtures/`
- **Reference:** Security §1; AC-14; Specification item 6
- **What:**
  - Both lock files are complete and clean. `uv.lock` has 34 packages, all from PyPI with hashes. The npm lock has 108 entries, all from `registry.npmjs.org` with integrity values, and includes the Linux x64 binaries for Biome, Rolldown, TypeScript 7 and Lightning CSS, so a lock generated on a Mac should install on the runner.
  - The workflow is tight: read-only permissions, `persist-credentials: false`, no secrets, a per-pull-request concurrency group, and `!cancelled()` so one run reports every failing check.
  - The fixtures are minimal, and each test asserts the specific diagnostic or contract name, not just a non-zero exit.
  - The "Web uses commands only" contract forbids all of `engine` and allows only `engine.commands`, so new private engine modules are protected by default.
- **Why it matters:** These are the patterns worth repeating in later tasks.
- **Suggested direction:** None.

## Spec issues

For the architect; not held against the implementation.

- **S-1 — AC-17 and AC-11 cannot be met before the merge as written.** Codex raises this under "Questions / spec issues", and I agree. From general knowledge of GitHub (not re-read today), `workflow_dispatch` is offered only for a workflow file on the default branch, and this is the first workflow. AC-17 requires a manual run on the task branch before review. AC-11 asks for the merge-to-`main` run to be recorded, while the definition of done requires every criterion met before `Reviewed`. The owner needs to decide the sequence: for example, pull-request evidence before review, with the manual-dispatch and `main` evidence recorded after the merge.
- **S-2 — Architecture §8.5 leaves asyncpg's typing to "the first engine module", which is not in TASK-001.** The outcome is now known (CR-6): strict mypy rejects the import. TASK-002's specification should state the approved answer before implementation starts.
- **S-3 — Review precondition.** The task header reads `In Progress`, and the notes say the owner asked for that. The workflow's lifecycle expects `In Review` before a review. If a pre-merge review of an `In Progress` task is intended, the main session should record that in the task or the workflow.
- **S-4 — Specification item 10 requires "a time limit of at most 15 minutes"; the test accepts only exactly 15.** Harmless, but a later reduction would need a test edit. This goes away if CR-5 is taken up.
