# TASK-002 — Focused: authentication and authorisation (database roles and privileges) review, round 1

| | |
|---|---|
| **Task ID** | [TASK-002](../tasks/TASK-002-database-roles-and-migration-pipeline.md) |
| **Review type** | Focused: authentication and authorisation (database roles and privileges) |
| **Round** | 1 (full) |
| **Reviewer** | code-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` |
| **Base commit** | `6b04d335a26252f3229fc1fb4737594600570fa3` |
| **Reviewed commit** | `d51811681705540e4ec45e15c6b5eca9335a668b` |
| **Verdict** | Approve with notes |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

The branch was checked out and did not move during the review. The only file that differs between `a3a6aee7854bfa2fc540d8a31cc7343a23d92840` (the last implementation commit) and the reviewed commit is the task file, so the implementation inspected is the same at both.

## Summary

I reviewed the database roles, privileges, credentials and settings, and the guard's identity checks, against ADR-0013 and Behaviour items 3, 4, 5 and 7 of the task. I read the code and tests, read the live catalogues of both servers, and probed logins from the Mac. The implementation does what the specification asks: three roles per server with the right attributes, a runtime role that owns nothing and holds two explicit grants, separate credentials, and passwords enforced on every connection from the Mac.

The most important thing for the owner is a gap in the specification, not the code: the runtime role can still connect to the server's `postgres` maintenance database and create temporary tables there (S-1). There are two Minor findings on the set-up command: its final "login check" does not test the password, and it does not correct an existing role whose attributes have drifted.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 2 |
| Note | 3 |

## Reviewed against

- Requirements: NFR-033 (in part); no `REQ` (foundations task). The task is `In Review`; its basis is Approved or Accepted as listed below.
- Specs: task specification, Behaviour items 3 (TA-1), 4, 5, 7 and 9, "Database changes", decision D-2, AC-4 to AC-7, AC-9, AC-11 to AC-13, AC-20; `docs/security.md` §3, §4, §12, §17 (SD-3), §18 (ST-4, ST-13, ST-15) — Approved 2026-12-13.
- ADRs: ADR-0013 (Accepted 2026-12-13); ADR-0004 arrangement items 2, 5 and 7; ADR-0005 rule 2.

## Test results

All run on the Mac at the reviewed commit, with the pinned uv first on `PATH`. `git status` was the same before and after: only the two untracked `reviews/TASK-002-code-review-r*.md` files, which I did not read.

| Check | Command or CI run | Result |
|---|---|---|
| Unit tests | `make unit` | Exit 0 — 8 Python passed, 1 frontend passed |
| Integration tests | `make integration` | Exit 0 — 142 passed in 20.12 s |
| Lint | `make lint` | Exit 0 — Ruff, format check, 4 import contracts kept, Compose check, Biome |
| Type check | `make typecheck` | Exit 0 — mypy strict, no issues in 28 files; `tsc` clean |
| Migration validation | `make validate` | Exit 0 |
| GitHub Actions | — | Not run: the branch is local only, no push authorised. No CI evidence exists for this commit |

Checks I made myself, all read-only (no credential value was printed):

| Check | Result |
|---|---|
| Role attributes, both servers (`pg_authid`, as `postgres` inside each container) | Dev: `app_migrator` and `app_runtime` are login roles with no superuser, createrole, replication, bypassrls or createdb. Test: `test_app_migrator` has createdb only; `test_app_runtime` has none; `app_runtime` is NOLOGIN with a NULL password. All login passwords are stored as SCRAM-SHA-256 verifiers. Dev has no `test_…` role; test has no `app_migrator` |
| Memberships | Dev: none beyond PostgreSQL's three built-in `pg_monitor` rows. Test: one more, `test_app_runtime` in `app_runtime`, inherit true, set false, admin false |
| Role settings | The three timeouts (5s, 10s, 15s) are on `app_runtime` (dev) and `test_app_runtime` (test) only; none on a migrator or on the test group role |
| Database and schema privileges | `restaurant_dev` and `restaurant_test`: owned by the migrator; ACL is owner plus `app_runtime=c`; no `PUBLIC` entry. `public` schema: `app_runtime=U`, no `PUBLIC` entry. `schema_migrations` is owned by the migrator with no grants. No default ACLs. The runtime role has no TEMP or CREATE on the database, no CREATE on `public`, and no right on `schema_migrations` |
| Password enforcement from the Mac (asyncpg to 127.0.0.1) | A wrong or absent password is refused with 28P01 for all six login roles on both ports |
| Cross-server credentials | Each development password tried against the matching test role, and the test runtime password against dev `app_runtime`, is refused with 28P01. The six stored values are distinct |
| Credential files | Both mode 600; both ignored by Git (`.gitignore` lines 2 and 3); only the two `.example` files are tracked |
| Host-authentication rules inside the containers | `trust` for the Unix socket and for 127.0.0.1 and ::1 inside the container; `scram-sha-256` for every other address — see FR-1 |
| Runtime role and the maintenance database | `app_runtime` and `test_app_runtime` can connect to database `postgres` and hold TEMP there — see S-1 |

## Requirement coverage

Only the criteria in this focus area.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-4 | ADR-0013 Option A, rules 6, 7 | Partly | `tools/database.py:80-131`; `tests/integration/test_privileges.py` `test_setup`, `test_database_acl`; my catalogue reads on both servers | The security intent is met on both servers. Two literal phrases cannot hold on PostgreSQL 18 — see S-2. That is a spec issue, declared by Codex |
| AC-5 | ADR-0013 rule 8; SD-3 | Yes | `tools/database.py:123-124`; `test_setup`; `pg_db_role_setting` on both servers | |
| AC-6 | ADR-0013 rule 5; ST-13 | Yes | `config/__init__.py:20-45`; `pyproject.toml` contract "Privileged settings stay outside the application"; `tests/integration/test_settings.py` `test_credentials`; `tests/integration/test_checks.py:147-149` | `read` takes values from the file only and never from the process environment, so surplus environment variables cannot reach the server settings |
| AC-7 | ST-15; `docs/security.md` §12 | Yes | `tools/settings.py:9-34`; `test_credentials`, `test_missing`, `test_no_tracked_passwords` | Exclusive create with mode 600; refuses if either file exists, including a symlink |
| AC-9 | ADR-0013 rule 1 | Yes | `db/migrations/20261215011852_public_schema_privileges.sql`; `tests/database.py:60-62`; `test_database_acl` (run and scratch databases) | |
| AC-11 | ST-4 | Yes | `tests/database.py:36-46` (guard), `:57`, `:69`, `:75`; `test_guard` | The guard compares host, port, `current_database()` and `session_user` on the connection that then sends the destructive statement |
| AC-12 | ST-13; ADR-0013 rules 1, 2 | Yes | `test_denied` (ten refusals, each followed by a permitted insert) | Grants go to `app_runtime`, never to a `test_…` role |
| AC-13 | ADR-0013 "Sources" | Yes | `test_identity_trigger` | |
| AC-20 (credentials part) | F-1; ST-15 | Not verified in CI | `.github/workflows/ci.yml`; `tools/settings.py:13-27`; `test_ci_credentials` | Structure read and local tests pass; no CI run exists |

## Findings

### FR-1 — The set-up command's login check never tests a password · Minor

- **Location:** `tools/database.py:131` (and the client at `tools/database.py:27-73`)
- **Reference:** Behaviour item 4 ("takes every password from the settings"); AC-3; ADR-0013 rule 5
- **What:** `setup` ends with `psql(db.runtime, "SELECT 1;")`, and the implementation notes report "logins checked". Every `psql` call runs inside the server container against `-h 127.0.0.1`. The image's host-authentication file trusts that address (I read `pg_hba_file_rules` on both servers: `host all all 127.0.0.1/32 trust`), so the password sent is never examined. Combined with the rule that an existing role keeps its password, this scenario passes silently: the owner deletes and regenerates the two credential files while the development volume is kept; `make roles` exits 0; the roles still hold the old passwords; the application and `make migrate` then fail from the Mac with 28P01.
- **Why it matters:** This is not a hole — connections from the Mac do require the password, which I confirmed. The cost is a check that reports success without having checked anything, and a confusing failure later, in a different command. A verification step should fail when the thing it verifies is wrong; one that cannot fail gives false confidence.
- **Suggested direction:** Either make the final check travel a path that demands the password (for example, the container's own non-loopback address, which falls under the `scram-sha-256` rule), or drop the claim and have the command say plainly that existing roles keep their passwords. If the owner wants regenerated files to take effect, that is a specification choice for the architect (re-setting passwords on each run changes the stored verifier, which touches "a second run changes nothing").

### FR-2 — Set-up does not correct or report an existing role with wrong attributes · Minor

- **Location:** `tools/database.py:107-117`
- **Reference:** Behaviour item 4, first bullet; AC-4; ADR-0013 Option A
- **What:** Role attributes are applied only in `CREATE ROLE`, and only when the name is absent. If a role already exists with different attributes — `app_runtime` given `CREATEDB` or `SUPERUSER` by hand during debugging, or `app_runtime` on the test server created as a login role — the command exits 0 and leaves it. On the test server the integration tests would catch this. On the development server nothing automated does: its role checks are the manual ones.
- **Why it matters:** The command is the one place that states what each role may be. A set-up step for a security control is more useful when it converges on the intended state, or refuses, than when it only fills in what is missing — especially on the server whose checks are manual.
- **Suggested direction:** After the create step, either re-assert the fixed attributes on every run (a no-op when they are already right, so "a second run changes nothing" still holds), or read the attributes back and exit non-zero if they differ from the fixed list.

### FR-3 — No automated test shows that a wrong or foreign password is refused · Note

- **Location:** `tests/integration/test_privileges.py`
- **Reference:** Behaviour item 3 (TA-1): "no development credential opens the test server"
- **What:** No test attempts a login with a wrong password or with a development value. `test_setup` does assert that the login roles have a password and that `app_runtime` on the test server has none, and AC-7 asserts the values are distinct, so the statement is covered indirectly. I confirmed it directly by hand (table above).
- **Why it matters:** No acceptance criterion requires this test, so it is not held against the task. A one-line negative login test from the Mac's side would guard against a future change to the image's authentication settings. For the QA reviewer and the architect to weigh.

### FR-4 — The in-container trust rule, for the owner's understanding · Note

- **Location:** the image's default `pg_hba.conf`; `compose.yaml`
- **Reference:** `docs/security.md` §3 ("What this does not protect"); ADR-0013 "Stated limit"
- **What:** Inside each container, any local connection is accepted as any role without a password, `postgres` included. Reaching it needs `docker exec`, which already means acting as the founder on the Mac — the limit ADR-0013 accepts. Connections through the published ports arrive from a non-loopback address and need the password.
- **Why it matters:** No action for Stage A. It should be recorded so that the hosting decision (Group 5) does not carry the image's default authentication file forward unexamined.

### FR-5 — Credential handling is careful · Note

- **Location:** `tools/database.py:41-73`, `:111-117`, `:134-158`; `config/__init__.py:8-18`
- **Reference:** Task constraint "No password is printed, logged, placed on a command line…"
- **What:** Passwords reach the container clients on standard input and dbmate through a one-variable environment, never as arguments. psql's `\password` sends a SCRAM verifier, not the clear text. Role creation and its password are one transaction, so a role is never left with no password. Error output is redacted for URLs and for raw and URL-encoded passwords. `Connection.password` is excluded from `repr`. Role and database names come from a fixed list in code.

## Review level and scope check

The task names this focus area; the level is right. Within this area I found no change the task does not account for, and no undeclared deviation. Codex's declared deviations in this area (issue 2 on AC-4's wording; credentials before server start) are accurate as described. The diff also touches database migrations, which the task names for its own focused review.

## Spec issues

- **S-1 — The runtime role holds privileges on databases the set-up command does not touch.** Behaviour item 4 removes `PUBLIC`'s privileges on "that database" only. PostgreSQL's defaults remain on the others: I confirmed that `app_runtime` (development) and `test_app_runtime` (test) can connect to database `postgres`, where `has_database_privilege(…, 'TEMP')` is true, and hold CONNECT on `template1`. ADR-0013 says the runtime role may do "only what `GRANT` statements give it", and AC-9 requires `CREATE TEMP TABLE` to be refused — it is, in the application database only. The code follows the task as written. The architect should decide whether the set-up command also revokes `PUBLIC`'s privileges on `postgres` (and CONNECT on `template1`), or record the exception. The exposure is small — those databases hold no application data — but the ADR's sentence is not literally true today. Codex's notes list this as open issue 4.
- **S-2 — AC-4's literal catalogue wording cannot be met on PostgreSQL 18.** "`pg_auth_members` holds exactly one granted membership" ignores the three built-in `pg_monitor` rows present before set-up. "No access-control entry in the database names a `test_…` role" conflicts with the required `REVOKE`/`GRANT`, which makes the owner's own entry explicit (`test_app_migrator=CTc/test_app_migrator`) and records it as grantor. I saw both on the live test server. Codex's request (issue 2) to scope the count to project memberships and to non-owner grantees is correct on the merits; the tests already assert exactly that.
- **S-3 — AC-3's order.** It lists "start the servers" before "create the credential files", but Behaviour item 1 requires Compose to stop without the `postgres` password. Credentials must come first, as `AGENTS.md` now says (Codex's issue 1).
- **S-4 — For the first slice: functions get `EXECUTE` for `PUBLIC` by default.** ADR-0013 rule 1 allows no blanket privileges. When a migration first creates a function (the status trigger of ADR-0012), PostgreSQL grants `EXECUTE` to `PUBLIC` unless the migration revokes it. Harmless for a trigger function, but the first-slice task should say what migrations do about it.

## Worth learning from

- **A group role to keep one set of migrations.** Migrations grant to `app_runtime` everywhere. On the test server that name is a role that cannot log in, and the real test login inherits from it with `SET FALSE` — it gets the group's privileges but cannot become the group. So the test and development logins keep different names, which the destructive-operation guard depends on, and no migration needs to know which server it is on.
- **Timeouts on the login role, not the group.** PostgreSQL applies `ALTER ROLE … SET` values only to the role that logs in; a member does not inherit them. The set-up command sets them on each runtime login, and the tests prove both halves. Note that these are defaults a session can change for itself — they bound honest mistakes, not hostile SQL.
- **Verifying a privilege by trying to break it.** `test_denied` attempts each forbidden statement as the runtime role and expects the database's own refusal, then shows a permitted insert still works. That is stronger evidence than reading a grant table, because it tests what PostgreSQL actually enforces.
