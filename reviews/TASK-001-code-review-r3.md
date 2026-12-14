# TASK-001 — Code review, round 3

| | |
|---|---|
| **Task ID** | [TASK-001](../tasks/TASK-001-project-skeleton-and-quality-checks.md) |
| **Review type** | Code |
| **Round** | 3 (delta from `bd7cbe426fbfd6166da6a5fb627e9a2afc218678`) |
| **Reviewer** | code-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-001-project-skeleton-and-quality-checks` |
| **Base commit** | `c9f9558c9a195c9284c5f9ac53cc4adcfd7ab8e8` |
| **Reviewed commit** | `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3` |
| **Verdict** | Approve |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

## Summary

I reviewed the implementation diff `bd7cbe4..ecdecb6`, which changes two test files and nothing else. The changes are correct, each new test is load-bearing under my own mutations, and all seven recorded commands exit 0 in a fresh clone at the reviewed commit. I found no regression against CR-1 to CR-13; the three new findings are Notes.

Four things the owner should know:

- **This verdict does not make the task `Reviewed`.** AC-11, AC-13 and AC-17 still have no remote run and are not met.
- **CR-9 is still unverified.** No reviewer has compared the three action SHAs with their version tags; the confirmed first-run sequence requires that before the push.
- **The verdict covers the branch tip.** The tip is `2784c52dc44e3f3479bd869d28613fd3a706cfd3`; the only file changed after the reviewed commit is `tasks/TASK-001-project-skeleton-and-quality-checks.md`. The branch did not move during the review, and the repository's working tree was clean before and after.
- **The task header still reads `In Progress`, not `In Review`** (S-3, the owner's recorded instruction). I reviewed on the brief's instruction.

I did not read the QA reviewer's report. I did read Codex's "Review responses", which summarise QA-1 and QA-2; I treated that as a pointer to where to look, not as evidence.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 0 |
| Note | 3 |

## Reviewed against

- Requirements: NFR-020 (fictional test data). The task implements no `REQ`.
- Task specification: `tasks/TASK-001-project-skeleton-and-quality-checks.md`, specification half — items 2 and 10, the error-handling table, AC-1 and AC-16 are the parts the delta bears on. Since round 2 the "First-run sequence" section changed in one sentence (commit `1af0083`): the owner confirmed the split on 2026-12-14. It states that it changes when evidence is gathered, not what any criterion requires, so nothing already reviewed is reopened.
- Specs: `docs/architecture.md` §8.5; `docs/security.md` §1, §12; `docs/workflow.md` "Automated quality checks" (all Approved).
- ADRs: ADR-0002, ADR-0003, ADR-0005 rule 1, ADR-0006 (all Accepted).
- Round-2 report: `reviews/TASK-001-code-review-r2.md`.

## Test results

All commands ran in a fresh local clone at `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3`, at `/private/tmp/claude-501/s/098181174388/scratchpad/review-task-001-r3/clone`, not in the repository's working directory. Environment: macOS arm64, Node 26.13.0, npm 11.20.0, GNU Make 3.81. The uv on `PATH` is Homebrew 0.13.9, so I obtained uv 0.13.15 by the method in `AGENTS.md` (Commands), with a scratch target directory in place of `$HOME/.local/uv-0.13.15`, and put it first on `PATH`.

| Check | Command or CI run | Result |
|---|---|---|
| Install | `make install` | Exit 0. The `fsevents@2.3.3` install-script warning is unchanged. |
| Lint | `make lint` | Exit 0. Biome checked 4 files. |
| Type check | `make typecheck` | Exit 0. |
| Unit tests | `make unit` | Exit 0. pytest 1 passed; Vitest 1 passed. |
| Integration tests | `make integration` | Exit 0. 78 passed in 9.71s (75 in round 2, plus 3 new). |
| Build | `make build` | Exit 0. `dist/index.html` and a 218.94 kB bundle. |
| Format | `make format` | Exit 0. Working tree stayed clean. |
| Migration validation | — | n/a: the diff contains no migrations. |
| GitHub Actions | — | **Not run.** Nothing has been pushed and no remote operation was permitted. Linux behaviour remains unverified. |

Mutation probes, made in the scratch clone only and restored after each (`git status` clean each time). "Caught" means `pytest tests/integration` failed.

| Probe | Change | Outcome |
|---|---|---|
| N1 | Restore the old secrets rule (`"secrets." not in text.lower()`) | Caught: only the new `secrets['VALUE']` case fails (1 failed, 73 passed before stop) |
| N2 | Disable the new credential-URL alternative in the regular expression | Caught: only the new `postgres://u:p@h/db` case fails |
| N3 | Delete the `uv sync --locked` line from `Makefile` | Caught: `test_transitive_lock_edit` |
| N4 | `uv sync --locked` → `uv sync` | Caught: `test_locked_recipes` (regression control for round 2's M9) |
| N5 | Delete the `check_locks.py` preflight line | Caught: `test_locked_install` (regression control for M12) |

Other probes:

- **The transitive edit by hand.** In a scratch project I changed only Starlette's version in `uv.lock` from 1.10.0 to 1.9.0 and ran `make install UV_CACHE_DIR=<scratch> UV_OFFLINE=1 npm_config_offline=true`. The preflight passed; `uv sync --locked` exited 2 with "Failed to parse `uv.lock`" and "inconsistent version"; an empty `.venv` was created; no `node_modules`. This matches what the test asserts.
- **npm's offline flag.** With an empty scratch npm cache, `npm_config_offline=true npm ci` exits 1 with `ENOTCACHED`. The flag is honoured.
- **Fourteen workflow probes against `check_workflow`.** The unmodified file is accepted. Rejected for "secrets": the word in a comment, upper-case `SECRETS.X`, `toJSON(secrets)`, `secrets: inherit`. Rejected for "credentials": `https://user:tok@…`, an upper-case scheme, a credential URL in a job `env` block and in a workflow `env` block, `PGPASSWORD`. Two credential-URL shapes are not caught by the credentials rule but are still rejected by the step allow-list (see CR-15). URLs without credentials (`ssh://git@…`, `http://localhost:5432/`) do not trip the credentials rule.

## Requirement coverage

Only the rows the delta changes are listed. Every other row stands as recorded in rounds 1 and 2.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | Architecture §8.5; security §1 | Yes | `tests/integration/test_checks.py:166-231`; `Makefile:5-8`; N3, N4, N5 | New: uv's own refusal of a lock edit the preflight does not see |
| AC-16 | F-1 no database, credentials, deploy; NFR-020 | Yes | `tests/integration/test_workflow.py:32-38`, `:179-185`; N1, N2 | 31 mutations, each required to fail for its named rule. The new test values (`u:p@h/db`, `VALUE`) are synthetic |
| AC-11 | F-1 no duplicate runs | Cannot be verified without a remote run | Unchanged | Not met |
| AC-13 | F-1 caching | Cannot be verified without a remote run | Unchanged | Not met |
| AC-17 | F-1 first functioning run | No | Nothing pushed; no run exists | Not met |

## Previous findings

Round 2 had no Blocker, Major or Minor finding. I checked the earlier findings only where the delta could affect them.

| Finding | Codex's response | Verified? | Evidence |
|---|---|---|---|
| CR-1 (Major, r1) | Fixed in round 2 | Still resolved | `Makefile`, the fixtures and `test_diagnostics` are not in the delta; 78 passed. |
| CR-2 (Major, r1) | Fixed in round 2 | Still resolved | `Makefile:23-24` unchanged. |
| CR-3 (Minor, r1) | Kept, justified | Still resolved; strengthened | `test_locked_install` was refactored onto a shared fixture (`test_checks.py:166-212`) with the same assertions; N5 confirms it still fails without the preflight. `test_locked_recipes` is unchanged; N4 confirms. |
| CR-4 (Minor, r1) | Fixed in round 2 | Still resolved | `AGENTS.md` is not in the delta; I used its method again and got `uv 0.13.15`. |
| CR-5 (Minor, r1) | Fixed in round 2 | Still resolved | The two changed assertions keep their own rule names; N1 and N2 each fail exactly one case. |
| CR-6, CR-7, CR-8 (Notes) | Acknowledged | Unchanged | Not touched by the delta. |
| CR-9 (Note) | No fresh lookup | Unverified | `.github/workflows/ci.yml` is unchanged. No remote operation was permitted, so the SHA-to-tag comparison remains outstanding. |
| CR-10 (Note) | Preserved | Confirmed | `uv.lock`, `frontend/package-lock.json`, `ci.yml`, `pyproject.toml` and `Makefile` are untouched by the delta. |
| CR-11 (Note, r2) | — | Unchanged | No action was required. |
| CR-12 (Note, r2) | — | Unchanged | The SHA format check at `test_workflow.py:79-81` is as before; depends on CR-9. |
| CR-13 (Note, r2) | — | Partly addressed | `tests/check_locks.py` still sits in `tests/`. The second half — no behavioural test of a real installer on a disagreeing lock — is now answered for uv by `test_transitive_lock_edit`. |
| S-1 (spec) | — | Resolved | The task file records the owner's confirmation of the first-run sequence on 2026-12-14. |
| S-2, S-3, S-5 (spec) | — | Carried | See "Spec issues". |

## Findings

### CR-14 — The secrets rule now rejects the bare word anywhere in the file · Note

- **Location:** `tests/integration/test_workflow.py:32`
- **Reference:** Specification item 10; AC-16
- **What:** The rule changed from the substring `secrets.` to the whole word `secrets`, case-insensitive. This closes the bracket form `secrets['VALUE']`, and also `toJSON(secrets)` and `secrets: inherit`. It also rejects a comment such as `# no secrets here`. Codex's response declares this trade-off.
- **Why it matters:** The specification names `secrets.`; the new rule is stricter, in the safe direction. A test that guards a security property should fail on anything that looks like the forbidden thing and let a person decide — a false alarm costs a minute, a missed reference could expose a credential. The only cost is that a future editor who writes the word in a comment gets a failure labelled just "secrets".
- **Suggested direction:** None required. When TASK-002 adds its database, keep this rule and choose wording in the workflow that avoids the word.

### CR-15 — The credential-URL rule is a heuristic with known gaps, backed by the step allow-list · Note

- **Location:** `tests/integration/test_workflow.py:34-38`
- **Reference:** Specification item 10 ("no literal value for a password or connection variable"); AC-16
- **What:** The new pattern catches `scheme://user:password@host`. Two shapes pass it: an empty user name (`redis://:p@h/0`) and a password containing `/`. In my probes both were still rejected, by the "commands" assertion, because any altered `run:` line fails the exact step list. A URL in an `env:` block is caught by the credentials rule itself.
- **Why it matters:** No pattern can recognise every credential, so this rule should not be read as proof that none is present. The real protection is the allow-list: the workflow may contain only the exact steps and keys the test names. The credential rule adds a clearer failure message for the commonest mistake, which is what it is for.
- **Suggested direction:** None required. If TASK-002 loosens the step allow-list to admit a database service, re-examine this pattern at that point, since it would then carry more weight.

### CR-16 — What the transitive-lock test does and does not prove · Note

- **Location:** `tests/integration/test_checks.py:184-193`, `:215-231`
- **Reference:** AC-1; Specification item 2; error-handling row "A lock file disagrees with its manifest"
- **What:** `test_transitive_lock_edit` edits Starlette's version in a temporary `uv.lock` and requires uv's own error. Three properties are worth knowing:
  - It asserts uv's message wording ("Failed to parse `uv.lock`", "inconsistent version"). That wording belongs to uv 0.13.15 and may change with a uv upgrade.
  - The refusal comes from uv noticing that the version disagrees with the wheel's file name. It shows uv rejects a tampered lock; it is not a test of the `--locked` flag. The flag is guarded by `test_locked_recipes` (N4). I did not test whether plain `uv sync` gives the same parse error; I expect it does.
  - `npm_config_offline=true` keeps a regressed recipe from reaching the network. In N3, with the uv line deleted, `npm ci` succeeded from the machine's existing npm cache and installed into the temporary directory. The test still failed, so nothing is hidden, and nothing outside the temporary directory was written.
- **Why it matters:** The test is sound and runs fully offline, which also makes it safe on the CI runner. Knowing which line of defence each test covers prevents a future maintainer from deleting `test_locked_recipes` in the belief that this test replaces it.
- **Suggested direction:** None required. At the next uv upgrade, expect to update the two asserted phrases if this test fails.

## Architecture compliance

The delta changes `tests/integration/test_checks.py` and `tests/integration/test_workflow.py` only. It adds no dependency, service, configuration or pattern, and needs no ADR. `Makefile`, `AGENTS.md`, `pyproject.toml`, both lock files, `.github/workflows/ci.yml` and all engine, web and front-end source are unchanged, so what the checks enforce in CI is the same as in round 2, plus three tests. Both changed rules tighten the workflow guard that F-1 and Specification item 10 require.

## Review level and scope check

Standard remains correct. The delta touches no payments, authentication, migration or customer-facing AI code, so no focused review is needed. Both changes are accounted for by the task (AC-1, AC-16). I found no undeclared deviation: the notes' counts (78 tests, 31 mutations) match what I observed, and Codex's commits since round 2 do not touch the specification half of the task file.

The other commits in the range (`9ee998d`, `1af0083`, `1fb976f`, `2784c52`) change only `docs/`, `reviews/` and `tasks/`.

## Spec issues

- **S-2 (carried) — asyncpg typing must be decided in TASK-002's specification** before implementation starts.
- **S-3 (carried) — status.** The header reads `In Progress`; the task file records the owner's instruction for this task.
- **S-5 (carried) — AC-1 and the lock preflight.** Still for the architect to confirm whether the preflight's stricter reading is intended. Not held against the implementation.
- **S-6 (new, small) — Specification item 10 says "no `secrets.` reference".** The test now forbids the word `secrets` in any form. If the architect agrees with the stricter rule, the specification text could say "no reference to the `secrets` context" so the document matches the test.

## Worth learning from

- **Test the near-miss, not only the obvious case.** The old rule caught `secrets.VALUE` and missed `secrets['VALUE']`, which GitHub treats identically. A guard written as a text match needs a negative case for each spelling of the thing it forbids.
- **Two layers, each with its own test.** The preflight catches a stale direct pin that the installers accept; uv catches a tampered transitive entry that the preflight does not read. Each test names the layer it relies on, so a failure says which defence broke.
- **Make a failing-path test safe to fail.** The install tests run in a temporary directory with a private uv cache and both installers forced offline, so even a regression cannot touch the developer's environment or the network.
