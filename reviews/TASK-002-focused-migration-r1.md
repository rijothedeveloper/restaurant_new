# TASK-002 — Focused: database migration review, round 1

| | |
|---|---|
| **Task ID** | [TASK-002](../tasks/TASK-002-database-roles-and-migration-pipeline.md) |
| **Review type** | Focused: database migration |
| **Round** | 1 (full) |
| **Reviewer** | code-reviewer |
| **Review date** | 2026-12-14 |
| **Branch** | `task/TASK-002-database-roles-and-migration-pipeline` |
| **Base commit** | `6b04d335a26252f3229fc1fb4737594600570fa3` |
| **Reviewed commit** | `d51811681705540e4ec45e15c6b5eca9335a668b` |
| **Verdict** | Approve with notes |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

The branch was checked out and did not move during the review. The last implementation commit is `a3a6aee7854bfa2fc540d8a31cc7343a23d92840`; `d518116` changes only the task file. The working tree held two untracked files, `reviews/TASK-002-code-review-r1.md` and `-r2.md`; I did not read them. Nothing in the repository was modified.

## Summary

I reviewed the migration area only: the first migration, `db/schema.sql`, the dbmate pin and invocation, the dump step, the migration check, its guard and scratch-database handling, and its wiring into `AGENTS.md`, the Makefile and CI. The migration pipeline does what the task and `docs/data-model.md` §9.1, §9.2 and §9.5 require, and every claim I tested held on the real test server. There are no Blocker or Major findings. The two Minor findings are gaps in what the check proves, and they start to matter when the second migration arrives: a new migration older than one already on the base passes unnoticed, and the code that reads the base's migrations from Git has no automated test.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 2 |
| Note | 3 |

## Reviewed against

- Task: TASK-002 specification, Behaviour items 6 and 7, "Database changes", the error-handling table, AC-3, AC-4 (the "no migration creates a role" part), AC-8, AC-10, AC-11 (the migration-check part), AC-19 and AC-21 (the migration steps), VO-1, VO-9. Status `In Review`.
- Requirements: no `REQ`; workflow "Automated quality checks" (database migration validation).
- Specs: `docs/data-model.md` §9.1, §9.2, §9.5, §9.6 points 1 and 10 (Approved 2026-12-13); `docs/architecture.md` §8.5 (Approved 2026-12-14); `docs/security.md` §4 (Approved 2026-12-13).
- ADRs: ADR-0004 items 6 and 7, ADR-0005 rule 5, ADR-0013 rules 1, 6 and 7 (all Accepted).

## Test results

All run locally at the reviewed commit, with the pinned uv 0.13.15 first on `PATH` and both Compose servers running. No GitHub Actions run exists for this commit, because no push is authorised, so the CI behaviour of the workflow is not verified by execution.

| Check | Command or CI run | Result |
|---|---|---|
| Unit tests | `make unit` | Exit 0 (Python and frontend passed) |
| Integration tests | `make integration` | Exit 0 — 142 passed in 19.52 s |
| Lint | `make lint` | Exit 0 |
| Type check | `make typecheck` | Exit 0 |
| Migration validation | `make validate` (base = local `main`, which has no migrations) | Exit 0 |
| Migration validation, real base files | `MIGRATION_BASE=HEAD make validate` (reads the migration from Git objects) | Exit 0 |
| Build | `make build` | Not run — outside this focus area |
| Schema write | `make schema` | Not run — it rewrites a tracked file; equality with a fresh dump was checked through `make validate` and the probes below |

Read-only probes of my own, run from the scratchpad against the test server through the project's guard and scratch-database helper, each on a temporary copy of `db/`:

| Probe | Result |
|---|---|
| A new migration whose version is older than a migration already on the base | The check **passes** (see FR-1) |
| A migration with no `-- migrate:down` | Fails: "empty database migration failed", with dbmate's own message |
| A migration that fails without a transaction (`transaction:false`, division by zero) | Fails, naming the step and SQLSTATE 22012 |
| Scratch databases left after all probes, failing ones included | None; only `restaurant_test` carries the test prefix |
| Fresh dump of `restaurant_dev` and of `restaurant_test` against the committed `db/schema.sql` | Byte-identical for both |
| `schema_migrations` and the `public` schema's privileges on both servers | Version `20261215011852`; `{pg_database_owner=UC/pg_database_owner,app_runtime=U/pg_database_owner}` on both |
| `dbmate migrate`, `rollback`, `migrate` in a scratch database | All exit 0; rollback restores PostgreSQL 18's default (`=U/pg_database_owner`) and empties `schema_migrations`; re-apply works |
| dbmate pin | Installed binary reports 2.39.0 and matches the macOS arm64 SHA-256 in `tools/dbmate.py`; the upstream Linux amd64 release asset, downloaded now, matches the Linux SHA-256 |

## Requirement coverage

Migration-related criteria only.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-3 (migration commands) | architecture §8.5 | Partly | `AGENTS.md` Commands; `Makefile` targets `migrate`, `migrate_test`, `schema`, `validate` | The commands exist and work. The order stated in the criterion is Codex's open question 1, a spec matter outside this area |
| AC-4 (no migration creates a role) | ADR-0013 rule 6 | Yes | `db/migrations/20261215011852_public_schema_privileges.sql`; `compose.yaml` mounts no init script | |
| AC-8 | ADR-0005 rule 5; ADR-0004 item 6 | Yes | `tools/database.py:134-166`; `tools/dbmate.py`; `tests/integration/test_privileges.py:176-182`; my dump comparisons | `--env` names the setting, `--env-file` is the null device, the child's environment holds only that one variable, `--no-dump-schema` is set |
| AC-10 | workflow; data model §9.2 | Yes | `tests/migrations.py:30-69`; `tests/integration/test_migrations.py:22-98`; my probes | All five failing fixtures, plus two extra, fail with the step named; scratch databases are dropped on failure. See FR-1 and FR-2 for what the check does not prove |
| AC-11 (migration check cannot run without the guard) | data model §9.5 | Yes | `tests/database.py:48-68`; `tests/integration/test_migrations.py:86-122` | The guard runs on the control connection before `CREATE DATABASE` and again before `DROP DATABASE` |
| AC-19, AC-21 (migration steps in CI) | F-1; workflow | Not verified by execution | `.github/workflows/ci.yml:55-62`; `tests/integration/test_workflow.py:124-151` | The wiring reads correctly: `make validate` is its own named step, unchanged from `AGENTS.md`, with the base taken from the pull request's base commit or the previous `main` commit, and full history fetched. No CI run exists yet |

## Findings

### FR-1 — A new migration older than one already on the base passes the check · Minor

- **Location:** `tools/database.py:138-149` (the dbmate call); `tests/migrations.py:56-61` (step 2)
- **Reference:** `docs/data-model.md` §9.1 ("in version order"), §9.2 step 2; AC-10
- **What:** dbmate applies any pending migration regardless of its position unless told otherwise. I gave the check a base holding `20261215011852_…` and a branch adding `20200101000000_early.sql`; it passed. On an empty database the early file runs first; on a database already at the base version it runs last.
- **Why it matters:** `db/schema.sql` is built in the first order, while the development database would be migrated in the second. For most migrations the result is the same, but when the two files touch the same object it is not, and the check exists to catch exactly that difference before it reaches kept data. It becomes possible as soon as a branch with a migration outlives another merge.
- **Suggested direction:** dbmate 2.39.0 has `migrate --strict`, which fails when migrations would be applied out of order. Using it in the shared `migrate` function would cover the check and `make migrate`. Alternatively, compare a dump taken after step 2 with the committed schema file. If neither is wanted, justify it and let the architect state the rule (see spec issue S-1).

### FR-2 — The code that reads the base's migrations from Git has no automated test · Minor

- **Location:** `tests/migrations.py:14-27`; `tests/integration/test_migrations.py:49-54` and `:61-64`
- **Reference:** AC-10 ("a new migration that does not apply to the base's schema"); Behaviour item 6, step (2)
- **What:** Both fixtures that exercise step 2 (`upgrade`, `base_edit`) replace `previous()` with a stand-in. The real function runs only in `test_validation`, where `main` has no migrations and it returns nothing. Nothing tests `git ls-tree`, `git show`, or the `MIGRATION_BASE` variable against a base that actually contains files.
- **Why it matters:** If this function ever returned nothing by mistake, step 2 would quietly become "apply everything to an empty database" and still pass. A safety check that can fail open should have a test that would notice. I ran `MIGRATION_BASE=HEAD make validate` by hand and it read the file correctly, so the code is right today; the gap is that nothing guards it.
- **Suggested direction:** One test that points `MIGRATION_BASE` at a commit known to contain the first migration and asserts the files `previous()` wrote, or a small temporary Git repository built in the test. No change to the function is needed.

### FR-3 — "base migration changed" is also reported when the branch is merely behind `main` · Note

- **Location:** `tests/migrations.py:62-69`
- **Reference:** `docs/data-model.md` §9.1 ("never edited"); AC-10 (names the step)
- **What:** The check treats a base migration that is missing from the working tree the same as an edited one, and reports both as "previous schema migration failed", caused by "base migration changed". Locally, a branch that has not yet taken a migration newly merged to `main` gets this message although nothing was edited. Refusing is the safe behaviour; only the wording misleads. A distinct message for "missing on this branch — bring the branch up to date" would save the owner a puzzled half hour.

### FR-4 — The down part is not exercised by any check · Note

- **Location:** `db/migrations/20261215011852_public_schema_privileges.sql:5-7`
- **Reference:** `docs/data-model.md` §9.1 (down parts are for stepping back during development)
- **What:** No specification asks for a rollback test, and none exists. I ran `rollback` in a scratch database: it restores PostgreSQL 18's default privileges on `public` exactly and re-applies cleanly. This is recorded so the owner knows it was checked once by hand; when down parts start dropping tables, the "would destroy data" comment rule of §9.1 is the control.

### FR-5 — The schema file embeds the exact server build · Note

- **Location:** `db/schema.sql:7-8`
- **Reference:** AC-8 (byte-identical dumps); ADR-0004 item 1
- **What:** The dump header carries `18.7 (Debian 18.7-1.pgdg13+5)`. That is correct and reproducible while the image digest is pinned, and Compose and CI use the same digest. The consequence to remember: any change of the pinned image must run `make schema` in the same change, or the check fails on step 3 with no schema change in sight.

## Review level and scope check

The task names database migration as a focus area, and the diff contains a migration, so the level is right. Within this area I found no file the task does not account for and no undeclared deviation. The byte comparison of base migrations is an addition to the three specified steps; it is declared in the implementation notes and enforces §9.1's "never edited". The diff also touches database privileges and credentials, which the task already names for its own focused review; I did not review them. The places left for the first slice (fixture load before the upgrade, integrity check after it, reload after clean-up) are marked at `tests/migrations.py:60` and `tests/database.py:91` and stated in the notes, as the task requires.

## Spec issues

- **S-1 — Out-of-order migrations are not addressed.** §9.1 says dbmate applies files "in version order", and §9.2 does not say what the check should do when a new file sorts before one already applied. FR-1 shows the consequence. The architect should state the rule (refuse, or allow with a dump comparison after step 2) so the fix is specified, not improvised.
- **S-2 — Blanket grants are caught only by reading.** A probe migration with `GRANT ALL ON ALL TABLES IN SCHEMA public TO PUBLIC` passes the check. ADR-0013 rule 1 forbids blanket privileges, but no document asks the check to enforce it; the schema file records privileges, so the focused migration review is the control. Stated so the owner knows where that rule is actually enforced.

Codex's open questions 1 to 5 in the task file are not migration matters and are not assessed here.

## Worth learning from

- **`migrate`, not `up`.** dbmate's `up` creates the database if it is missing; `migrate` does not. Using `migrate` means a mistyped database name fails, where `up` would quietly create an unguarded database.
- **A sealed environment for the tool.** dbmate is started with one environment variable and its `.env` reading pointed at the null device. It cannot pick up a stray `DATABASE_URL` from the shell, which is the usual way a migration lands on the wrong database. The password travels in that variable and not on the command line, where a process list would show it.
- **The dump comes from the server's own `pg_dump`** with a fixed `--restrict-key`. PostgreSQL 18's dump otherwise writes a random key on each run, which would make "committed file equals fresh dump" impossible to check.
- **The guard runs twice on the connection that does the damage** — before creating and before dropping a scratch database — and a test proves that a refusal at teardown leaves the database alone.

Relevant paths: `/Users/rijogeorge/logicshades/restaurant-ai/db/migrations/20261215011852_public_schema_privileges.sql`, `/Users/rijogeorge/logicshades/restaurant-ai/db/schema.sql`, `/Users/rijogeorge/logicshades/restaurant-ai/tests/migrations.py`, `/Users/rijogeorge/logicshades/restaurant-ai/tests/database.py`, `/Users/rijogeorge/logicshades/restaurant-ai/tools/database.py`, `/Users/rijogeorge/logicshades/restaurant-ai/tools/dbmate.py`, `/Users/rijogeorge/logicshades/restaurant-ai/tests/integration/test_migrations.py`, `/Users/rijogeorge/logicshades/restaurant-ai/.github/workflows/ci.yml`. My probe scripts are outside the repository, in `/private/tmp/claude-501/s/098181174388/scratchpad/probe/`.
