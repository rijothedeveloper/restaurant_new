# TASK-002: Run PostgreSQL 18 with its three roles, the migration pipeline, the engine's database layer and the real-database test harness

| Field | Value | Set by |
|---|---|---|
| **Status** | Reviewed (2026-12-15; confirmed 2026-12-18 after the merge — `reviews/TASK-002-code-review-r4.md`) | Claude: Draft, Ready, Changes Requested, Reviewed · Codex: In Progress, In Review, Done |
| **Slice** | A0 — Foundations | Claude |
| **Requirements** | No `REQ` — foundations work implements no functional requirement (`tasks/PLAN-A0-foundations.md` section 4). NFR-012 (in part: a failed transaction leaves nothing behind), NFR-033 (in part: the database is reachable from the Mac only). Every other criterion traces to ADR-0004, ADR-0005, ADR-0013, the workflow's automated quality checks, an approved document section, or the owner's decision F-1 of 2026-12-14 | Claude |
| **Architecture documents** | docs/architecture.md §2, §8.1 (rules 1–4), §8.2 (items 1, 5, 6), §8.3 (process-to-role map; secrets), §8.4, §8.5; docs/data-model.md §6.11, §6.12, §9.1, §9.2, §9.5, §9.6, §10.4 (D-3), §10.5; docs/security.md §3, §4, §10 (L-2, L-3), §12, §17, §18 (ST-3, ST-4, ST-13, ST-14, ST-15); ADR-0004, ADR-0005, ADR-0013 | Claude |
| **Depends on** | TASK-001. **Also: Docker Desktop installed and its terms accepted by the owner** (architecture AS-8) — the owner's own action; satisfied: Docker 29.8.1 answered on the owner's Mac on 2026-12-14 | Claude |
| **Review level** | Standard | Claude |
| **Focused review** | Database migration; Authentication (authorisation — database privileges) | Claude |
| **Created** | 2026-12-14 | Claude |
| **Ready on** | 2026-12-14 — at the owner's instruction, after TASK-001's run evidence was verified. Codex records `Done` on TASK-001 before starting this task | Claude |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` | Codex |
| **Reviewed commit** | `7a7b744b15ed2605e6dbcf57d183d586fd374f5a` (last implementation commit `89c0e2738db931adac50c8dcbab36becedcf8d4b`) | Claude |
| **Merge commit** | `3f1c6211e9f01e08827e413498f576da119afae2` ([PR #4](https://github.com/rijothedeveloper/restaurant_new/pull/4), 2026-12-15) | Codex |

_The header is shared: each system updates the fields in its "Set by" column. Below it,
the specification belongs to Claude and the implementation notes belong to Codex._

**Recommended reasoning effort for Codex:** High — this task fixes who may do what to the database, which credential reaches which process, and the guard that keeps a test run from emptying development data. A mistake here is silent until it destroys something.

## Objective

A database that can be created from nothing with four commands, in which the application's role can do only what it is granted, schema changes are proven before they are trusted, and tests run against real PostgreSQL with real commits — so that the first slice's integrity and concurrency tests have ground to stand on.

## Context

TASK-001 delivered the skeleton and the checks. This task adds the database and everything between it and the engine's future commands. It builds on three accepted decisions:

- **ADR-0004** — PostgreSQL 18 in Docker Compose, the database only, as two servers: *development*, whose data is kept, and *test*, whose data is thrown away; each published on the loopback address only.
- **ADR-0013** — three roles on each server: `postgres` for set-up, a migrator that owns the schema, and a runtime role that owns nothing and holds explicit grants only.
- **ADR-0005** — native SQL through asyncpg, plain-SQL migrations applied by dbmate, the resulting schema committed as a file.

No ordering table is created here: the data model's tables arrive with the slice that first writes them (`docs/data-model.md` §9.1). What this task must prove is the machinery — roles, privileges, timeouts, migrations, the guard, the harness — on a database that is otherwise empty.

**Blocked on the owner.** Nothing in this task can run on the Mac until the owner has installed Docker Desktop and accepted its terms. Codex does not install it, does not accept terms, and does not substitute another runtime. If it is absent when work starts, set the task `Blocked` with that reason.

## Implementation scope

- The Compose file with the two servers, and a static check of it in the lint command.
- A command that creates the two local credential files with generated values; the three settings objects.
- The repeatable role set-up command.
- dbmate at a pinned version; the first migration; the schema dump; the commands that apply and validate migrations.
- The destructive-operation guard.
- The engine's database layer: its connection pool, its one transaction helper, its fault type and the translation of driver errors into it.
- The test harness for real-PostgreSQL tests, and the tests ST-4, ST-13, ST-14 and ST-15.
- The additions to the GitHub Actions workflow named in AC-19 to AC-21.

## Out of scope

- Every table of `docs/data-model.md` section 4, the loader, the reference menu and the fixture restaurants — first slice. Consequently: the migration check's "previous version" database is not yet loaded with fixture restaurants and orders, and the integrity check is not yet run after it (`docs/data-model.md` §9.2); the harness's between-test reload through the loader does not exist yet. Each is added by the first-slice task that brings the loader. This task must leave an obvious place for them, and must say so in its implementation notes.
- The reset and a participant's deletion — with their commands.
- Any engine command, any HTTP code, the server's start command, the application log — TASK-003. The fault type is built here because ST-14 needs it; turning a fault into an HTTP reply is TASK-003's.
- A secret scanner or dependency audit — tier T2 (`docs/security.md` §8, §12).
- Installing Docker Desktop or changing its settings — the owner's.

## Specification

### Behaviour

**1. The two servers** (ADR-0004, "The proposed arrangement", items 1 to 5 and 7; `docs/security.md` §3). One Compose file:

| | Development | Test |
|---|---|---|
| Published as | `127.0.0.1:5432:5432` | `127.0.0.1:5433:5432` |
| Storage | A named volume mounted at `/var/lib/postgresql` | Thrown away with the container (the mechanism is fixed here — ADR-0004 did not verify `tmpfs`) |
| Database | `restaurant_dev` | `restaurant_test`; every scratch database is named `restaurant_test_…` — the **test prefix** |

Both use the official `postgres` image at one PostgreSQL 18 release, pinned by tag **and** digest; both run with `log_error_verbosity = terse` (data model DM-18, rule D-3); neither sets `log_statement`, `log_min_duration_statement` or `log_parameter_max_length_on_error`. Image defaults otherwise: not privileged, no host network, the Docker socket not mounted, no folder of the Mac mounted. The `postgres` password comes from the tools file, written so that Compose stops if it is missing. The image's first-start scripts create no role, no database object and no schema. No project command ever passes `-v` to `docker compose down`.

**2. The static check of the Compose file** (ADR-0004, NFR-033 table, first row). Part of the lint command, on every run: it fails if any published port lacks the address `127.0.0.1`, in the short or the long syntax, or if `network_mode: host` appears.

**3. Roles** (ADR-0013). A role's name is what the guard of item 7 tells the servers apart by, and what a migration's `GRANT` names — and one set of migration files must apply unchanged to both servers and to every scratch database.

| Server | Logs in as | Notes |
|---|---|---|
| Development | `postgres`; `app_migrator`; `app_runtime` | As ADR-0013's table |
| Test | `postgres`; `test_app_migrator`; `test_app_runtime` | The test names the guard recognises. `test_app_migrator` alone may create databases |

**TA-1 — accepted by the owner on 2026-12-14 and verified by `security-architect` in a focused review the same day (Q-031), with the exact wording below.** ADR-0013 rule 1 puts each grant "in the migration that creates each table", and rule 7 gives the test server "the same three roles under test names", but no approved document says how one migration file names a grantee that is called differently on the two servers. Specified here: migrations grant to `app_runtime`. On the test server `app_runtime` also exists, as a role that **cannot log in** (`NOLOGIN`, no password, no other attribute, owning nothing). `test_app_runtime` is its member by exactly `GRANT app_runtime TO test_app_runtime WITH INHERIT TRUE, SET FALSE, ADMIN FALSE`. That is the only membership granted on either server: `test_app_runtime` is a member of no migrator role and `test_app_migrator` of none. The test server has no `app_migrator`. `test_app_migrator` itself owns the test database, every scratch database and everything the migrations create. No privilege is granted directly to a `test_…` role, and no migration names a migrator or a `test_…` role. No schema object — a default, a trigger — compares against a role-name literal, because `current_user` differs between the two servers. The development server has no `test_…` role, and no development credential opens the test server. If Codex finds this does not work as described on PostgreSQL 18, that is a spec issue — not a reason to give both servers the same login names, which would defeat the guard's credentials check.

**4. The role set-up command** (ADR-0013 rules 5 to 8; architecture §8.5). One command, run as `postgres`, for one named server or both. It is **repeatable**: a second run changes nothing and reports no error; it never drops a role, a database or data. It:

- creates the roles of item 3 — the migrator and runtime roles are not superusers, cannot create roles, and have no replication or row-security bypass; the runtime roles cannot create databases;
- creates the server's database, owned by its migrator login role;
- removes from `PUBLIC` every privilege on that database and grants `CONNECT` only to `app_runtime` — on the test server the non-login role — so that `app_runtime` has "only what `GRANT` statements give it" (ADR-0013) — including no right to create temporary tables;
- removes from `PUBLIC` every privilege on the server's `postgres` and `template1` databases and grants nothing on them to any project role, so that no project role can connect to a maintenance database (change C-5; ADR-0013, "only what `GRANT` statements give it");
- sets the three timeouts of `docs/security.md` SD-3 on the runtime login roles and on no other role: `lock_timeout` 5 s, `statement_timeout` 10 s, `idle_in_transaction_session_timeout` 15 s — provisional values, read from settings;
- takes every password from the settings of item 5 and prints none;
- has its role list per server fixed in code: it never creates a `test_…` role on the development server, nor a login named `app_…` on the test server (`docs/data-model.md` §9.5: "The development server has no test role").

**5. Credentials and settings** (ADR-0013 rule 5; `docs/security.md` §12; architecture §8.3, AS-9).

- The application's file, `.env`, holds the `app_runtime` connection setting and no other credential. The tools file, `.env.tools`, holds the `postgres` and migrator passwords of both servers and the test runtime role's password.
- One command creates both files from their examples with **generated** passwords, sets each file's mode to 600, and refuses to overwrite a file that exists. Development and test never share a password; each role has its own.
- Three typed settings objects, each read once: the **server settings** read `.env` only and expose the runtime connection setting and no other credential; the **tools settings** read `.env.tools` (and may read `.env`, because the set-up command must set the runtime role's password — the restriction runs one way); the **tests-only settings** read the test values of `.env.tools` and never `.env`.
- A missing variable stops the process with a message that names the variable and no value.
- The import contract gains a rule: the engine and the web adapter never import the tools settings or the tests-only settings.
- Connection settings name `127.0.0.1`, never `localhost` (ADR-0004 item 2).

**6. Migrations** (ADR-0005 rule 5; ADR-0004 item 6; `docs/data-model.md` §9.1, §9.2; architecture §8.5).

The migration check fails if any file in `db/migrations/`, or `db/schema.sql`, contains `test_app_`. Every database the migration check creates receives, before anything else, the database-level statements of item 4 — every privilege removed from `PUBLIC`, `CONNECT` granted to `app_runtime` — issued by `test_app_migrator` as its owner.

- dbmate at a pinned version from a stated source, the same version locally and in CI. Every dbmate call names its connection setting explicitly and connects as a migrator; its automatic schema dump is off. dbmate runs in its strict mode: a pending migration whose version is older than one already applied is refused, not applied out of order (change C-6).
- Files live in `db/migrations/`, named by dbmate, each with an up and a down part.
- **The first migration** creates no table. It removes `PUBLIC`'s privileges on the `public` schema and grants `app_runtime` `USAGE` on it. That makes the schema's privileges explicit, and it is the first use of dbmate, a grant and the dump against PostgreSQL 18.
- **The schema file**, `db/schema.sql`, is written by an explicit step that runs the server container's own `pg_dump` — so the client always matches the server — against a database built from the migrations on the test server. It records privileges, omits ownership (which differs between the servers), and is byte-for-byte reproducible. A dump step that fails or produces nothing is an error.
- **The migration check**, one command, on the test server only, as `test_app_migrator`, behind the guard, in scratch databases it creates and drops: (1) every migration applies in order to an empty database; (2) a database is built from the migrations as they stand on the base — locally the local `main`; in CI the pull request's base commit, or on a push to `main` the commit `main` pointed at before — and the branch's new migrations then apply to it; (3) `db/schema.sql` as committed equals a fresh dump after (1). A base with no migrations is an empty database.

**7. The guard** (`docs/data-model.md` §9.5, in full). One function that every destructive test operation calls first — anything that creates or drops a database or empties tables, in the test run or the migration check. It refuses unless all three hold, and says which failed: the connection setting names host `127.0.0.1` and port `5433`; `current_database()` starts with the test prefix; `session_user` is `test_app_runtime` or `test_app_migrator`. It makes its checks on the very connection the destructive statement is then sent on. The guard, the harness and the migration check are test operations and live under the test package's exemption from the driver rule; the role set-up command and the dump step use the client programs inside the server container. Neither needs, or gets, a new exemption in the import contract.

**8. The engine's database layer** (architecture §2, §8.1 rules 1 to 4, §8.2 items 1, 5 and 6).

- The engine is started with **one connection setting handed to it** by the process that starts it. It reads no credential and chooses no role. The pool's size and the two limits below come with that setting.
- **One transaction helper**, the only place a transaction is opened. Any error inside it rolls the transaction back before the connection returns to the pool; a connection that fails to roll back is closed and never reused. Nothing is retried. A commit that the database answers with a rollback — which happens when an error inside the block was caught and the block then ended normally — is a *defect* fault, never a silent success (change C-7).
- **One fault type** carrying a kind, the error code (SQLSTATE), the constraint name and the table — and never the driver's message, detail, hint or statement. Kinds: *unavailable* — the database cannot be reached, a connection is lost, or a database timeout fired (lock, statement, idle-in-transaction); *defect* — everything else, including a refused constraint, a refused privilege and a detected deadlock. No driver exception leaves the engine.
- A connection attempt, and the wait for a free pool connection, each have their own limit and end as *unavailable*.
- The fault type is part of the engine's command interface, because adapters must recognise it (TASK-003). Nothing else here is: no connection, transaction, cursor or helper can reach an adapter.

**9. The test harness** (`docs/data-model.md` §6.12, §9.6; architecture §8.4).

Every database the harness creates receives the same database-level statements of item 4 first, so that a test database gives the runtime role nothing the development database does not.

- One database for the whole run, built at its start on the test server by applying every migration — never copied and never loaded from `db/schema.sql` — behind the guard.
- Tests really commit; no test is wrapped in a rolled-back transaction. Database tests run one at a time.
- Between tests: the tables to empty are read from the database's own catalogue, excluding `schema_migrations`; one `TRUNCATE … RESTART IDENTITY` names them together, behind the guard, as `test_app_migrator`, with a lock timeout of a few seconds; when it fails it lists the sessions still holding a transaction.
- Engine tests connect as `test_app_runtime` through a pool of at least 10. Helper connections of the test's own: as `test_app_migrator` for anything that needs more than the runtime role's grants; as the session's own role to watch or end a session. Engine sessions are told from helper sessions by the connection setting alone — for example `application_name`.
- **No hook, flag or delay exists in engine code for a test's benefit.** Tests force timing from outside.
- One event loop is shared by the tests and the pool; the setting that achieves it is recorded.
- A test that needs a table uses a scratch database it creates and drops behind the guard. No migration creates a table for a test.

### Database changes

No table. One migration, described in Behaviour item 6: `PUBLIC`'s privileges on the `public` schema removed; `USAGE` on it granted to `app_runtime`. dbmate creates its own `schema_migrations` table, owned by the migrator; the runtime role is granted nothing on it. Roles, databases and role-level timeouts are created by the set-up command and are in no migration (ADR-0013 rule 6).

### API contracts

None.

### Business rules

None. No ordering rule is implemented by this task.

### Error handling

| Condition | Response | State afterwards |
|---|---|---|
| A credential variable is missing | The process stops, naming the variable and no value | Nothing started |
| The guard's port, identity or credentials check fails | The operation is refused, naming the failed check | No statement sent |
| A migration fails to apply, the schema file differs from a fresh dump, or the dump is empty | The migration check exits non-zero and says which step failed | Scratch databases dropped; nothing else touched |
| A statement, lock wait or idle transaction passes its timeout | An *unavailable* fault, with the error code when the driver supplies one — an idle-transaction timeout closes the connection and arrives without a code (change C-3) | Transaction rolled back or connection closed; the next use of the pool succeeds |
| The database cannot be reached; no pool connection is free within the limit | An *unavailable* fault | Nothing changed |
| Any other database error | A *defect* fault with error code, constraint and table | Transaction rolled back; connection reusable |
| A test leaves a transaction open | The next clean-up fails within seconds and lists the session | The run fails by name, not by hanging |

### Decisions carried from TASK-001's reviews

_Added 2026-12-14. These answer spec issues S-2 (code review) and S-5 (QA review) of
TASK-001, which had to be settled before this task became `Ready`._

**D-1 — asyncpg under the strict type check.** asyncpg 0.32.0 carries some inline type
hints but no `py.typed` marker, so strict mypy rejects `import asyncpg` with
`[import-untyped]` (TASK-001 CR-6; checked again in the installed package on
2026-12-14). Decided: add **`asyncpg-stubs==0.32.0`** as a development dependency,
pinned and locked like the others. It is the community type-stub package for asyncpg,
and that release declares `asyncpg>=0.32,<0.33`, so the two move together: an asyncpg
upgrade is made with the matching stubs release in the same change. It is never a
runtime dependency.

- *Alternatives.* Telling mypy to ignore the import makes every row and connection
  `Any`, which silently switches the type check off in exactly the layer that handles
  money and order data. Hand-written protocol types around the driver are code no
  requirement asks for. Changing to Pyright adds Node to the Python checks
  (architecture §8.5) and is not needed while stubs exist.
- *Trade-off accepted.* One more third-party development package, maintained outside
  the asyncpg project; it never ships in the product.
- *Revisit when* the stubs lag an asyncpg release we need, or asyncpg ships its own
  marker — then the stubs are removed. If the stubs prove wrong or too thin, that is
  raised under "Questions / spec issues"; the checker is not changed and no blanket
  ignore is added.

**D-2 — the database password in the workflow, and the workflow test.** TASK-001's
workflow test refuses any `services:` block, any key whose name contains `password`,
and the word `secrets` anywhere. AC-19 and AC-20 need a service container, and GitHub
starts service containers before any step runs, so a password generated by a step
cannot reach one. Decided — the test is changed in this task, as a reviewed
implementation change, to allow exactly this and nothing wider:

1. One `services:` block, in the `checks` job, holding one service named `postgres`.
   Its image is the Compose file's tag and digest (the test compares the two files),
   its only published port is `127.0.0.1:5433:5432`, and its `env` holds one key,
   `POSTGRES_PASSWORD`.
2. A key whose name contains `password` is allowed only when its whole value is
   exactly `${{ github.run_id }}-${{ github.run_attempt }}`. The test tells it from a
   literal by comparing the text of the value; anything else, including that
   expression with characters added, is refused for the reason `credentials`. The same
   expression may be passed to the one step that writes the run's tools file.
3. Still refused, each with its own mutation: the word `secrets` in any form; a
   connection URL carrying a password, literal or shell variable; a second service; a
   different image; a port not bound to 127.0.0.1; a literal `POSTGRES_PASSWORD`.
   The role passwords never appear in the workflow: the credential-file command
   generates them inside the run (AC-20).

*Why this is acceptable.* The value is predictable, so it is not a secret — and it
does not need to be one: the server lives for one run on a single-use runner, is
reachable only on that runner's loopback address, and holds fictional data. What the
rule protects is the thing F-1 asks for: no development credential and no repository
secret can enter the workflow. *Revisit when* CI needs a database that outlives a run
or is reachable from outside the runner.

### Specification changes after the first reviews

_C-1 to C-6 were approved by the owner on 2026-12-14 ("Yes, approve all"). C-7, which records behaviour already built
and reviewed, was approved by the owner on 2026-12-15 ("approve c-7"). C-1 to C-3 answer Codex's questions 1 to 3; the rest come from the
reviews at commit `d518116`. Each is marked where it applies, above and below._

| # | Change | Source |
|---|---|---|
| C-1 | AC-3: the credential files are created before the servers are started | Codex question 1; all four reviews |
| C-2 | AC-4: the membership count excludes PostgreSQL's own `pg_monitor` memberships; the database's access list may name its owner | Codex question 2 |
| C-3 | Error table: an idle-transaction timeout may carry no error code | Codex question 3 |
| C-4 | AC-3: what counts as evidence | QA review, QA-S5 |
| C-5 | Behaviour item 4, AC-4, AC-9: `PUBLIC`'s privileges are also removed on `postgres` and `template1` | Code review S-4; focused authorisation S-1; QA-S4 |
| C-6 | Behaviour item 6, AC-10: migrations are applied in strict order | Focused migration FR-1, S-1 |
| C-7 | Behaviour item 8: a commit answered with a rollback is a *defect* | Code review CR-3, S-5 — already implemented at `a3a6aee` |

*Why C-5.* The exposure is small — the maintenance databases hold no application data
— but the runtime role could connect there and create temporary tables, which ADR-0013
says it cannot. Closing it costs two statements in a command that already runs as
`postgres`. If it does not behave as described on PostgreSQL 18 — for instance if
creating a scratch database then fails — that is raised as a spec issue, not worked
around. *Why C-6.* The schema file is built by applying every migration in version
order; a database already at the base version would receive a late-arriving older
migration last. Refusing it keeps the two orders identical. The cost: a branch whose
migration is overtaken by another merge must rename its file to a newer version.

## Acceptance criteria

"Workflow" means `docs/workflow.md`; "F-1" the owner's decision of 2026-12-14 recorded in `tasks/PLAN-A0-foundations.md`; "ST-n" the tests of `docs/security.md` §18.

- [ ] **AC-1** (ADR-0004 items 1, 3, 4; `docs/security.md` §3, L-3): The Compose file defines exactly the two servers of Behaviour item 1, from one PostgreSQL 18 image pinned by tag and digest; `SHOW log_error_verbosity` returns `terse` on both; neither service is privileged, uses host networking, or mounts the Docker socket or a host folder.
- [ ] **AC-2** (ADR-0004 item 2; NFR-033.1): The lint command fails on a fixture Compose file with each of `"5432:5432"`, `"0.0.0.0:5432:5432"`, a long-syntax port without `host_ip`, and `network_mode: host`; it passes on the real file, whose only published ports are `127.0.0.1:5432:5432` and `127.0.0.1:5433:5432`.
- [ ] **AC-3** (architecture §8.5, "Creating a database"): `AGENTS.md` records one command each to create the credential files, start the servers, create the roles, apply the migrations, write the schema file and validate the migrations; run in that order on a machine with no containers and no volume, they produce both databases at the current schema version. The fourth set-up step, loading the reference restaurant, is marked "first slice". *Evidence (change C-4):* the GitHub Actions run, which builds the test half from an empty server, together with Codex's recorded local run of the six commands; the development volume is not discarded to prove this criterion.
- [ ] **AC-4** (ADR-0013 Option A and rules 6, 7): After the set-up command, on each server: the migrator and runtime roles exist and are not superusers, cannot create roles, and have no replication or row-security-bypass attribute; only `test_app_migrator` can create databases; the database is owned by its migrator; `PUBLIC` holds no privilege on it. A second run exits 0 and leaves every role attribute, membership and setting unchanged. No migration and no image start-up script creates a role. On the test server, apart from the memberships PostgreSQL itself ships (those of `pg_monitor`), `pg_auth_members` holds exactly one membership — `test_app_runtime` in `app_runtime`, inherit true, set false, admin false; `app_runtime` there cannot log in, has no password and owns nothing; the database and `schema_migrations` are owned by `test_app_migrator`; the database's access-control list names no `test_…` role other than its owner — as owner and as grantor — and its only other grantee is `app_runtime`. On each server `PUBLIC` holds no privilege on the `postgres` or `template1` database (change C-5).
- [ ] **AC-5** (ADR-0013 rule 8; `docs/security.md` SD-3): A new session as `app_runtime`, and one as `test_app_runtime`, that has set nothing itself reports `lock_timeout` 5 s, `statement_timeout` 10 s and `idle_in_transaction_session_timeout` 15 s; a new session as each migrator reports 0 for all three.
- [ ] **AC-6** (ADR-0013 rule 5; architecture §8.3, AS-9; ST-13, second sentence): The server settings object exposes the `app_runtime` connection setting and no other credential, and still exposes no other when every variable of the tools file is present in the process environment; the lint command fails on a fixture in which the web adapter, or the engine, imports the tools settings or the tests-only settings.
- [ ] **AC-7** (ST-15; `docs/security.md` §12): (a) no tracked file contains a value from either credential file; (b) Git ignores both; (c) loading each settings object with one variable missing stops with a message that contains the variable's name and none of the values present; (d) the credential-file command writes generated values, sets mode 600, gives no two roles the same password, and refuses to overwrite an existing file.
- [ ] **AC-8** (ADR-0005 rule 5; ADR-0004 item 6; architecture §8.5, flag 2): dbmate, at its pinned version, applies the first migration to PostgreSQL 18 as the migrator with its connection setting named explicitly and its automatic dump off; `db/schema.sql` is written by the server container's `pg_dump` of major version 18, is committed, and two dumps of the same schema are byte-identical.
- [ ] **AC-9** (ADR-0013 rule 1 and role table): After the migration, as `test_app_runtime`: `CREATE TABLE` in `public` is refused; `CREATE TEMP TABLE` is refused; reading `schema_migrations` is refused; resolving a name in `public` is permitted. Asserted both in the run's database and in a scratch database the harness created. A connection as `test_app_runtime` to the `postgres` database is refused (change C-5).
- [ ] **AC-10** (workflow, automated quality checks — migration validation; `docs/data-model.md` §9.2; architecture §8.5): The migration check passes on the branch, and fails — naming the step — on each fixture: a migration that does not apply to an empty database; a new migration that does not apply to the base's schema; a committed schema file that differs from a fresh dump; a dump step that produces nothing. It connects only to port 5433, creates only databases with the test prefix, and drops every one it created, on failure as on success. One further failing fixture: a migration that names a `test_app_` role. And one more (change C-6): a new migration whose version is older than a migration already on the base.
- [ ] **AC-11** (ST-4; `docs/data-model.md` §9.5): Without touching any data, the guard refuses — naming the failed check — a setting on port 5432; a connection to a database without the test prefix; a connection whose `session_user` is `postgres`; and accepts a connection as either test role to a test-prefixed database on 5433. The harness's clean-up, its database creation and the migration check cannot run without passing it.
- [ ] **AC-12** (ST-13, foundations part; ADR-0013 rules 1, 2): In a scratch database holding one throw-away table on which the runtime role is granted `SELECT` and `INSERT`: as `test_app_runtime`, `ALTER TABLE`, `TRUNCATE`, `DROP TABLE`, `ALTER TABLE … DISABLE TRIGGER`, `SET session_replication_role = replica`, `CREATE ROLE` and `CREATE DATABASE` are each refused, and a permitted `INSERT` succeeds. `SET ROLE app_runtime`, `SET ROLE test_app_migrator` and `SET SESSION AUTHORIZATION` are each refused.
- [ ] **AC-13** (ADR-0013, "Sources — to be verified in the foundations task"; `docs/security.md` §4): In a scratch database, shown by test: the database's owner creates a table in `public` with no further grant; an insert into a table with an identity column, as the runtime role, needs no right on the sequence; a trigger owned by the migrator fires for a statement of the runtime role.
- [ ] **AC-14** (architecture §8.2 items 1 and 6, §8.1 rule 2; `docs/security.md` L-2; NFR-012): Given a driver error whose message, detail and hint contain a marker string, the fault that leaves the engine's database layer carries the kind, the SQLSTATE, the constraint name and the table, and the marker appears nowhere in it — not in its fields, its text form, or any chained exception visible to a caller. A refused privilege (42501), a constraint violation and a deadlock (40P01) are *defect*; a failed connection, a lost connection and the three timeouts are *unavailable*. After any error inside the transaction helper the transaction is rolled back before the connection is reused; a connection whose rollback fails is closed.
- [ ] **AC-15** (ST-14, engine part; `docs/security.md` §17 rules 1–3; NFR-012): For each of the three timeouts — a lock held by a helper past `lock_timeout`; a statement running past `statement_timeout`; a transaction left idle past `idle_in_transaction_session_timeout` — the work ends as an *unavailable* fault; nothing it wrote remains; and the next use of the same pool succeeds. Waiting for a pool connection past its limit, and connecting to an address where nothing listens, each end as *unavailable* within the configured limit. The tests may shorten the limits through the connection setting they hand the engine, never through engine code.
- [ ] **AC-16** (`docs/data-model.md` §6.12 "Hold" and "Seen waiting", §9.6 points 1, 2, 5, 9; architecture §8.4 items 1–5): The harness builds the run's database from the migrations behind the guard; a test commits on one connection and reads the committed row on another; and a demonstration test holds a lock on a helper connection, starts work through the engine's pool that must wait for it, observes that session with `wait_event_type = 'Lock'` in `pg_stat_activity` within a time limit, releases the lock, and sees the work complete. The engine's pool in the run holds at least 10 connections, shown by 10 pieces of work in progress together. A search of the engine package finds no test hook, flag or sleep.
- [ ] **AC-17** (`docs/data-model.md` §9.6 points 3, 4): In a scratch database with two throw-away tables that refer to one another: the clean-up empties both in one statement and restarts their identifiers, and leaves `schema_migrations` untouched; with a helper transaction left open on one of them, the clean-up fails within its lock timeout and its message lists that session.
- [ ] **AC-18** (architecture §8.5, type-checker note; workflow, automated quality checks): The type check passes in strict mode over the engine's database layer; the checker is mypy with `asyncpg-stubs` (decision D-1); no `ignore_missing_imports`, `follow_imports = skip` or module-wide `Any` is used for asyncpg; every remaining `type: ignore` around it is listed in the implementation notes with its reason.
- [ ] **AC-19** (F-1 "PostgreSQL 18 integration testing", "Use isolated disposable test databases"): In the `checks` job the integration tests run against a PostgreSQL 18 service container started from the same image tag and digest as the Compose file, published as `127.0.0.1:5433:5432`, with `log_error_verbosity = terse`, created for the run and destroyed with it. No development server exists in CI.
- [ ] **AC-20** (F-1 "Never use local development database credentials"; ST-15): Every database credential in CI is created within the run — the role passwords by the credential-file command, the service container's `postgres` password from the run's own context — and none is a literal in a tracked file or a repository secret. The workflow structure test of TASK-001 passes after the changes of decision D-2 and no other rule in it is loosened, and ST-15 runs in CI against the files the run created.
- [ ] **AC-21** (F-1 "Database migration verification", "Security checks", "Keep local and CI quality commands consistent"; workflow, automated quality checks): The `checks` job gains, each running the command recorded in `AGENTS.md` unchanged: the role set-up for the test server; the migration check as its own named step; and — through the existing lint, type-check and integration steps — the Compose-file check, the new import rule, and the tests of AC-4 to AC-17 that need only the test server, ST-4, ST-13, ST-14 and ST-15 among them. No other job, trigger, permission or tool is added.
- [ ] **AC-22** (ST-3; ADR-0004, NFR-033 table and disadvantage 5; NFR-033.1): The Mac-only checks listed under "Manual checks excluded from CI" have each been run, with the command, its output and the date recorded in the implementation notes; each is entered in the "Checks not run in CI" table of `AGENTS.md`.

## Required tests

Automated, integration set, against the test server (and so also in CI) unless marked:

- AC-2: the four failing fixtures and the passing real file (needs no server).
- AC-4, AC-5: role attributes, ownership, privileges and timeouts read from the catalogue and from new sessions — for the test server's roles. The development server's roles are checked the same way locally (*Mac only*). Also *Mac only*: the development server has no role whose name begins `test_`; `app_runtime` and `app_migrator` there are members of no role; and a schema dump of `restaurant_dev` made with the same step equals the committed `db/schema.sql`.
- AC-6, AC-7: settings objects with present, missing and surplus variables; the tracked-file search; the credential-file command in a temporary directory.
- AC-8, AC-10: the migration check and its four failing fixtures; dump reproducibility.
- AC-9, AC-12, AC-13: one test per refused or permitted statement.
- AC-11: the guard's three refusals and two acceptances.
- AC-14: translation of constructed driver errors carrying a marker (unit), and of real errors — a refused privilege, a timeout (integration).
- AC-15: one test per timeout, the pool wait and the unreachable address.
- AC-16, AC-17: the harness's own tests, including the demonstration of a session seen waiting.

**Manual checks excluded from CI** — they depend on Docker Desktop's port publishing on macOS, or on the development server, which a Linux runner cannot show:

| Check | Expected | Performed by |
|---|---|---|
| **ST-3.** What listens on ports 5432 and 5433 on the Mac | Every line shows `127.0.0.1`; none shows `*` or another address | Codex, on the owner's Mac; recorded |
| A connection to 5432 and 5433 at each of the Mac's non-loopback addresses | Refused | Codex, on the owner's Mac; recorded |
| Docker Engine version | 28.0.0 or newer; the version recorded | Codex; recorded |
| Docker Desktop's default binding: publish a throw-away container with no address, list its listener, remove it | `127.0.0.1` only. If not: recorded as outstanding and reported to the owner — the setting is the owner's to change | Codex runs the check; the owner changes the setting |
| Persistence: write a marker as `postgres` on the development server, remove and recreate the container (never with `-v`), read it back, remove the marker | The marker is read back | Codex, on the owner's Mac; recorded |
| Development server: AC-1, AC-4 and AC-5 hold there too | As those criteria | Codex, locally; recorded |

## Verification obligations

For each: test it, record the finding in the implementation notes, and — if the finding contradicts the approved design — raise it under "Questions / spec issues" and stop that part. Do not work around an approved decision.

| # | Obligation | Source |
|---|---|---|
| VO-1 | **dbmate against PostgreSQL 18** — the first act of this task: apply a migration and write a schema dump | Architecture §8.5, flag 2 |
| VO-2 | **How role-level timeouts are applied**: that a setting made on a role takes effect for new sessions of that login role; whether a member role inherits its group's settings (expected: no — which is why item 4 sets them on the login roles); that a session may still raise its own | ADR-0013 rule 8; architecture §8.2 item 5 |
| VO-3 | **Whether one role can see another role's wait state** in `pg_stat_activity` — which decides which role a watching helper connects as | Architecture §8.4 item 5 |
| VO-4 | The four facts of AC-13 and AC-12 that ADR-0013 lists as "to be verified in the foundations task" | ADR-0013, Sources; `docs/security.md` §4 |
| VO-5 | TA-1: that non-login roles with inheriting members behave as Behaviour item 3 describes. Record: the owner of a table the test migrator creates; the grantor recorded for its grants; that the schema dump names `app_runtime` and no `test_…` role; that a member does not receive the group role's `ALTER ROLE … SET` values | This task |
| VO-6 | mypy on the first engine module that uses asyncpg ("if mypy is poor there, Pyright is next") — decided in D-1: mypy with `asyncpg-stubs`. Record what the stubs covered and each gap. A change of checker is raised as a spec issue, not made | Architecture §8.5, type checkers compared |
| VO-7 | The mechanism for the test server's throw-away storage; that the image accepts the distinct database names; that the databases' encoding is UTF-8 | ADR-0004, "Not verified"; `docs/data-model.md` §14, items 6 and 8 |
| VO-8 | That `lock_timeout` bounds whichever lock the tests of AC-15 and AC-16 use, if it is not a table or row lock | This task |
| VO-9 | That the dump is reproducible at the pinned PostgreSQL release — recent `pg_dump` releases are understood to write a line containing a random key unless told otherwise (from general knowledge; confirm) | ADR-0004 item 6 |
| VO-10 | The name and place of the Docker Desktop setting that makes loopback the default binding | ADR-0004, "Not verified" |

## Definition of done

The [definition of done](../docs/workflow.md#definition-of-done) applies in full. In addition, for this task:

- Both focused reviews pass: database migration, and authorisation (database privileges).
- Every verification obligation and every manual check has a recorded finding.
- The acceptance-criteria table in the implementation notes names the test for each of ST-4, ST-13, ST-14 and ST-15, so that the slice's security test record (`docs/security.md` SD-4) can point at them.
- Check results are recorded from the local run and, once pushing is authorised, from the GitHub Actions run of the reviewed commit.

**Run evidence verified by Claude on 2026-12-15.** Read from GitHub directly, not from
the implementation notes.

| Run | Event | Commit | Result |
|---|---|---|---|
| [49638946843](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49638946843), attempt 1 | `pull_request` (pull request 4) | `b5beea135369195617f42b3f86bd1defef66def6`, merged with `main` by GitHub | Success on `ubuntu-24.04`, 1 min 7 s |

- **AC-19:** the service container was pulled as `postgres:18.7-trixie` at the digest
  the Compose file pins, published as `127.0.0.1:5433`; its log shows
  `log_error_verbosity` changed to `terse` by the set-up step; it was stopped with the job.
- **AC-20, AC-21:** the steps "Generate credentials once", "Set up test roles", "Apply
  test migrations" and "Validate database migrations" each ran and passed, followed by
  lint, type check, unit tests (8 and 1), integration tests (151 passed) and the build.
- **AC-3 (C-4):** the test half was built from an empty server in that run.
- **Review validity:** `git diff --name-only 89c0e27..b5beea1` lists only `docs/`,
  `reviews/` and `tasks/`. Code review round 3 approves at `7a7b744`; by the owner's
  decision of 2026-12-15 it stands as the delta round for the QA review and both
  focused reviews.
- **After the merge (2026-12-18):** Codex's pre-`Done` check listed `HANDOFF.md`, a status document outside the three listed directories, and set the task back to `In Review`. Round 4 confirms that file is the only one and holds one status line; the verdict stands and Codex may record `Done`. Post-merge run 49646368138 on `main` at `3f1c621` succeeded.
- **Left with the owner, outside this task:** Docker Desktop's default port binding is
  still the wildcard address (VO-10). The project's own ports are bound to `127.0.0.1`
  explicitly.

**Production and real-world actions.** This task must not: install Docker Desktop, accept its terms or change its settings (the owner's own actions — the task is blocked until the first two are done); deploy anything; start or upgrade any paid service; push a branch, open a pull request or change a repository setting without the owner's explicit authorisation for that action; push to `main` directly. It uses fictional data only, and no credential of the owner's development database ever leaves the Mac.

## Constraints and notes for the implementer

- **Nothing here may reach the development data by accident.** Every destructive statement goes through the guard, on the connection that will run it. A test that needs port 5432 is wrong.
- **The runtime role's grants are never widened to make something convenient** (architecture §8.3). An operation that needs more runs as the migrator, outside the server.
- Every value reaches SQL as a parameter (ADR-0005 rule 2). Identifiers that cannot be parameters — a role or database name in the set-up command — come from a fixed list in code, never from input.
- No password is printed, logged, placed on a command line visible in a process list where it can be avoided, or written anywhere but the two files.
- The set-up command and the dump step must work both against the Compose services and against CI's service container; the commands in `AGENTS.md` are the same in both.
- A migration that has reached `main` is never edited (`docs/data-model.md` §9.1).
- The timeouts are provisional; do not tune them. Record what the tests showed.
- Direct SQL in tests has three uses only: clean-up, proving a constraint or privilege by trying to break it, and holding or observing locks (`docs/data-model.md` §9.6 point 8).

## Why it is designed this way

**Roles outside the migrations.** A role carries a password, and a migration file is committed. So roles are created by a separate, repeatable command that reads the ignored credential file, and migrations carry only grants. The simpler alternative — the image's first-start script — runs once, on an empty data directory only, and would be a second place where the database's shape is decided (ADR-0004 item 7).

**Tests that commit.** The common shortcut is to wrap each test in a transaction and roll it back: fast and tidy. It is not used because the things this product must prove exist only at commit or across connections — a lock released, a second session seeing a row, a deferred check firing. A rolled-back wrapper would hide all three and still pass (`docs/data-model.md` §9.6). The cost is a clean-up between tests, a few milliseconds at this size.

**A guard that checks three things on the connection itself.** Checking only the port would catch a mistyped setting; it would not catch the right port mapped to the wrong server, or a development role. The owner's direction on ADR-0004 was to verify identity and credentials as well. Checking a setting while the damage is done on another connection would prove nothing, hence "the very connection".

**The fault type arrives before any HTTP.** A driver's error text can repeat the row it refused — later, an allergy statement. Translating at the engine's edge into a type that has no field for that text makes "never log the message" a property of the design, not a habit (`docs/security.md` L-2).

---

## Implementation notes (Codex)

_Everything below this line is written by Codex. Do not edit the specification above;
raise problems with it under "Questions / spec issues"._

### Summary

Initial environment (2026-12-14) — macOS 27.2 arm64, restricted workspace sandbox. Docker socket, local Git writes and network dependencies require expanded permissions. Engine 29.8.1 and Compose v5.5.1 answered. lsof found no 5432 or 5433 listener, no project volume or credential files existed. Docker Hub lookup worked. Homebrew dbmate 2.37.0 and uv 0.13.9 need project pins.

Both databases reached version 20261215011852. Real sessions demonstrated role restrictions, rollback, concurrent lock waits and recovery after timeouts. All local automated checks passed. All four reviews passed at `d518116`. The owner approved C-7, accepted round 3 at `7a7b744` for the review delta and merged PR #4 on 2026-12-15. CI passed on the pull request and on main. No deployment occurred.

### Files changed

- `compose.yaml`, both credential examples, `config/` and `tools/` define local servers, typed settings, credential generation, Compose validation, dbmate installation and database commands.
- `db/migrations/20261215011852_public_schema_privileges.sql` and `db/schema.sql` establish public schema access. Only dbmate's version table exists.
- `engine/commands.py`, `engine/data_access/pool.py` and `engine/transaction.py` expose a safe fault and keep connections and transactions internal.
- `tests/{database,migrations,settings}.py`, integration fixtures and suites, unit tests and `fixtures/imports/` cover the harness, credentials, permissions, failure paths and tooling.
- `pyproject.toml`, `uv.lock`, `Makefile`, the Commands section of `AGENTS.md` and `.github/workflows/ci.yml` connect those checks to local and CI commands. This task file records progress and evidence.

### Implementation decisions and reasoning

- Development uses a named volume. Test uses tmpfs at the PostgreSQL 18 parent directory to avoid an anonymous volume retaining test data. Compose normalizes short and long port forms before lint checks them. No real credential is needed for lint.
- Generate distinct 32-byte random passwords with exclusive file creation. Each process loads its own allowed keys. Only CI's test administrator value comes from the run context under D-2. Container clients take passwords over stdin. The setup uses psql's password prompt to send a verifier. Existing roles keep their passwords across setup runs.
- The test-only non-login group allows unchanged grants on both servers. Runtime login roles carry timeouts directly. Database owners revoke public rights before migrations. Scratch names use a fixed prefix and generated hex suffix. Cleanup checks host, port, database and session identity on the destructive connection. Ordinary DROP DATABASE allows disconnects to finish. A repeat run caught a race where FORCE required permission to signal another role. No privileges were added.
- Use the server's pg_dump with --schema-only, --no-owner and a fixed --restrict-key on trusted migration-only scratch schemas. Keep grants and normalize the final newline. The file is for comparison. The harness builds from SQL migrations. The validator reads the base via Git objects, checks for edits to prior SQL and drops scratch databases in finally blocks.
- Both pytest-asyncio default loop scopes are session. Helpers distinguish engine work by application_name and watch sessions under the same login. Cleanup lists transactions from both roles on timeout. Engine connections open lazily. A failed rollback terminates the connection. Explicit exception context removal prevents a reachable driver error through the async context manager, which suppression alone failed to do.
- CI uses one test service. The setup sets terse logging and reloads the service when necessary before application roles are created. Full checkout history supplies the PR base or previous main commit. Manual runs compare against the selected SHA. No paid runner, development server or repository secret is used.

### How to run and verify

On this Mac select uv 0.13.15 on PATH and start Docker Desktop. From a clean checkout run `make install`, `make credentials`, `make servers`, `make roles`, `make migrate`, `make schema` and `make validate`. Skip generation when both ignored files already exist. Check that the schema has no diff. Run the remaining checks below. After test container replacement use `make roles_test` and `make migrate_test`. The reference restaurant and integrity check arrive in the first slice.

### Check results

#### Merge verification, 2026-12-15

- [Final pull request checks](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49639370603) passed on `b09c4d4`. The merge tree matches that PR head exactly.
- [Post-merge checks](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49646368138) passed on `3f1c6211e9f01e08827e413498f576da119afae2`. All 22 steps succeeded, including database setup, migration validation, lint, type checking, both test suites and build.
- Local main fast-forwarded to the merge. The post-merge comparison `git diff --name-only 7a7b744..3f1c621` found documentation only. The one path outside docs/, tasks/ and reviews/ was HANDOFF.md, where the TASK-002 status changed from Ready to Reviewed in `b09c4d4`. No implementation file changed.
- Local rerun at the merge returned exit 0 for `make lint`, `make typecheck`, `make unit` (8 Python, 1 frontend), `make build`, `make validate` and `make integration` (151 passed in 23.99 s).
- AGENTS.md, Merging and finishing step 1, requires In Review for a change outside the three listed directories. Only the status line in HANDOFF.md:76 needs confirmation or an owner exception. The merge is already on main.

Local implementation commit `db77e968842386aa1361b45bccf0fe0388eb2bdf`, 2026-12-14. The final notes commit changes only this task. Commands used the pinned uv on PATH and local Docker access outside the restricted sandbox.

| Command | Exit | Summary |
|---|---:|---|
| `make install` | 0 | uv locked sync checked 33 packages, npm ci added 54 with an fsevents install-script warning, dbmate digest checked |
| `make credentials` | 0 | Temporary clean directory, six distinct values, mode 600. Second invocation exited 2 with Credential file already exists. Local files generated once with the same Python module |
| `make servers` | 0 | Both Compose containers running |
| `make roles` | 0 | Both servers configured. Original loopback probe checked connectivity only, corrected under authorisation FR-1 |
| `make roles_dev` | 0 | Development setup repeated |
| `make roles_test` | 0 | Test setup repeated, also exercised via TEST_CONTAINER |
| `make migrate` | 0 | Both databases at 20261215011852 |
| `make migrate_test` | 0 | Same version after test container replacement |
| `make schema` | 0 | Rebuilt from scratch, no diff |
| `make validate` | 0 | Fresh, schema comparison and upgrade from local main passed |
| `make format` | 0 | 28 Python and 4 frontend files unchanged |
| `make lint` | 0 | Ruff, formatting, 4 import contracts, Compose and Biome passed |
| `make typecheck` | 0 | Strict mypy clean across 28 files, tsc clean |
| `make unit` | 0 | 8 Python and 1 frontend passed |
| `make integration` | 0 | 133 passed in 19.19 seconds |
| `make build` | 0 | 15 modules transformed, dist/index.html present |
| GitHub Actions | Not run | No push authorised. Workflow structure and mutations exercised locally |

#### Code review round 1 rerun on 2026-12-14

Implementation commit `a3a6aee7854bfa2fc540d8a31cc7343a23d92840`. Same Mac and pinned PATH. Only the implementation notes and review status changed after this run.

| Command | Exit | Summary |
|---|---:|---|
| `make install` | 0 | 33 Python packages checked, 54 npm packages installed, same install-script warning, dbmate verified |
| `make credentials` | 0 | Generated in an empty temporary checkout of the command inputs. Local credentials preserved |
| `make servers` | 0 | Both services healthy |
| `make roles` | 0 | Both setups succeeded |
| `make roles_dev` | 0 | Development setup repeated |
| `make roles_test` | 0 | Test setup repeated |
| `make migrate` | 0 | Both databases current |
| `make migrate_test` | 0 | Test database current |
| `make schema` | 0 | No diff |
| `make validate` | 0 | Fresh and upgrade paths and dump comparison passed |
| `make format` | 0 | No changes |
| `make lint` | 0 | Ruff, formatting, Compose and Biome passed, 4 contracts kept |
| `make typecheck` | 0 | Strict mypy clean on 28 files and tsc passed |
| `make unit` | 0 | 8 Python and 1 frontend passed |
| `make integration` | 0 | 142 passed in 20.04 s, zero scratch databases left |
| `make build` | 0 | Frontend built and entry file verified |
| GitHub Actions | Not run | Local only, no push |

Repeated the manual commands below on 2026-12-14. Docker 29.8.1, both project listeners exclusively on 127.0.0.1, per port three explicit refusals and thirteen IPv6 timeouts, no successful non-loopback connections. The inert default publication used port 49507 this time and showed `*:49507` with IPv4 and IPv6 wildcard mappings. Removed the probe. The development marker `task002-r1-marker` survived recreation and was cleared. Development role snapshots, privileges, UTF8, terse logging, fresh timeouts and schema comparison matched the original results.

#### Rerun after specification changes, 2026-12-14

Implementation `89c0e2738db931adac50c8dcbab36becedcf8d4b` on the same Mac with pinned uv. The six AC-3 commands ran in C-1 order. Credential generation used a temporary directory to protect the existing files. The remaining commands used the original local credentials and retained volume.

| Command | Exit | Summary |
|---|---:|---|
| `make install` | 0 | 33 Python packages checked, 54 npm packages installed, existing fsevents warning, pinned dbmate verified |
| `make credentials` | 0 | Created both files in an empty temporary directory with the command inputs |
| `make servers` | 0 | Both services healthy |
| `make roles` | 0 | Both servers configured, authenticated client checks passed |
| `make roles_dev` | 0 | Development setup repeated |
| `make roles_test` | 0 | Test setup repeated |
| `make migrate` | 0 | Strict migration on both servers at 20261215011852 |
| `make migrate_test` | 0 | Test database current |
| `make schema` | 0 | No schema diff |
| `make validate` | 0 | Empty and local main upgrade paths passed, schema matched |
| `make format` | 0 | 28 Python and 4 frontend files unchanged |
| `make lint` | 0 | Ruff, formatting, Compose, 4 import contracts and Biome passed |
| `make typecheck` | 0 | Strict mypy clean on 28 files, tsc passed |
| `make unit` | 0 | 8 Python and 1 frontend passed |
| `make build` | 0 | 15 modules transformed, index present |
| `make integration` | 0 | 151 passed in 23.97 seconds. Zero scratch databases remained |
| GitHub Actions | Not run | No push. C-4 still needs a run from an empty test server in CI |

Additional local evidence from an isolated, unpublished PostgreSQL 18.7 container with tmpfs and the pinned image. Two calls to setup via TEST_CONTAINER succeeded from an empty server. The runtime authenticated to restaurant_test, logging was terse, and both maintenance databases showed only `{postgres=CTc/postgres}`. The container was removed.

Repeated the Mac commands below on 2026-12-14. The dev marker `task002-c5-marker` survived recreation and was cleared. Both dumps matched. The development role snapshot was unchanged on repeated setup, with terse logging, UTF8, runtime 5s/10s/15s and migrator 0/0/0. Added `SELECT datname,datdba::regrole,datacl FROM pg_database` for postgres and template1. Each was owned by postgres with only `{postgres=CTc/postgres}`. Fresh psql attempts as app_runtime and app_migrator on each returned permission denied for database. On test, scratch creation, migration and drop succeeded after revocation.

Docker 29.8.1 still published both project ports exclusively on 127.0.0.1. Per port, one IPv4 and two IPv6 connections were refused and thirteen IPv6 attempts timed out. None connected. The inert default publication showed `*:52530` and wildcard IPv4 and IPv6 mappings. Probe removed. No owner settings changed.

#### Manual checks on the Mac, 2026-12-14

| Check and command | Observed output |
|---|---|
| ST-3 `lsof -nP -iTCP:5432 -iTCP:5433 -sTCP:LISTEN` | com.docke PID 28650 IPv4 127.0.0.1:5432 (LISTEN) and 127.0.0.1:5433 (LISTEN) only, also after recreation |
| `ifconfig` then Python socket.connect on each non-loopback numeric address for each port, preserving IPv6 scope and using 3 s timeout | Per port, 1 IPv4 and 2 IPv6 refused with errno 61, 13 IPv6 timed out, zero connected. Explicit refusal unconfirmed for timeouts |
| `docker version --format '{{.Server.Version}}'` | 29.8.1 |
| `docker run --rm -d -p 5432 <pinned-image> sleep 45`, `docker port "$id"`, `lsof -nP -iTCP:61870 -sTCP:LISTEN`, `docker stop "$id"` | 0.0.0.0:61870 and [::]:61870, listener *:61870. Inert container removed. Default failed, owner notified |
| As postgres on restaurant_dev after checking no comment existed, `COMMENT ON DATABASE restaurant_dev IS 'task002-marker'`, `docker compose --env-file .env.tools up -d --force-recreate --no-deps dev`, `SELECT shobj_description(oid,'pg_database') FROM pg_database WHERE datname=current_database()`, then `COMMENT ON DATABASE restaurant_dev IS NULL` | New container ID, task002-marker read back and cleared. Volume retained |
| `tools.database.psql` on dev before and after setup, selecting pg_roles, pg_auth_members, pg_database and pg_tables, SHOW log_error_verbosity and SHOW server_encoding | Identical snapshots. terse, UTF8. app_migrator owns database and schema_migrations. app_runtime CONNECT only, no PUBLIC entry. Both login roles have superuser, createdb, createrole, replication and bypassrls false, no memberships. No test roles |
| Fresh sessions on both servers with `SHOW lock_timeout`, `SHOW statement_timeout`, `SHOW idle_in_transaction_session_timeout` and `dump(db.migrator) == Path("db/schema.sql").read_bytes()` | Both runtimes 5s, 10s, 15s. Both migrators 0, 0, 0. Both comparisons True |

#### Verification obligations

| ID | Finding |
|---|---|
| VO-1 | dbmate 2.39.0 from the amacneil/dbmate GitHub release, SHA-256 pins for macOS arm64 and Linux amd64. Migration applied and container pg_dump succeeded on postgres:18.7-trixie, digest in Compose and CI |
| VO-2 | Fresh login values above. A runtime session raised lock_timeout to 20s. ALTER ROLE app_runtime SET work_mem to 7MB on test left the member at 4MB in a new session. Reset the group setting afterwards |
| VO-3 | test_seen_waiting observed Lock as the same runtime role. The migrator saw NULL for that session's wait event |
| VO-4 | test_denied and test_identity_trigger show owner CREATE in public, identity INSERT without sequence access, a firing migrator trigger and refusal of trigger disabling and replication override |
| VO-5 | test_app_migrator is table owner and grantor. Inherited group grants work, SET ROLE fails, role settings do not transfer. Dump names app_runtime and no test role. See AC-4 issue below |
| VO-6 | mypy 2.4.1 with asyncpg and asyncpg-stubs 0.32.0 covers pool, proxy, transaction, connection and exception attributes. SQL result shapes remain dynamic. No missing stubs encountered, no type ignores or skipped imports |
| VO-7 | docker inspect HostConfig.Tmpfs showed /var/lib/postgresql. Recreating only test left postgres, template0 and template1. Both named databases accepted and UTF8 |
| VO-8 | A conflicting unique insert reached 55P03 at a shortened 200 ms lock timeout. The separate demonstration uses a SHARE table lock |
| VO-9 | Two ordinary pg_dump invocations produced different restrict keys. Fixed key and identical server clients gave byte-identical dumps twice and across servers |
| VO-10 | Installed Docker Desktop UI resources name Port binding behavior and Localhost by default under Settings → Resources → Network. Current effective default is wildcard. No setting changed |

### Acceptance criteria → tests

Test names refer to `tests/integration/` unless marked unit. No remote execution is claimed.

| Criterion | Outcome and evidence |
|---|---|
| AC-1 | Met. tools.compose.image in make lint, test_setup, dev checks above |
| AC-2 | Met. test_unsafe_compose exercises four failing make lint fixtures, test_template_string passes with real Compose |
| AC-3 | Met under C-1 and C-4. Local commands recorded above and CI run 49638946843 built the test database from empty. |
| AC-4 | Met under C-2 and C-5. test_setup, test_database_acl, test_identity_trigger, test_maintenance, test_setup_password, test_setup_repairs_attributes and Mac catalogue snapshots. |
| AC-5 | Met. test_setup and fresh dev sessions |
| AC-6 | Met. ST-13 test_credentials in test_settings.py and four privileged settings cases in test_imports |
| AC-7 | Met. ST-15 test_no_tracked_passwords, test_missing, test_credentials and test_ci_credentials |
| AC-8 | Met. test_dump, test_write_schema, test_validation and make schema cover reproducibility and writing from scratch. |
| AC-9 | Met under C-5. test_database_acl covers the run and scratch databases. test_maintenance verifies both test login roles are denied on postgres and template1. |
| AC-10 | Met under C-6. test_previous reads a populated Git base. test_failure covers nine cases including an older pending migration and empty pg_dump output. test_write_schema checks safe replacement. test_validation and make validate pass. |
| AC-11 | Met. ST-4 test_guard verifies the non-test database and wrong session. test_validation misroutes a connection to a different scratch database. test_drop_guard exercises teardown refusal. |
| AC-12 | Met. ST-13 test_denied and test_identity_trigger |
| AC-13 | Met. test_identity_trigger |
| AC-14 | Met. Unit test_safe_fault, test_driver_error_without_code, test_caller_error, test_commit_and_rollback, test_failed_rollback and test_lost_connection. test_aborted_commit covers C-7 approved on 2026-12-15. |
| AC-15 | Met under C-3. ST-14 test_timeouts, test_pool_limit, test_unreachable and test_silent_server exercise all limits. The idle disconnect supplies no SQLSTATE. |
| AC-16 | Met. test_commit_and_rollback, test_seen_waiting, test_ten_sessions, run_database fixture |
| AC-17 | Met. test_clean with both runtime and migrator blockers |
| AC-18 | Met. make typecheck and VO-6 |
| AC-19 | Met. Service verified in run 49638946843. test_workflow, test_reject_mutation, test_setup, local TEST_CONTAINER run |
| AC-20 | Met. CI runs 49638946843 and 49646368138 passed. ST-15 test_ci_credentials, test_no_tracked_passwords, test_workflow and test_reject_mutation |
| AC-21 | Met. CI runs 49638946843 and 49646368138 passed. test_workflow compares commands with AGENTS.md, validation and integration passed locally |
| AC-22 | All checks performed and listed. Outstanding default binding and inconclusive IPv6 refusals in manual results above |

### Deviations from spec

No new deviations. C-1 through C-6 resolve the earlier sequencing, catalogue, error-code, evidence, maintenance and migration questions. The prior rollback-failure fixture still verifies replacement of the backend. D-2 and the command-interface test changes remain as recorded for the first review. No test was disabled.

### Questions / spec issues

- C-5 worked as specified on PostgreSQL 18.7. Neither privileges on template1 nor a maintenance login were needed to create scratch databases.
- C-7 approved on 2026-12-15. The previously reviewed defect outcome is unchanged.
- The owner-controlled Docker default binding and inconclusive IPv6 probes remain outstanding under AC-22.

### Follow-ups suggested

- Owner to change Docker Desktop's default binding and have the unqualified publish check repeated. Recheck inconclusive IPv6 addresses. Explicit loopback bindings stay in Compose.
- First slice adds fixture loading before upgrade and integrity checks afterwards in tests/migrations.py, and restaurant reload after cleanup in tests/database.py. TASK-003 handles HTTP fault mapping.

### Review responses

#### Code review round 1 — Changes Requested, reviewed at `612f410`

| Finding | Evaluation and action |
|---|---|
| CR-1 | Agreed. Restrict OS error handling to driver operations. Roll back and propagate caller errors unchanged. AC-14 test_caller_error checks object identity and zero rows for both FileNotFoundError and TimeoutError. Pool and connection limit tests still pass. |
| CR-2 | Agreed. AC-4 test_database_acl now reads restaurant_test itself, checking database and migration table ownership and the exact non-owner ACL. DDL probes stay on disposable databases. |
| CR-3 | Agreed. asyncpg's high-level commit discards PostgreSQL's command tag. Data access now checks it explicitly. AC-14 test_aborted_commit catches a duplicate inside the block, observes a defect on exit and verifies zero rows. |
| CR-4 | Agreed. Guard the SQLSTATE prefix check. test_driver_error_without_code verifies a code-less PostgresError yields a defect with no chained exception or marker. |
| CR-5 | Agreed. Check connection state before rollback. Detached proxies raise InterfaceError even on is_closed after backend loss. test_lost_connection and test_timeouts cover disconnections. test_driver_error_without_code also verifies that the word closed on a live connection does not imply unavailability. |
| CR-6 | Agreed. AC-11 test_drop_guard refuses teardown, verifies survival and removes the generated database under the real guard. AC-10 test_failure with base_edit changes only a comment, preserving schema equality, and requires the specific base migration changed cause. |
| CR-7 | Agreed. Probed dbmate 2.39.0 with invalid SQL and a refused loopback connection. Both exited 2. Neither stream contained the URL or password. stderr reported 42601 and connection refused respectively. Show stderr for dbmate, psql and pg_dump after removing PostgreSQL URLs and raw or encoded passwords. test_diagnostics and test_failure verify diagnostics and redaction. |
| CR-8 | Deferred. A shared Compose project name would also let a second checkout recreate the first checkout's services with different credential files. Decide shared checkout behavior separately. |
| CR-9 | Deferred. Keep the specified defect fallback for 53300 pending an explicit overload policy. |
| CR-10 | Deferred. The two supported environments have pinned binaries. Add a platform diagnostic when expanding installer support. |
| CR-11 | Deferred. A private name alone cannot prevent file access. Keep the existing import restriction and server settings tests. Consider a separate boundary for reading credentials with the security design. |

#### Focused authorisation review round 1 at `d518116`

| Finding | Evaluation and action |
|---|---|
| FR-1 | Agreed. The original container loopback probe used trust. Container clients now resolve their own hostname to the container network interface, where the pinned image requires SCRAM. Host application settings stay on 127.0.0.1. test_setup_password gives the runtime a different role's password and requires an authentication failure. Existing login passwords are preserved. |
| FR-2 | Agreed. Setup reasserts the fixed login, inheritance, database creation, superuser, role creation, replication and bypass attributes. The test group stays NOLOGIN with no password. test_setup_repairs_attributes temporarily removes CREATEDB from the test migrator and verifies setup restores it. test_setup checks repeatability. |

#### Focused migration review round 1 at `d518116`

| Finding | Evaluation and action |
|---|---|
| FR-1 | Agreed. C-6 is implemented in the shared dbmate migrate --strict invocation. The early fixture succeeds on empty, then fails against HEAD with version 20200101000000 and the out-of-order diagnostic. Cleanup is verified. |
| FR-2 | Agreed. test_previous sets MIGRATION_BASE to HEAD, runs the real Git reader and compares the first migration byte for byte. The early fixture also exercises that reader during validation. |

#### QA review round 1 at `d518116`

| Finding | Evaluation and action |
|---|---|
| QA-1 | Agreed. test_silent_server completes TCP setup without a PostgreSQL response. A 250 ms connection limit must produce unavailable in a bounded timing window, with a separate five-second pool wait and one-second test deadline. |
| QA-2 | Agreed. test_failure now feeds empty output to the real dump function by substituting its client. The separate validator check remains covered. test_write_schema replaces a stale temporary file with the exact committed bytes and verifies that an empty dump cannot overwrite it. |
