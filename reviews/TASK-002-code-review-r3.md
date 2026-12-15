# TASK-002 — code review, round 3 (delta)

| | |
|---|---|
| **Task ID** | [TASK-002](../tasks/TASK-002-database-roles-and-migration-pipeline.md) |
| **Review type** | Code review — delta, also verifying the Minor findings of the QA and two focused reviews at the owner's request |
| **Round** | 3 |
| **Reviewer** | Claude (main session) |
| **Review date** | 2026-12-15 |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` |
| **Base commit** | `6b04d335a26252f3229fc1fb4737594600570fa3` |
| **Previously reviewed commit** | `d51811681705540e4ec45e15c6b5eca9335a668b` |
| **Reviewed commit** | `7a7b744b15ed2605e6dbcf57d183d586fd374f5a` (last implementation commit `89c0e2738db931adac50c8dcbab36becedcf8d4b`; the commit after it changes the task file only) |
| **Verdict** | Approve |

_This verdict applies to the implementation at the reviewed commit only._

## Scope

The diff `d518116..7a7b744`, limited to implementation files: `tools/database.py`,
`tests/integration/test_migrations.py`, `test_privileges.py`, `test_transactions.py`.
Reviewed against the task specification as changed by C-1 to C-6 (commit `35e3569`).
Nothing else in the implementation changed, and nothing else was re-reviewed.

## Test results

Run by me at `7a7b744` on the owner's Mac, pinned uv 0.13.15 first on `PATH`.

| Check | Command | Result |
|---|---|---|
| Lint | `make lint` | Exit 0 |
| Type check | `make typecheck` | Exit 0 |
| Unit tests | `make unit` | Exit 0 |
| Migration validation | `make validate` | Exit 0 |
| Integration tests | `make integration` | Exit 0 — 151 passed in 24.39 s |
| `test_silent_server`, 8 repeats | pytest `-k silent_server` | 8 of 8 passed, 0.32–0.33 s each |
| GitHub Actions | — | **Not run.** No push is authorised |

Not run: `make install`, `credentials`, `servers`, `roles`, `migrate`, `schema`,
`format`, `build`. Codex reports them at exit 0; that is reported, not verified.

## Findings from the earlier reviews

| Finding | Status | What I saw |
|---|---|---|
| Authorisation FR-1 — login check never tested the password | **Resolved** | Container clients now connect to the container's own hostname, where the image's `pg_hba` rule is `scram-sha-256` (read from `pg_hba_file_rules`). Mutation back to `127.0.0.1`: `test_setup_password` fails |
| Authorisation FR-2 — drifted role attributes left alone | **Resolved** | Set-up re-asserts the fixed attributes on every run, and on the `app_runtime` group. Mutation removing it: `test_setup_repairs_attributes` fails |
| Migration FR-1 — out-of-order migration accepted (C-6) | **Resolved** | `migrate --strict` in the one shared function. Mutation removing it: `test_failure[early]` fails |
| Migration FR-2 — Git-reading `previous()` untested | **Resolved** | `test_previous` runs the real reader against `HEAD` and compares bytes; `early` uses it too |
| QA-1 — connection-attempt limit never exercised | **Resolved** | `test_silent_server` listens and never answers. Mutation removing `connect_timeout`: fails |
| QA-2 — dump fixture bypassed the real check; write branch untested | **Resolved** | Mutation removing the check in `tools.database.dump`: `test_write_schema` fails. Mutation removing the validator's own check: `test_failure[empty_result]` fails |
| C-5 — `PUBLIC` removed from `postgres` and `template1` | **Implemented** | Both servers show only `{postgres=CTc/postgres}` on both databases. With `PUBLIC` re-granted on the test server and the `REVOKE` removed, `test_maintenance` fails twice; with the real code the suite's own set-up call repairs it. Test server restored afterwards |
| C-1 to C-4 | No code change needed | Criteria now match what was built |

## Regressions looked for

- **Destructive-operation guard.** `test_validation` no longer connects to `postgres`
  (now refused); it misroutes the connection to another scratch database instead.
  Mutation removing the `name != c.database` comparison: `test_validation` fails. The
  replacement is a stronger test than the one it replaced.
- **Scratch databases after C-5.** Creating, migrating and dropping scratch databases
  still works without any privilege on `template1`. Zero scratch databases remained
  after every run.
- **Role catalogue.** Read on both servers: no role gained an attribute; the group role
  has no password and cannot log in; `test_app_migrator` alone holds `CREATEDB`.
- **Schema dump.** Still byte-identical to `db/schema.sql` through the new client path.

No new finding of Minor severity or above.

## Notes

- **CR-14 · Note — timing window.** `test_silent_server` asserts the fault arrives
  within 0.4 s of a 0.25 s limit. Stable here; a heavily loaded CI runner could exceed
  it. If it ever flakes, widen the upper bound — the lower bound is what proves the
  limit fired.
- **CR-15 · Note — CI path still unproven.** The hostname route, the from-empty set-up
  with the new `REVOKE`, and the CI-only `ALTER SYSTEM` branch have run only on this
  Mac and in Codex's throwaway container. AC-3 (under C-4) and AC-19 to AC-21 stay
  pending the first GitHub Actions run.
- **CR-16 · Note.** `test_setup_repairs_attributes` proves the repair for one attribute
  (`CREATEDB`). One `ALTER ROLE` statement sets them all, so this is adequate.

## Outstanding, not held against the implementation

- C-7 awaits the owner's approval.
- The QA and two focused verdicts were given by subagent reviewers at `d518116`. This
  delta checked their findings in the main session; whether it stands as their delta
  round is the owner's decision.
- Docker Desktop's default port binding is still the wildcard address (owner's setting).
