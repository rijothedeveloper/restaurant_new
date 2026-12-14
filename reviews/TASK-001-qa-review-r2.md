# TASK-001 — QA review, round 2

| | |
|---|---|
| **Task ID** | [TASK-001](../tasks/TASK-001-project-skeleton-and-quality-checks.md) |
| **Review type** | QA |
| **Round** | 2 (delta from `bd7cbe426fbfd6166da6a5fb627e9a2afc218678`) |
| **Reviewer** | qa-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-001-project-skeleton-and-quality-checks` |
| **Base commit** | `c9f9558c9a195c9284c5f9ac53cc4adcfd7ab8e8` |
| **Reviewed commit** | `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3` |
| **Verdict** | Approve |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

The branch tip is `2784c52dc44e3f3479bd869d28613fd3a706cfd3`. `git diff --name-only ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3..2784c52dc44e3f3479bd869d28613fd3a706cfd3` lists only the task file, so `ecdecb6…` is the last implementation commit. `git merge-base main <branch>` is `c9f9558…`. The branch did not move during the review.

## Summary

Both Minor findings from round 1 (QA-1 and QA-2) are resolved: I saw each fix in the code and saw each new test fail when I undid the behaviour in a scratch copy. The delta changes two test files only, and all checks pass in a fresh clone with 78 integration tests (75 before). There are no Blocker, Major or Minor findings; two new Notes and three carried Notes remain.

**The verdict does not make the task ready to merge.** AC-11, AC-13 and AC-17 are still not met, because no remote run exists. As in round 1 (S-2), I record them as not yet met under the owner-confirmed first-run sequence, not as implementation defects.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 0 |
| Note | 5 (2 new, 3 carried) |

## Reviewed against

Unchanged from round 1. The delta touches none of the cited documents.

- Requirements: no `REQ` (foundations work). NFR-020 as it applies to test data — `docs/requirements.md`, Approved.
- Specs: `docs/architecture.md` §8.5; `docs/security.md` §12; `docs/workflow.md` "Automated quality checks"; `tasks/PLAN-A0-foundations.md` (F-1) — all Approved.
- Task specification: item 10 (no `secrets` reference, no literal password or connection value) and AC-1, AC-16.
- The task's specification half changed only in the first-run sequence note, which now records the owner's confirmation. No criterion changed.
- Task status: the header says `In Progress`, not `In Review` (S-1, unchanged).

## Test results

All checks were run by me in a fresh clone at the reviewed commit, at `/private/tmp/claude-501/s/098181174388/scratchpad/qa-task-001-r2/clone`. Nothing was run in the repository's working directory.

- **Environment:** macOS 27.2 arm64, GNU Make 3.81, Node 26.13.0, npm 11.20.0, Python 3.14.10 (Homebrew).
- **uv:** 0.13.15, from the round-1 scratch install made by the `AGENTS.md` method, with scratch uv and npm caches.
- **CI:** no GitHub Actions run exists for any commit.

| Check | Command or CI run | Result |
|---|---|---|
| Install | `make install` | Exit 0. `uv sync --locked` installed 32 packages; `npm ci` added 54. `uv sync --locked --check` afterwards: "Would make no changes" |
| Unit tests | `make unit` | Exit 0. pytest 1 passed; Vitest 1 passed |
| Integration tests | `make integration` | Exit 0. 78 passed (9.5 s). Run three times: 78 passed each time, nothing flaky |
| Lint | `make lint` | Exit 0. Covers the changed test files (`tests` is a linted package) |
| Type check | `make typecheck` | Exit 0. mypy and `tsc --noEmit` clean |
| Build | `make build` | Exit 0. Non-empty `dist/index.html` |
| Migration validation | — | n/a — no migrations in this task |
| GitHub Actions | — | **Not run.** Nothing pushed, no authorisation |

- `git status` in the clone was clean after all of the above.
- No test is skipped, expected to fail, or disabled. No existing test was deleted or weakened: `test_locked_install` keeps its four assertions, and the 29 earlier workflow mutations are all still present.
- Codex's recorded count (78 integration tests, 31 mutations) matches what I observed.

## Requirement coverage

Only the rows the delta changes. All other rows stand as in round 1. "C" is `tests/integration/test_checks.py`; "W" is `tests/integration/test_workflow.py`.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | Architecture §8.5; security §1 | Yes | Now also C `test_transitive_lock_edit` (C:215-232), which runs the real `make install` offline and requires uv's own refusal. Mutations: removing the `uv sync --locked` line, or appending `\|\| true` to it, fails this test | The npm transitive case is still manual only — QA-7 |
| AC-16 | F-1 databases, credentials, no deploy; NFR-020 | Yes | W:32-38 (widened rules); W:182-183 (two new mutations, 31 in all). Restoring either old rule fails exactly its new mutation. 25 further variants of mine all rejected | One URL form reaches only the allow-list — QA-6 |
| AC-11 | F-1 no duplicate runs | No — not yet observable | Unchanged | No remote run |
| AC-13 | F-1 caching | No — not yet observable | Unchanged | No remote run |
| AC-17 | F-1 first functioning workflow | No — not yet observable | Unchanged | No remote run; VO-4 open |

## Previous findings

| Finding | Codex's response | Verified? | Evidence |
|---|---|---|---|
| QA-1 (Minor) | Fixed | Resolved | `tests/integration/test_workflow.py:32-38,182-183`. See below |
| QA-2 (Minor) | Fixed | Resolved | `tests/integration/test_checks.py:166-232`. See below |
| QA-3 (Note) | No change | Unchanged — no action was required | No front-end format fixture was added. The round-1 manual probe remains the only evidence |
| QA-4 (Note) | No change | Unchanged — no action was required | `Makefile:1` and the import contracts are untouched by the delta |
| QA-5 (Note) | No change | Unchanged — still outstanding | No remote run exists. All results are from macOS arm64 |

**QA-1, evidence.**

- The secrets rule is now a case-insensitive match on the whole word `secrets`. The credentials rule additionally refuses `scheme://user:password@host`.
- Both suggested mutations were added, and the test requires each to fail for its own named reason.
- Mutation probes in scratch copies:
  - With the old secrets rule restored, only `secrets['VALUE']` failed (1 failed, 77 passed).
  - With the URL alternative removed, only the `postgres://u:p@h/db` case failed (1 failed, 77 passed).
- My own variants, each rejected with the reason `secrets`: double-quoted bracket form, upper case, `toJSON(secrets)`, a space before the bracket, a `secrets: inherit` key.
- My own variants, each rejected with the reason `credentials`: an upper-case scheme, `postgresql+asyncpg://` with a port, a percent-encoded password, a shell-variable password, a URL inside a `with:` value, a `password=` key-value string, `PGPASSWORD=`.
- Control: a URL with a port and no password (`https://example.com:8080/a@b`) is not flagged by the credentials rule.

**QA-2, evidence.**

- The new test changes only the transitive Starlette entry in a temporary `uv.lock` and runs `make install` with uv and npm offline.
- It asserts uv's "Failed to parse `uv.lock`" and "inconsistent version" messages, the edited lock unchanged, no installed distribution, and no `node_modules`.
- I reproduced it by hand: exit 2, the lock's checksum identical before and after, and the preflight passing first (so the refusal is uv's, not the script's).
- The `.venv` assertion is "no installed distributions" rather than "no `.venv`". That is correct: uv creates an empty environment before it parses the lock, and I saw the empty `.venv` in my manual run.
- Replacing the installer with `uv sync` or `uv sync --frozen` does not fail this test, because uv refuses a malformed lock in every mode. `test_locked_recipes` catches both, so the `--locked` flag is still protected.

## Findings

### QA-6 — A connection URL with a password but no user name passes the credentials rule · Note

- **Location:** `tests/integration/test_workflow.py:34-38`
- **Reference:** AC-16; Specification item 10
- **What:** `R=redis://:pw@h:6379/0 make integration` was rejected with the reason `commands`, not `credentials`. The new pattern requires at least one character before the colon. The same applies to `postgres://:pw@host/db`, which the PostgreSQL driver accepts. Reproduce with `/private/tmp/claude-501/s/098181174388/scratchpad/qa-task-001-r2/wf_probe.py`.
- **Why it matters:** It is the same kind of gap as QA-1, much narrower. The criterion holds today because the step allow-list refuses the line. It would matter only once TASK-002 loosens the allow-list, and the form is unusual.
- **Suggested direction:** Allow an empty user name in the pattern and add one mutation for it, when the rule is next touched. Related probes that also reach only the allow-list, none of them a literal password under item 10: `${{ github.token }}`, `$GITHUB_TOKEN`, `${{ vars.X }}`, `API_TOKEN=abc`.

### QA-7 — The npm transitive lock edit is still proven by hand only · Note

- **Location:** `tests/integration/test_checks.py:215-232`
- **Reference:** AC-1; round-1 QA-2
- **What:** The new automated case covers uv. I re-ran the npm half by hand: with `scheduler` changed from 0.28.0 to 0.0.1 in a scratch `package-lock.json`, `npm ci` exited non-zero, installed nothing, and left the lock's checksum unchanged. The implementation notes do not say that this half rests on a manual run.
- **Why it matters:** QA-2 asked for one case or a recorded manual run, and one case was added, so the finding is resolved. But the front-end lock is the larger of the two, and its installer's refusal is shown only by text comparison of the recipe and by two reviews' manual runs.
- **Suggested direction:** A matching offline npm case, or one sentence in the notes naming the manual run. Not required for this task.

### Carried Notes

QA-3, QA-4 and QA-5 stand as written in round 1. None requires action in this task; QA-5 is the outstanding remote evidence.

## Review level and scope check

Standard remains the right level. The delta is two test files, 52 insertions and 18 deletions. It changes no application code, configuration, workflow, lock file or dependency, and it touches no focus area. No change is unaccounted for, and I found no undeclared deviation.

## Spec issues

- **S-1 to S-4** from round 1 are unchanged. In particular the task is still `In Progress` (S-1), and the action SHAs have still not been compared with their version tags by a reviewer (S-3); I performed no remote operation.
- **S-5, now sharper.** The widened rules are deliberately conservative, and TASK-002's specification must account for three things I observed:
  - any variable whose name contains `password` is refused, whatever its value;
  - a URL whose password is a shell variable (`postgres://u:$P@h/db`) is refused, although it is not a literal;
  - the word `secrets` is refused anywhere, including in a comment.
  
  A disposable database with a password generated inside the run will need one of these relaxed, and the specification should say which form is allowed and how the test tells it from a literal.

## Worth learning from

- **A mutation that must fail for its own reason.** Round 1 showed two forbidden lines being refused by the wrong rule. The fix was not only to widen the rules but to add each line to the mutation table, where the test demands the matching reason name. When I restored either old rule, exactly one test failed, which is what a precise test looks like.
- **Asserting what really happens, not what one expects.** uv creates an empty environment before it reads the lock. A test that insisted on "no `.venv`" would have failed for a harmless reason, so the test asserts "nothing was installed" instead. The assertion matches the promise in AC-1 rather than an incidental detail.
- **A guard against a stale test.** `test_transitive_lock_edit` asserts that its edit changed the file. When Starlette is next upgraded, the test will fail loudly instead of silently testing nothing.

Scratch material from this review, outside the repository: `/private/tmp/claude-501/s/098181174388/scratchpad/qa-task-001-r2/` (the clone, the mutation copies `p-a1`, `p-a2`, `p-b1` to `p-b4`, the manual runs `m1` and `m2`, and `wf_probe.py`). The repository at `/Users/rijogeorge/logicshades/restaurant-ai` was not modified.
