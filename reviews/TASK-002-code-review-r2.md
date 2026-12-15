# TASK-002 — code review, round 2 (delta)

| | |
|---|---|
| **Task** | TASK-002 — database, roles and migration pipeline |
| **Review type** | Code review, delta, round 2 |
| **Reviewer** | Claude, main session, at the owner's instruction (as in round 1) |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` (local only) |
| **Base commit** | `6b04d335a26252f3229fc1fb4737594600570fa3` (`main`) |
| **Previously reviewed commit** | `612f41044209507634992fc45a324926e2587bad` |
| **Reviewed commit** | `d51811681705540e4ec45e15c6b5eca9335a668b`; implementation in `a3a6aee` (the later commit changes only the task file) |
| **Task status at review** | `In Review` |
| **Date** | 2026-12-14 |
| **Verdict** | **Approve** — no Blocker, Major or Minor finding open; 2 Notes; 4 suggestions answered; spec issues unchanged |

Scope: the diff `612f410..d518116` — `engine/data_access/pool.py`,
`engine/transaction.py`, `tools/database.py` and three test files; 268 insertions, 46
deletions. No dependency, workflow, migration, Compose or configuration change. Nothing
else was re-reviewed.

Still required before `Reviewed`: the QA review, the two focused reviews, the GitHub
Actions run (AC-19 to AC-21), and the spec issues of round 1.

## Checks run by the reviewer

At the reviewed commit, pinned uv 0.13.15 on `PATH`.

| Command | Outcome |
|---|---|
| `make lint` | Exit 0 — 4 contracts kept |
| `make typecheck` | Exit 0 — mypy strict, 28 files |
| `make unit` | Exit 0 — 8 Python, 1 front-end |
| `make validate` | Exit 0 |
| `make integration` | Exit 0 — 142 passed in 20 s; no scratch database left |
| `make install`, `build`, `format`, `servers`, `roles`, `migrate`, `schema` | Not run by the reviewer |
| GitHub Actions | Not run — the branch is not pushed |

## Round 1 findings

| ID | Severity | Status | How it was verified |
|---|---|---|---|
| CR-1 | Major | **Resolved** | `OSError` is translated only around acquire, begin, commit and release. The reviewer's probe: `FileNotFoundError` and `TimeoutError` raised in the block leave as themselves; the row written before them is gone. Mutation (translate caller `OSError` again) fails `test_caller_error` twice. Removing the translation at acquire fails `test_pool_limit` and `test_unreachable`, so the driver's own time-outs are still covered |
| CR-2 | Major | **Resolved** | `test_database_acl[server]` reads owner, `schema_migrations` owner and the access list of `restaurant_test` itself. It runs on CI's fresh server, where it is a true regression test |
| CR-3 | Minor | **Resolved** | The helper sends `COMMIT` itself and requires the reply `COMMIT`. Probe: an error caught inside the block now ends in a *defect* fault, zero rows. Mutation fails `test_aborted_commit` |
| CR-4 | Minor | **Resolved** | A driver error without a code is a *defect* with no context; the text does not appear in the formatted traceback. Mutation fails `test_driver_error_without_code` |
| CR-5 | Minor | **Resolved** | Decided from the connection's state, captured before the rollback. Mutation back to the message test fails `test_lost_connection` and `test_driver_error_without_code` |
| CR-6 | Minor | **Resolved** | `test_drop_guard` and `test_failure[base_edit]`. Both mutations that survived in round 1 now fail |
| CR-7 | Minor | **Resolved** | Tool errors carry the tool's own message, with connection addresses and passwords (raw and URL-encoded, and the two lines after a `\password`) replaced. Mutation of the redaction fails `test_diagnostics` |
| CR-8 | Suggestion | Deferred, answered | Codex's objection is sound: a shared project name would let a second checkout recreate the first one's servers with other credentials |
| CR-9 | Suggestion | Deferred, answered | Kept as specified until an overload policy exists |
| CR-10 | Suggestion | Deferred, answered | |
| CR-11 | Suggestion | Deferred, answered | Referred to the security design |

Nine mutations were run in a scratch clone; all nine were caught. The clone was removed;
the working tree and `HEAD` were unchanged.

## Regression probes on the rewritten helper

The helper now sends `BEGIN`, `COMMIT` and `ROLLBACK` itself, so it was probed again
against the test server, in a scratch database:

| Case | Result |
|---|---|
| A deferred foreign key that fails at `COMMIT` | *defect*, 23503, constraint and table named, no context, no row |
| Backend terminated just before `COMMIT` | *unavailable*, no row, pool usable |
| An argument the driver cannot encode | *defect*, 22000; the value is not in the traceback |
| Task cancelled mid-statement | `CancelledError`; no row; pool usable |
| Driver's per-call `timeout=` expires in the block | Raw `TimeoutError`; rolled back (CR-12) |
| `conn.transaction()` used inside the block | *defect* (CR-13) |

## New observations

### CR-12 — A driver call given its own `timeout=` ends as a plain `TimeoutError` · Note

- **Where:** `engine/transaction.py:38-46`
- **What:** The price of CR-1's fix: inside the block an `OSError` is taken to be the
  caller's. The driver raises `TimeoutError` only when a call is given `timeout=`; the
  pool sets none, and the three database time-outs arrive as server errors and are
  classed correctly. The transaction is rolled back and no text escapes.
- **For later:** if a command ever passes `timeout=` to a driver call, decide then
  whether that is *unavailable*.

### CR-13 — The driver's savepoint API cannot be used inside the helper · Note

- **Where:** `engine/data_access/pool.py:57-58`
- **What:** Because the transaction is opened with a plain `BEGIN`, asyncpg refuses
  `conn.transaction()` inside it; it ends as a *defect*. The specification asks for
  one transaction helper and no nesting, so this agrees with it. A command that needs
  a savepoint would issue `SAVEPOINT` itself, and that would be a design decision.

## Spec issues — unchanged from round 1

S-1 to S-3 (Codex's three questions), S-4 (the runtime role can use the `postgres`
maintenance database), S-6 (Docker Desktop's default binding; 13 IPv6 attempts that
time out). S-5 is answered by the fix to CR-3 and should be written into the
specification with the others.

## Scope

The delta adds no dependency, tool, migration or workflow step, and widens no
privilege. The engine's command interface still exposes `DatabaseFault` only.
