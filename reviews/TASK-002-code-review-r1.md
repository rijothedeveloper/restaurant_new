# TASK-002 — code review, round 1

| | |
|---|---|
| **Task** | TASK-002 — database, roles and migration pipeline |
| **Review type** | Code review (full), round 1 |
| **Reviewer** | Claude, main session, at the owner's instruction of 2026-12-14 ("Start in main session"). Not the `code-reviewer` subagent: the reviewer also wrote decisions D-1 and D-2 of the specification |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` (local only) |
| **Base commit** | `6b04d335a26252f3229fc1fb4737594600570fa3` (`main`) |
| **Reviewed commit** | `612f41044209507634992fc45a324926e2587bad`; implementation in `db77e968842386aa1361b45bccf0fe0388eb2bdf` (the later commit changes only the task file) |
| **Task status at review** | `In Progress` — reviewed at the owner's request before `In Review` |
| **Date** | 2026-12-14 |
| **Verdict** | **Changes Requested** — 2 Major, 5 Minor, 4 suggestions, 6 spec issues |

Not covered by this report, and still required by the task's level before `Reviewed`:
the QA review and the two focused reviews (database migration; database privileges).

## Checks run by the reviewer

On the owner's Mac, at the reviewed commit, with the pinned uv 0.13.15 on `PATH`.

| Command | Outcome |
|---|---|
| `make lint` | Exit 0 — Ruff, format check, 4 import contracts kept, Compose check, Biome |
| `make typecheck` | Exit 0 — mypy strict, no issues in 28 files; `tsc` clean |
| `make unit` | Exit 0 — 8 Python tests, 1 front-end test |
| `make validate` | Exit 0 |
| `make integration` | Exit 0 — 133 passed in 19 s. A first run with Homebrew's uv 0.13.9 on `PATH` failed 3 TASK-001 lock tests on the uv version check; that was the reviewer's shell, not the code |
| `make install`, `make build`, `make format`, `make servers`, `make roles`, `make migrate`, `make schema` | **Not run** by the reviewer |
| GitHub Actions | **Not run** — the branch is not pushed |

Also read directly, not through the project's tests:

- dbmate: the local binary reports 2.39.0 and its SHA-256 equals the pinned value; both
  pinned digests equal the digests GitHub publishes for release `v2.39.0`.
- Test server: `restaurant_test` is owned by `test_app_migrator`, access list
  `{test_app_migrator=CTc/…, app_runtime=c/…}`; no scratch database was left by the suite.
- Development server (read-only): `app_migrator` and `app_runtime` are not superusers and
  have no create-role, create-database, replication or row-security-bypass attribute;
  only `app_runtime` carries the three timeouts; no membership; `restaurant_dev` owned by
  `app_migrator` with `app_runtime` holding `CONNECT` only; schema `public` grants
  `USAGE` to `app_runtime` and nothing to `PUBLIC`; version `20261215011852`;
  `log_error_verbosity` is `terse`.
- `lsof`: ports 5432 and 5433 listen on `127.0.0.1` only.

**Mutations** (in a scratch clone, removed afterwards; each line is "change → result"):

| Change | Caught by |
|---|---|
| No `terminate()` after a failed rollback | `test_failed_rollback` |
| Exception context left in place | `test_commit_and_rollback`, `test_failed_rollback` |
| No rollback on error | `test_transactions` |
| Guard removed from the clean-up | `test_validation` |
| Guard removed before `CREATE DATABASE` | `test_validation` |
| Guard ignores the role / ignores the port | `test_guard` |
| Scratch database not stripped of `PUBLIC`'s rights | `test_database_acl` |
| Dump keeps owners | `test_dump`, `test_validation` |
| Lock timeout classed as defect | unit and integration |
| Pool wait unbounded | `test_pool_limit` |
| `test_app_` scan switched off | `test_failure` |
| **Guard removed before `DROP DATABASE`** | **Nothing** (CR-6) |
| **"Base migration changed" check removed** | **Nothing** (CR-6) |
| **Set-up skips the database `REVOKE`/`GRANT`** | **Nothing** (CR-2) |
| Set-up skips the role timeouts | Nothing locally, because the setting persists on the running server; `test_setup` would catch it on CI's fresh server |

The "guard before `CREATE`" mutation left two scratch databases on the test server; the
reviewer dropped them. The working tree and `HEAD` were unchanged at the end.

## Acceptance criteria

| AC | Result | Evidence and remarks |
|---|---|---|
| AC-1 | Verified | Compose check in `make lint`; `test_setup`; development server read directly |
| AC-2 | Verified | `test_unsafe_compose`, four fixtures; real file passes |
| AC-3 | Unverified by the reviewer; fails as worded | Not run from nothing (it would mean discarding the development volume). The stated order cannot work: Compose needs the credential file first. Spec issue S-1 |
| AC-4 | Verified by direct read on both servers; automated test incomplete | CR-2. Wording: spec issue S-2 |
| AC-5 | Verified | `test_setup`; development role settings read directly |
| AC-6 | Verified | `test_credentials` (settings); four import fixtures |
| AC-7 | Verified | `test_missing`, `test_no_tracked_passwords`, `test_credentials` |
| AC-8 | Verified | dbmate version and digests; `test_dump` |
| AC-9 | Verified | `test_database_acl`, run database and scratch database |
| AC-10 | Verified | `test_failure` (six cases), `test_validation`. The step is named; the reason is not shown (CR-7) |
| AC-11 | Verified | `test_guard`, `test_validation`; four guard mutations caught |
| AC-12 | Verified | `test_denied`, ten statements |
| AC-13 | Verified | `test_identity_trigger` |
| AC-14 | Verified, with two holes | CR-1, CR-4 |
| AC-15 | Verified | `test_timeouts`, `test_pool_limit`, `test_unreachable`. Idle timeout carries no code: spec issue S-3 |
| AC-16 | Verified | `test_seen_waiting`, `test_ten_sessions`, `test_commit_and_rollback` |
| AC-17 | Verified | `test_clean`, both roles |
| AC-18 | Verified | mypy strict with `asyncpg-stubs`; no `type: ignore`, no skipped import |
| AC-19 | Pending remote verification | Workflow text and its test only |
| AC-20 | Pending remote verification | `test_ci_credentials` and workflow mutations pass locally |
| AC-21 | Pending remote verification | Step names and commands match `AGENTS.md` |
| AC-22 | Pending manual verification | Codex recorded every check. Two expected results were not obtained: Docker Desktop's default binding is the wildcard address, and 13 IPv6 attempts timed out instead of being refused. The reviewer repeated only the listener check |

## Findings

### CR-1 — Any `OSError` raised inside a transaction becomes "database unavailable" · Major

- **Where:** `engine/transaction.py:28`; `engine/data_access/pool.py:9-14`, `:34-37`
- **Reference:** Behaviour item 8 (kinds); AC-14
- **What:** The helper catches `OSError` around the whole block so that pool and
  connection time-outs are covered (`TimeoutError` is a kind of `OSError`). The same
  net catches errors that are not the database's. Reproduced: raising
  `FileNotFoundError("menu.json")` or `TimeoutError("http call")` inside the block
  comes out as `DatabaseFault("unavailable")`, with the original erased by
  `raise … from None` and the context reset. `ValueError` passes through unchanged.
- **Why it matters:** *Unavailable* tells the adapter "try again later". A programming
  error then looks like an outage, and nothing of the real cause survives to be
  logged.
- **Failure scenario:** A first-slice command reads a file or awaits something with a
  time limit inside its transaction. A bug there shows the customer "temporarily
  unavailable" for ever, and the log holds a database fault with no code.
- **Direction:** Translate `OSError` only where the driver is being called — acquiring,
  starting, committing, rolling back, releasing. From the block itself translate
  driver exceptions (and at most `ConnectionError`), and let everything else leave
  unchanged after the rollback.
- **Regression test:** `FileNotFoundError` and `TimeoutError` raised in the block leave
  as themselves, and the row written before them is gone.

### CR-2 — AC-4 is not tested on the database the set-up command creates · Major

- **Where:** `tests/integration/test_privileges.py:61-83`; `tools/database.py:107-110`;
  `tests/database.py:60-62`
- **Reference:** AC-4 ("the database is owned by its migrator; `PUBLIC` holds no
  privilege on it"); Behaviour item 4
- **What:** `test_database_acl` checks ownership and the access list of the run
  database and of a scratch database. Both get them from the harness's own copy of the
  statements. No test reads the access list of `restaurant_test`, which is the only
  database the set-up command's statement acts on. Removing that statement left every
  test green.
- **Why it matters:** The command that prepares the development database could stop
  removing `PUBLIC`'s rights and the checks would not notice. The state is correct
  today — read directly on both servers.
- **Direction:** Add the server's own database as a third case of `test_database_acl`.
  On CI's fresh server this is a true regression test.

### CR-3 — An error caught inside the block ends in a silent rollback · Minor

- **Where:** `engine/transaction.py:24-25`
- **Reference:** NFR-012 (in part); Behaviour item 8. See spec issue S-5
- **What:** PostgreSQL answers `COMMIT` on a failed transaction with `ROLLBACK` and no
  error. Reproduced: insert a row, catch a duplicate-key error inside the block, leave
  the block normally — no exception, and zero rows afterwards.
- **Why it matters:** The specification does not cover this, so the code is not at
  fault; but the first order command that catches a duplicate to handle a repeated
  submission would report success for an order that was not stored.
- **Direction:** Have the helper confirm that the commit committed, and raise a
  *defect* fault otherwise.
- **Regression test:** the scenario above must raise and leave no row.

### CR-4 — The translation can itself fail, and then the driver's text escapes · Minor

- **Where:** `engine/data_access/pool.py:19-20`; `engine/transaction.py:28-29`
- **Reference:** AC-14 ("the marker appears nowhere … any chained exception")
- **What:** `fault()` calls `code.startswith` without allowing for a missing code.
  `asyncpg.PostgresError("text")` has none; `fault()` raises `AttributeError`, which
  leaves the helper with the driver error, message included, as its context.
  Reproduced. Server errors always carry a code, so this needs a client-made error.
- **Direction:** Treat a missing code as *defect*, and make the translation step unable
  to raise.
- **Regression test:** a code-less driver error raised in the block leaves as a
  *defect* fault with no context.

### CR-5 — A closed connection is recognised by a word in the driver's message · Minor

- **Where:** `engine/data_access/pool.py:34-36`
- **What:** `"closed" in str(error)` decides between *unavailable* and *defect*. A
  reworded message in a driver upgrade changes the answer silently; only the
  idle-timeout test would notice.
- **Direction:** Decide from the connection's state (`is_closed()`), which the helper
  has in hand.

### CR-6 — Two safety checks have no test · Minor

- **Where:** `tests/database.py:67`; `tests/migrations.py:62-67`
- **What:** Removing the guard before `DROP DATABASE`, or the "base migration changed"
  check, fails nothing. The second enforces "a migration that has reached `main` is
  never edited" (`docs/data-model.md` §9.1).
- **Direction:** One fixture each.

### CR-7 — A failed tool says which, never why · Minor

- **Where:** `tools/database.py:51-52`, `:135-136`
- **What:** `psql`, `pg_dump` and dbmate output is discarded; the error is "dbmate
  failed on restaurant_dev". Passwords travel by standard input and the environment,
  so the discarded text is the SQL error, not a secret.
- **Direction:** Show the tool's error text, after confirming dbmate does not echo its
  connection address.

### Suggestions

- **CR-8** `compose.yaml` has no project name, so Compose derives it from the folder.
  A second checkout cannot reach the running servers (met during this review). Add a
  top-level `name:`.
- **CR-9** "Too many connections" (53300) is classed *defect*; it is closer to
  *unavailable*. Decide when a command first meets it.
- **CR-10** `tools/dbmate.py:23` raises a bare `KeyError` on any platform other than
  macOS arm64 or Linux amd64.
- **CR-11** `config.read` accepts any path and names, so engine or web code could read
  `.env.tools` without importing a forbidden module. The import contract cannot see
  that; a private reader would close it.

## Spec issues — for the specification's owner, not held against the code

- **S-1 (Codex's question 1).** AC-3 lists "start the servers" before "create the
  credential files"; Behaviour item 1 makes Compose stop without the password.
  Credentials first is right.
- **S-2 (question 2).** AC-4's "exactly one granted membership" ignores PostgreSQL 18's
  three built-in `pg_monitor` memberships, and "no access-control entry names a
  `test_…` role" ignores the owner's own entry. The implementation's reading — project
  memberships only; `app_runtime` the only non-owner grantee — matches TA-1's intent.
- **S-3 (question 3).** An idle-in-transaction timeout closes the connection; the
  driver reports it without a code. The error table should allow an absent code.
- **S-4 (new).** The runtime role can connect to the server's `postgres` database and
  create a temporary table there (reproduced on the test server), because Behaviour
  item 4 strips `PUBLIC` only on the application database. Whether ADR-0013's "only
  what `GRANT` statements give it" should reach the maintenance databases is a
  question for the security design.
- **S-5 (new).** The specification says nothing about a failed transaction that is
  then committed (CR-3).
- **S-6 (owner).** Docker Desktop publishes to every address by default on this Mac;
  the setting is the owner's. The 13 timed-out IPv6 attempts are not a refusal.

## Scope and architecture

No table, command, HTTP code or deployment was added. New dependency: `asyncpg-stubs`
(D-1), development only. New tool: dbmate, fetched from the publisher's release and
checked against a pinned digest. The workflow gains one service and four steps, as D-2
and AC-19 to AC-21 allow; permissions and triggers are unchanged. No undeclared
deviation found.

## Worth learning from

- **Catch narrowly.** A wide `except` placed where it is convenient also catches what
  it was never meant for (CR-1). Put the net around the call that can fail.
- **`COMMIT` can mean rollback.** After any error PostgreSQL discards the transaction
  and accepts `COMMIT` without complaint (CR-3). Check the outcome, not the absence of
  an exception.
- **A test proves only the path it walks.** Two copies of one statement, one tested
  (CR-2). Removing a line and watching what fails found it in seconds.
- **Passwords off the command line.** Standard input for the container clients, an
  environment variable for dbmate, and `psql`'s `\password` so the server receives a
  verifier, not the clear text. Worth keeping as the house pattern.
