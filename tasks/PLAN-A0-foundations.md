# Foundations slice (milestone A0) — proposed task plan

| | |
|---|---|
| **Status** | Approved, with F-1 changed by the owner. The four task files are in `tasks/`. |
| **Owner** | Claude (main session); the task files are written by `software-architect` |
| **Approved by / on** | Product owner, 2026-12-14 |
| **Last changed** | 2026-12-14 |

The foundations slice is "the project skeleton and the automated quality checks running
against an empty product" (`docs/architecture.md` section 5; workflow, "Automated quality
checks"). It delivers no ordering behaviour. What the owner can see working at the end:
one command starts an empty product that shows the demonstration notice; every quality
check is one command and passes; the database has its three roles; and the product
refuses to start, or to answer, outside its isolation rules.

This plan fixes the split, the order and what each task must prove. Each task's full
specification and numbered acceptance criteria are written in its own task file, from
the approved documents cited, once the owner approves this plan.

## 1. What must exist before each stage

| When | Work | State |
|---|---|---|
| **Before foundations implementation** | This plan approved, and the four task files written and made `Ready` | To do |
| | Docker Desktop installed and its terms accepted (Q-024 AS-8) | The owner's own action |
| | The owner's authorisation for the first push and pull request, after checking the included Actions usage and spending controls (section 5, F-1) | The owner's action |
| **Before A1** (menu and cart) | The first slice's task plan, from the approved data model, API contract and UI design | To do — no further design document is needed |
| | A testing-strategy note only if the task plans leave a gap: test obligations already live in `docs/architecture.md` section 8.4, `docs/data-model.md` sections 6.12 and 9.6 and `docs/security.md` section 18 | Not planned as a separate document |
| **Alongside development** | Hidden and frozen dashboard tab behaviour (AS-7; Q-025 item 3) — validated at A2 in part, A4 in full | Open design obligation |
| | The provisional timeouts of SD-3, validated against the tests | Provisional |
| | Voice plan decisions (Q-022, Q-023); legal questions (Q-002 to Q-007); the Stage C wording (Q-025 item 8) | Deferred; none affects A0 to A2 |
| **Before A3** (the assistant) | AI provider evaluation; `docs/ai-design.md` and the Group 4 decision records (orchestration, tool calling, guardrails, evaluation) | To do — High effort |
| | AS-5 and AS-6 (the read-back's figures; the fixed confirmation test); F-10 (a card number typed into chat against NFR-030.2) | Open |

## 2. The four tasks

Order: TASK-001 → TASK-002 → TASK-003 → TASK-004. Each is small enough to implement and
review in one sitting.

| Task | Delivers | Depends on | Review level |
|---|---|---|---|
| **TASK-001** Project skeleton and quality checks | The repository layout of the modular monolith (ADR-0002) with an engine package, a web-adapter package and a front-end project, all empty of behaviour; pinned tools and both lock files; every quality check as one command in `AGENTS.md`; the import contract; the GitHub Actions workflow | — | Standard |
| **TASK-002** Database, roles and migration pipeline | Docker Compose with the development and test servers; the role set-up command; the two credential files and three settings objects; dbmate with a first migration; the migration check; the destructive-operation guard; the test harness for real-PostgreSQL and concurrency tests | TASK-001 | Standard + focused: database migration; authentication or authorisation (database privileges) |
| **TASK-003** Server shell, request pipeline and isolation | The one start command that owns the listening socket; fail-closed start-up in ordinary mode; the request pipeline (`Host` check, request identifier, size limit); the single exception boundary and the engine fault type; the one error shape; the application log; one empty page with the demonstration notice, built by Vite and served by FastAPI | TASK-002 | Standard + focused: authentication or authorisation (every entry point) |
| **TASK-004** Phone-check mode and the iPhone verification | The phone-check mode of architecture section 8.3 (one address, one client, the diner allow-list); the checklist and its record; the on-device confirmations | TASK-003 | Standard + focused: authentication or authorisation |

### TASK-001 — Project skeleton and quality checks

- **Scope.** Python 3.14 project managed by uv; FastAPI, Pydantic, asyncpg declared; React, TypeScript and Vite project; Ruff, mypy (strict, Pydantic plug-in), Import Linter, pytest with pytest-asyncio, Vitest, the TypeScript compiler, Playwright with the accessibility check; front-end lint and format (the open flag of architecture section 8.5 — settled in this task, with the reason recorded); `.gitignore` covering both credential files; committed example files with placeholders; the Commands section of `AGENTS.md`.
- **Out of scope.** Any table, route, screen or engine command.
- **Acceptance criteria, in outline.**
  - Each check — unit tests, integration tests, lint, type check, migration validation — is one command, recorded in `AGENTS.md`, and passes on an empty product (workflow, "Automated quality checks").
  - The import contract fails when an adapter imports the database driver or anything of the engine but its command interface, and passes otherwise; the test package is exempt (ADR-0002; architecture sections 8.1 and 8.5).
  - Installs use the locked forms; both lock files are committed; every tool version is pinned (architecture section 8.5; `docs/security.md` section 1).
  - The same commands run in GitHub Actions on pull requests to `main`, pushes to `main` and by hand; least-privilege permissions; superseded runs cancelled; nothing deploys (workflow; F-1).
- **Tests.** One deliberately failing fixture per check, showing that the check can fail; the import contract's two cases.

### TASK-002 — Database, roles and migration pipeline

- **Scope.** PostgreSQL 18 in Docker Compose: two servers published on `127.0.0.1:5432` and `127.0.0.1:5433` only, image pinned by tag and digest, `log_error_verbosity = terse` (ADR-0004; `docs/security.md` section 3). The repeatable role set-up command creating `app_migrator` and `app_runtime` and their test twins, with the three timeouts on the runtime roles only (ADR-0013; SD-3). The application's credential file and the tools file; a server settings object that reads only the first; a tools settings object; a tests-only settings object (architecture section 8.3, AS-9). dbmate at a pinned version, run as `app_migrator`; the first migration; the schema dump. The guard of `docs/data-model.md` section 9.5. The test harness of sections 6.12 and 9.6: one database per run built from migrations, tests that really commit, clean-up, helper connections, a pool of at least ten.
- **Out of scope.** The data model's ordering tables (they arrive with the first slice); the loader's reference menu; the reset.
- **Acceptance criteria, in outline.**
  - Four set-up steps, each one command: start the servers, create the roles, migrate, and (from the first slice) load (architecture section 8.5).
  - Migrations apply to an empty database and to one at the previous version; the first act is a migration and schema dump proven against PostgreSQL 18 (workflow; `docs/data-model.md` section 9.2).
  - ST-4: the guard refuses a development port, a wrong database name and a wrong role.
  - ST-13: as `app_runtime`, altering a table, `TRUNCATE` and setting `session_replication_role` are refused; the server's settings object cannot yield a migrator, administrative or test credential.
  - ST-14: a statement held past each timeout ends as the engine's *unavailable* fault, leaves nothing behind, and the next command on the pool succeeds.
  - ST-15: no tracked file holds a credential value; both files are ignored; a missing variable stops start-up naming the variable and no value.
  - ST-3, manual and recorded: both ports listen on loopback only.
  - The harness can hold one session waiting on another's lock and show it waiting — the technique the first slice's 34 concurrency tests need — with no hook, flag or delay in engine code (`docs/data-model.md` section 6.12).
- **To confirm and record.** How role-level timeouts are applied; whether a helper of one role can see another role's wait state.

### TASK-003 — Server shell, request pipeline and isolation

- **Scope.** The start command that reads the address from settings, refuses a wildcard or non-loopback address, binds `127.0.0.1` exactly, lists its own listeners and serves only if the list is as expected (SD-2). The pipeline applied before routing to everything served. The engine fault type and the outermost boundary; debug off in every mode; the framework's validation, not-found and method replies replaced by the one problem shape (`docs/api.md` section 3). One named application log obeying A-1 to A-5 and L-1 to L-3. The Vite development server bound to loopback; the built page served by FastAPI with ● "Demonstration — not a real restaurant. No food will be prepared." (NFR-020.1).
- **Out of scope.** The cookie, any `/api/diner` or `/api/staff` route, the streams — all first slice.
- **Acceptance criteria, in outline.**
  - ST-1: the product refuses to start on a wildcard address, and stops when the listener check fails or cannot be made.
  - ST-2: a request with a foreign `Host` is refused — page, API address and unknown address alike.
  - ST-11: a provoked fault returns the problem body with a request identifier and no stack trace, SQL or constraint detail; the log line carries the SQLSTATE and constraint name and none of the driver's message text.
  - An unknown address answers 404, a wrong method 405, an oversized body 413 — also without a `Content-Length` — and an undeclared body 415, each in the one shape.
  - The page loads with the notice in Chrome; an automated accessibility check reports no critical or serious issue (NFR-015.4).
- **To confirm and record.** Uvicorn's handling of a pre-bound socket; whether it reports the accepting socket's address per request; how its own error logger is kept from writing a traceback; what `Host` the backend receives through Vite's proxy; FastAPI's documentation-page addresses and that they are off or refused.

### TASK-004 — Phone-check mode and the iPhone verification

- **Scope.** The mode exactly as approved in architecture section 8.3: one phone-link address plus loopback; one client address; the diner allow-list decided by the accepting address, never by `Host`; refusal to start while another network interface is up; its own check log. The checklist and its record form.
- **Out of scope.** Any trial participant, any public address, any tunnel.
- **Acceptance criteria, in outline.**
  - Automated: on the phone-link address `/staff`, staff API addresses and the documentation page are refused; a second client address is refused; the mode stops if a check fails.
  - ST-16, manual, with the owner at the iPhone: the checklist passes and is recorded — the page opens in Safari at 360 pixels wide; the dashboard does not; the database ports are refused at the phone-link address.
  - Recorded findings, not assumed: whether the iPhone reaches the Mac over USB or hotspot; whether hotspot devices can reach one another.
- **Carried to the first slice**, because they need the cookie or the screens: Safari's cookie persistence (`docs/api.md` section 2) and the four on-device checks of `docs/ui-design.md` section 8.
- **Needs the owner.** The manual steps are the owner's to perform; nothing here contacts anyone or leaves the Mac and the owner's own phone.

## 3. Completion

Each task is complete under the workflow's definition of done: every acceptance
criterion met and covered by an automated test, or by the documented manual check named
above; the quality checks passing on the reviewed commit; the required reviews passed;
implementation notes complete, with every "to confirm and record" item answered.

The slice is ready for the owner's acceptance when all four are `Done` and the first
security test record (SD-4) is filled in from the automated results, with ST-3 and ST-16
as its only manual entries.

## 4. Requirements and traceability

Foundations work traces to non-functional requirements and accepted records, not to
functional requirements: NFR-012, NFR-015.4, NFR-020.1, NFR-033; ADR-0002 to ADR-0006,
ADR-0011 and ADR-0013; the workflow's automated quality checks. Each task file cites
them per acceptance criterion. Nothing in this slice implements a `REQ`.

## 4a. Future cloud work — not part of this slice

The owner has decided that cloud infrastructure, when there is any, is described with
Terraform (ADR-0014, 2026-12-14). It is work for before an external pilot and is listed
in `HANDOFF.md`. TASK-001 to TASK-004 need no Terraform and no cloud credential, and no
check of theirs depends on either. The CI workflow of TASK-001 stays read-only and
secret-free; Terraform's formatting and validation checks are added when files exist
under `infra/terraform/`, and deployment will use a separate workflow file.

## 5. Decisions

| ID | Decision | Options | Outcome |
|---|---|---|---|
| F-1 | **Continuous integration.** | — | **Decided by the owner, 2026-12-14 — changed from the recommendation:** GitHub Actions from the beginning, beside the local checks. TASK-001 delivers the first working workflow and each later task extends it. Triggers: pull requests to `main`, pushes to `main`, manual. Feature branches and pull requests; no direct push to `main`; no paid usage; remote pushes and repository settings need the owner's explicit authorisation. The proposed branch protection is in TASK-001 for the owner's approval |
| F-2 | **Four tasks, in this order** | — | **Accepted by the owner, 2026-12-14** |
| F-3 | **TASK-004 needs the owner at the iPhone** | — | **Decided by the owner, 2026-12-14:** it stays in the foundations slice |

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-14 | Initial proposal, written by the main session after the architecture's approval. | — |
| 2026-12-14 | **Approved** with F-1 changed: GitHub Actions from the beginning, pull requests, no direct push to `main`. F-2 and F-3 as proposed. | Product owner, 2026-12-14 |
| 2026-12-14 | Section 4a added: a reference to the future cloud work of ADR-0014. No task changes. | Product owner, 2026-12-14 |
