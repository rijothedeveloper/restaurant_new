# TASK-002 — QA review, round 1

| | |
|---|---|
| **Task ID** | [TASK-002](../tasks/TASK-002-database-roles-and-migration-pipeline.md) |
| **Review type** | QA |
| **Round** | 1 (full) |
| **Reviewer** | qa-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` |
| **Base commit** | `6b04d335a26252f3229fc1fb4737594600570fa3` |
| **Reviewed commit** | `d51811681705540e4ec45e15c6b5eca9335a668b` |
| **Verdict** | Approve with notes |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

The branch did not move during the review. The task is `In Review`; the documents it cites are `Approved` and ADR-0004, ADR-0005 and ADR-0013 are `Accepted`.

## Summary

I derived the expected cases from the 22 acceptance criteria, read every test, ran every check twice where timing matters, and probed the Compose check, both servers' catalogues and the engine's transaction helper beyond the written tests. Every check passes locally, the tests assert real behaviour against real PostgreSQL, and no probe found a defect. There are two Minor test gaps and no Blocker or Major finding.

The owner should know three things that this verdict does not settle:

- **No GitHub Actions run exists for this commit.** AC-19 to AC-21 are verified only by the workflow-structure test, not by a run (QA-3).
- **Four spec issues are open.** Three criteria cannot be met as literally written (AC-3's order, AC-4's catalogue wording, the error code for an idle timeout). The workflow's ready-to-merge rule 6 keeps the task from `Reviewed` until they are resolved.
- **Docker Desktop's default port binding is still the wildcard address.** The setting is the owner's to change (QA-7).

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 2 |
| Note | 5 |

## Reviewed against

- Requirements: NFR-012 (in part), NFR-033 (in part) — `docs/requirements.md`, Approved. The task implements no `REQ`.
- Specs: `docs/architecture.md` §2, §8.1–§8.5; `docs/data-model.md` §6.11, §6.12, §9.1, §9.2, §9.5, §9.6, §10.4; `docs/security.md` §3, §4, §10, §12, §17, §18 (ST-3, ST-4, ST-13, ST-14, ST-15) — all Approved.
- ADRs: ADR-0004, ADR-0005, ADR-0013 — Accepted.
- The task's own specification, including TA-1 and decisions D-1 and D-2.

## Test results

All run by me at `d51811681705540e4ec45e15c6b5eca9335a668b` on the owner's Mac, with the pinned uv 0.13.15 first on `PATH` and both Compose servers already running (Docker Engine 29.8.1).

| Check | Command or CI run | Result |
|---|---|---|
| Unit tests | `make unit` | Exit 0 — 8 Python passed, 1 frontend passed |
| Integration tests | `make integration` | Exit 0 — 142 passed in 19.90 s; second run 142 passed in 19.71 s; none skipped or xfailed; no flakiness seen |
| Lint | `make lint` | Exit 0 — Ruff, format check, 4 import contracts kept, Compose check, Biome |
| Type check | `make typecheck` | Exit 0 — strict mypy clean on 28 files; `tsc` clean |
| Migration validation | `make validate` | Exit 0. Also exit 0 with `TEST_CONTAINER=<test container id> MIGRATION_BASE=HEAD` (the CI client path, and a base that has a migration). Exit 2 with a non-existent base ref, as it should |
| Build | `make build` | Exit 0 |
| Role set-up, repeated | `TEST_CONTAINER=<id> make roles_test` | Exit 0, catalogue unchanged |
| GitHub Actions | — | **Not run.** No push is authorised; no CI evidence exists for this commit |

Not run, because they write files or change local state: `make install`, `make credentials`, `make servers`, `make roles`/`make roles_dev`, `make migrate`, `make schema`, `make format`. Formatting is covered by the format check inside `make lint`. I exercised the schema write path against a scratch copy instead (see QA-2).

What my probes touched:

- **Test server (5433):** scratch databases created and dropped behind the project's own guard. The server held only `postgres`, `restaurant_test`, `template0` and `template1` afterwards.
- **Development server (5432):** read-only catalogue queries and one `pg_dump` only.
- **Working tree:** `git status` showed no tracked file changed. Untracked `reviews/TASK-002-*` files from other reviewers appeared during the review; I did not read them.

Existing tests were not weakened. The diff to TASK-001's tests is confined to what D-2 allows, the fourth import contract, and the `DatabaseFault` export.

## Requirement coverage

Tests are under `tests/integration/` unless marked.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | ADR-0004; security §3, L-3 | Yes | `compose.yaml`; `tools/compose.py:9-66` in `make lint`; `test_privileges.py:37-39` | Probed 10 unsafe variants of the Compose file; all refused. Read `terse` and PostgreSQL 18.7 on both servers myself; the three log settings are at their defaults |
| AC-2 | ADR-0004 item 2; NFR-033.1 | Yes | `test_checks.py:252-267`; real file passes in `test_template_string` | Fixtures mutate the dev service only; my probes confirmed the test service is checked too |
| AC-3 | architecture §8.5 | Partly — spec issue | `AGENTS.md` Commands table; `test_workflow.py:124-151` | Stated order is impossible (QA-S1). Both databases are at version 20261215011852. I did not rebuild from nothing, which would destroy the development volume |
| AC-4 | ADR-0013 | Partly — spec issue | `test_privileges.py:14-46`, `:61-87`; `tools/database.py:80-131` | Every substantive point is asserted and I confirmed each from the catalogue. Two literal phrases cannot hold on PostgreSQL 18 (QA-S2). Development half is Mac-only by the task; I read it myself: no `test_` role, no project membership, dump equals `db/schema.sql` |
| AC-5 | ADR-0013 rule 8; SD-3 | Yes | `test_privileges.py:47-58` | Fresh sessions on both servers: runtime 5s/10s/15s, migrators 0/0/0 |
| AC-6 | ADR-0013 rule 5; ST-13 | Yes | `test_settings.py:34-62`; `test_checks.py:145-157` | Four failing import fixtures, each naming the broken contract |
| AC-7 | ST-15; security §12 | Yes | `test_settings.py:34-62`, `:65-90`, `:93-102` | Missing-variable message is compared exactly, so it can hold no value. Both files are mode 600 and ignored; six distinct passwords |
| AC-8 | ADR-0005 rule 5; ADR-0004 item 6 | Yes | `tools/database.py:134-166`; `test_privileges.py:176-182`; `test_migrations.py:86-89` | No test would fail directly if `--no-dump-schema` were dropped; covered only indirectly |
| AC-9 | ADR-0013 rule 1 | Yes | `test_privileges.py:88-100` | Run database and a scratch database |
| AC-10 | Workflow; data model §9.2 | Yes | `tests/migrations.py:30-69`; `test_migrations.py:22-98` | Seven failing fixtures, each naming its step, each proving no database is left. See QA-2 and QA-5 |
| AC-11 | ST-4; data model §9.5 | Yes | `tests/database.py:35-45`; `test_privileges.py:159-173`; `test_migrations.py:90-122` | Three refusals with the reason named, two acceptances, and clean-up, creation, drop and validation each shown refused |
| AC-12 | ST-13; ADR-0013 rules 1, 2 | Yes | `test_privileges.py:103-128`, `:155-156` | Ten statements each refused with 42501; the permitted `INSERT` succeeds |
| AC-13 | ADR-0013 Sources; security §4 | Yes | `test_privileges.py:131-156` | |
| AC-14 | architecture §8.2; L-2; NFR-012 | Yes | `tests/unit/test_fault.py`; `test_transactions.py:37-62`, `:100-116`, `:225-301` | Probed with real rows carrying a marker: unique, check, deferred foreign key at commit, wrong parameter type, deadlock, cancellation. No marker in fields, text or chain. See QA-4 |
| AC-15 | ST-14; security §17; NFR-012 | Yes | `test_transactions.py:65-97`, `:119-147` | Idle timeout carries no SQLSTATE (QA-S3). See QA-1 |
| AC-16 | data model §6.12, §9.6; architecture §8.4 | Yes | `conftest.py:17-20`; `test_transactions.py:37-45`, `:150-194` | Ten distinct backends held together by a barrier. I read all three engine modules: no hook, flag or sleep |
| AC-17 | data model §9.6 points 3, 4 | Yes | `tests/database.py:71-90`; `test_transactions.py:197-222` | The foreign key runs one way, not both; it still proves a single statement (QA-6) |
| AC-18 | architecture §8.5 | Yes | `pyproject.toml`; `make typecheck` | No `type: ignore`, `ignore_missing_imports` or `follow_imports` anywhere; stubs are a development dependency only |
| AC-19 | F-1 | Not verified — no CI run | `.github/workflows/ci.yml:21-27`; `test_workflow.py:79-85` | Structure verified; image equality with Compose is asserted |
| AC-20 | F-1; ST-15 | Not verified — no CI run | `test_workflow.py:39-45`, `:202-219`; `test_settings.py:105-121` | D-2 implemented as written, with a mutation for each still-refused case |
| AC-21 | F-1; workflow | Not verified — no CI run | `test_workflow.py:92-151` | Step list and commands are tied to `AGENTS.md`; no other job, trigger or permission |
| AC-22 | ST-3; ADR-0004; NFR-033.1 | Yes, with one outstanding owner action | Implementation notes, manual checks; `AGENTS.md` "Checks not run in CI" | I re-ran `lsof`: both listeners on `127.0.0.1` only. The Mac's non-loopback IPv4 address refused both ports. See QA-7 |

## Findings

### QA-1 — The connection-attempt limit is never exercised · Minor

- **Location:** `tests/integration/test_transactions.py:132-147`; `engine/data_access/pool.py:84`
- **Reference:** AC-15; Behaviour item 8 ("A connection attempt … has its own limit and ends as *unavailable*")
- **What:** `test_unreachable` connects to a port that refuses at once, so `connect_timeout` never fires. The test would still pass if the limit were not handed to the driver at all. I probed the missing case with a socket that listens but never answers: the fault was `unavailable` after 0.30 s with a 0.3 s limit, so the behaviour is correct today.
- **Why it matters:** a database that accepts the connection and then goes silent is the realistic failure, and without the limit a customer's order request would hang instead of failing cleanly. A test that cannot fail when the limit is removed does not protect it.
- **Suggested direction:** add a case that connects to a listening, silent local socket and asserts `unavailable` within the configured limit.

### QA-2 — The "dump produces nothing" fixture replaces the dump step, and the schema write command is untested · Minor

- **Location:** `tests/integration/test_migrations.py:69-70`; `tools/database.py:160-166`; `tests/migrations.py:48-50`
- **Reference:** AC-10 ("a dump step that produces nothing"); AC-8; Behaviour item 6
- **What:** the `dump` case swaps `migrations.dump` for a function returning nothing. That tests the duplicate check in `validate`, not the real check in `tools.database.dump`, which could be deleted with every test still passing. Separately, the `write=True` branch behind `make schema` has no test. I ran it against a scratch copy holding a stale schema file and it reproduced the committed file byte for byte, so it works today.
- **Why it matters:** `db/schema.sql` is what migration validation compares against. A dump step that silently wrote an empty or wrong file would make that comparison meaningless.
- **Suggested direction:** make the real client return empty output in the fixture rather than replacing the dump function, and add a test of the write branch against a temporary root.

### QA-3 — No CI run exists for the reviewed commit · Note

- **Location:** `.github/workflows/ci.yml`; `tools/database.py:93-101`
- **Reference:** AC-19, AC-20, AC-21; the task's definition of done
- **What:** these three criteria are verified by structure only. One branch exists solely for CI and has run nowhere I can see: the `ALTER SYSTEM SET log_error_verbosity` and reload, which fires only when the service container is not already `terse`. Locally the server is always `terse`, so it is skipped.
- **Why it matters:** the task's definition of done asks for the Actions run of the reviewed commit once pushing is authorised. Until then, "integration tests run against a PostgreSQL 18 service container" is a claim about a file, not an observed run.
- **Suggested direction:** after the owner authorises the push, record the run for the reviewed commit and confirm that `test_setup`'s `terse` assertion passed in it.

### QA-4 — The driver's error stays reachable through the fault's traceback frames · Note

- **Location:** `engine/transaction.py:27-46`
- **Reference:** AC-14; `docs/security.md` L-2
- **What:** AC-14 is met: fields, text, `__cause__` and `__context__` are clean. But walking `fault.__traceback__` after a real unique violation finds the original `UniqueViolationError`, with the refused row in its detail, as the local `value` in contextlib's `__aexit__` frame. The same held for a check violation and a wrong-type parameter.
- **Why it matters:** ordinary logging does not print frame locals, but error reporters that capture them would record the row. Later that row could be an allergy statement.
- **Suggested direction:** keep this in view when TASK-003 specifies the application log: never capture frame locals for a `DatabaseFault`, or raise the fault from a frame that no longer holds the driver error.

### QA-5 — The git-based "previous version" path is not exercised by the suite · Note

- **Location:** `tests/migrations.py:14-27`; `tests/integration/test_migrations.py:48-64`
- **Reference:** AC-10, step (2)
- **What:** the two upgrade fixtures replace `previous()`, and `main` has no migrations yet, so the real code that reads base migrations from Git runs only against an empty base. I ran `MIGRATION_BASE=HEAD make validate`, which does read a migration from Git, and it passed.
- **Why it matters:** from the next task on, this path is what proves a new migration applies to the schema already on `main`.
- **Suggested direction:** no action now; the first task that adds a second migration should confirm the path with a real base.

### QA-6 — Smaller test observations · Note

- **AC-17:** `test_clean` uses a one-way foreign key rather than two tables that "refer to one another". PostgreSQL refuses to truncate a referenced table on its own, so the test still proves one statement.
- **AC-16:** the engine search looks for `sleep(`, `test_` and `pytest`. It would not catch an environment-variable flag. A text search cannot prove absence; I read the three modules and found none.
- **AC-1:** the privileged, bind-mount, extra-service and extra-setting branches of the Compose check have no failing fixtures. All behaved correctly under my probes.

### QA-7 — Outstanding items from the manual checks · Note

- **Reference:** AC-22; ST-3; NFR-033.1
- **What:** Docker Desktop's default binding for a port published without an address is still the wildcard (`*`). The task treats this as outstanding and the owner's to change. The project's own ports are bound explicitly and I confirmed they listen on `127.0.0.1` only. Codex records thirteen IPv6 addresses per port as timed out rather than refused; I did not repeat the IPv6 attempts.
- **Why it matters:** any future container published without an explicit address would be reachable from the network, which NFR-033 forbids.
- **Suggested direction:** the owner changes the setting (Settings → Resources → Network, per Codex's VO-10 record) and the unqualified-publish check is repeated and recorded.

## Review level and scope check

Standard with two focused reviews (database migration; authorisation) is right for this diff. It also changes CI, which AC-19 to AC-21 require, and nothing touches payments or customer-facing AI. I found no change outside the task's scope. The declared deviations match the three spec issues below; I found no undeclared deviation. No file under `docs/` changed on the branch.

## Spec issues

For the architect; none is held against the implementation. Codex raised QA-S1 to QA-S4 in its notes and I confirmed each.

- **QA-S1 — AC-3's order contradicts Behaviour item 1.** AC-3 lists starting the servers before creating the credential files, but Compose must stop when the `postgres` password is missing. `docker compose --env-file /dev/null config -q` exits 1 naming both variables. Credentials have to come first, as `AGENTS.md` now says.
- **QA-S2 — two phrases in AC-4 and TA-1 cannot hold on PostgreSQL 18.**
  - "`pg_auth_members` holds exactly one granted membership": the server ships three built-in `pg_monitor` memberships. The project's one membership is exactly as specified.
  - "No access-control entry in the database names a `test_…` role": the required `REVOKE`/`GRANT` leaves the owner's own entry, `{test_app_migrator=CTc/test_app_migrator,app_runtime=c/test_app_migrator}`. The only non-owner grantee is `app_runtime`, and the dump names no `test_` role.
  - The criterion should be scoped to project memberships and non-owner grantees.
- **QA-S3 — the error table promises an error code for an idle-transaction timeout.** The server closes the session and asyncpg 0.32.0 then reports a closed connection with no SQLSTATE. The fault is `unavailable` with `sqlstate` `None`. AC-15 does not ask for the code; the error-handling table does.
- **QA-S4 — the maintenance database is outside item 4.** As `app_runtime`, `has_database_privilege('postgres','CONNECT')` is true on both servers, because that database keeps PostgreSQL's default `PUBLIC` privileges. Item 4 covers only the application database, so this is not a deviation, but it sits uneasily with ADR-0013's "only what `GRANT` statements give it". The security design should decide.
- **QA-S5 — AC-3 names no verification method.** It is absent from "Required tests" and from the manual-check table. Proving it from nothing means removing the development volume, which the task forbids elsewhere. The task should say whether CI's from-empty run of the test half, plus a recorded local run, is the intended evidence.

## Worth learning from

- **A guard checked on the connection that does the damage.** `scratch` and `clean` call the guard on the connection that then runs `CREATE DATABASE`, `DROP DATABASE` or `TRUNCATE`. `test_drop_guard` proves a refused guard really leaves the database standing. Checking a setting is easy; proving the check and the damage share one connection is what makes it worth having.
- **Failure fixtures that check the aftermath.** Every failing migration fixture compares the server's database list before and after. A test that only checked the error message would miss a leaked scratch database.
- **Reading the commit's answer.** PostgreSQL answers `COMMIT` with `ROLLBACK` when an earlier statement error was swallowed. The helper reads the command tag and `test_aborted_commit` proves nothing was written. For orders, that is the difference between "confirmed" and silently lost.
- **Tests that force timing from outside.** The lock-wait demonstration watches `pg_stat_activity` for the engine's session rather than sleeping and hoping. That is why the suite passed twice in a row at about 20 seconds with no flakiness.
- **A green run is not the same as a tested limit.** QA-1 and QA-2 are both cases where the code is right and the test passes, yet the test would also pass with the behaviour removed. Asking "would this fail if I deleted the feature?" is how such gaps are found.

Probe scripts, kept outside the repository:

- /private/tmp/claude-501/s/098181174388/scratchpad/probe_db.py
- /private/tmp/claude-501/s/098181174388/scratchpad/probe_engine.py
- /private/tmp/claude-501/s/098181174388/scratchpad/probe_misc.py
