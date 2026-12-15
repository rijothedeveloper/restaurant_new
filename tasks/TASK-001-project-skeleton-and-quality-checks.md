# TASK-001: Create the project skeleton, the one-command quality checks and the first GitHub Actions workflow

| Field | Value | Set by |
|---|---|---|
| **Status** | Reviewed (2026-12-14) — no criterion outstanding; see "Run evidence verified by Claude" | Claude: Draft, Ready, Changes Requested, Reviewed · Codex: In Progress, In Review, Done |
| **Slice** | A0 — Foundations | Claude |
| **Requirements** | No `REQ` — foundations work implements no functional requirement (`tasks/PLAN-A0-foundations.md` section 4). NFR-020 (fictional data only, as it applies to test data). Every other criterion traces to an accepted ADR (ADR-0002, ADR-0003, ADR-0005, ADR-0006), to the workflow's automated quality checks, to an approved document section, or to the owner's decision F-1 of 2026-12-14 (continuous integration from the beginning) | Claude |
| **Architecture documents** | docs/architecture.md §2 (the one dependency rule), §8.4, §8.5 (development tools, pinned dependencies, compatibility, the two flags); docs/security.md §1 (pinned versions), §8 (T2 row: scanning is not Stage A), §12; docs/workflow.md "Automated quality checks", "Production and real-world actions"; ADR-0002, ADR-0003, ADR-0005 rule 1, ADR-0006 | Claude |
| **Depends on** | — | Claude |
| **Review level** | Standard | Claude |
| **Focused review** | None | Claude |
| **Created** | 2026-12-14 | Claude |
| **Ready on** | 2026-12-14 | Claude |
| **Branch** | `task/TASK-001-project-skeleton-and-quality-checks` | Codex |
| **Reviewed commit** | `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3` | Claude |
| **Merge commit** | `b7eaebdcb98d20f1f5875947a6b785df60400c8a` | Codex |

_The header is shared: each system updates the fields in its "Set by" column. Below it,
the specification belongs to Claude and the implementation notes belong to Codex._

**Recommended reasoning effort for Codex:** Medium — no business rule and no data, but two parts deserve care: the import contract, which every later task leans on, and the workflow's permissions, triggers and pins, which are cheap to get subtly wrong.

## Objective

A repository in which every quality check is one command that passes on an empty product and visibly fails when it should, locally and in GitHub Actions — so that every later task is built inside working checks, and the owner can see continuous integration running from the first commit of application code.

## Context

No application code exists. The stack is decided: one application made of an ordering engine and adapters (ADR-0002), Python 3.14 with FastAPI and Pydantic 2 (ADR-0003), PostgreSQL 18 reached with asyncpg (ADR-0004, ADR-0005), React and TypeScript built by Vite and served by the backend (ADR-0006). The development tools are proposed in `docs/architecture.md` §8.5, which says this task "fixes them, pins exact versions, and records each check as one command in the Commands section of `AGENTS.md`".

This is the first of four foundations tasks (TASK-001 → TASK-002 → TASK-003 → TASK-004). It delivers no behaviour: no route, no table, no screen, no engine command. TASK-002 adds the database, TASK-003 the server and the first page, TASK-004 the phone-check mode. Each of them extends the workflow file this task creates.

On 2026-12-14 the owner approved the foundations plan with one change: GitHub Actions is used from the beginning, with the requirements quoted under "The GitHub Actions workflow" below. The repository is hosted on GitHub and is public.

## Implementation scope

- A Python 3.14 project managed by uv, with the runtime dependencies declared (FastAPI, Pydantic 2, Uvicorn, asyncpg) and the development tools (Ruff, mypy with Pydantic's plug-in, Import Linter, pytest, pytest-asyncio).
- Three Python packages, empty of behaviour: the **ordering engine** (with a place for its command interface, its data-access modules and its transaction helper, so that the import contract can name them), the **web adapter**, and the **test package**.
- A front-end project: React, TypeScript, Vite, npm; Vitest; the TypeScript compiler as a check; lint and format (the open flag — settled here); Playwright and its accessibility-check package declared and pinned, first used in TASK-003.
- The import contract of ADR-0002 as Import Linter contracts, run by the lint check.
- One command per check, recorded in the Commands section of `AGENTS.md`.
- `.gitignore` rules and committed example files for the two local credential files.
- The first GitHub Actions workflow, and a test of the workflow file's structure.

## Out of scope

- Any table, migration, route, screen, engine command, settings object or log — TASK-002 and TASK-003.
- Docker Compose, PostgreSQL, dbmate, the migration-validation command — TASK-002. Its row in `AGENTS.md` stays marked "TASK-002". In this task's check results it is recorded as not applicable, because there are no migrations (workflow: "whenever a change includes migrations").
- Any browser test and the download of browsers — TASK-003.
- A dependency audit, a secret scanner, a workflow linter or any other new tool or service. `docs/security.md` §8 and §12 place dependency and secret scanning at tier T2 (before an external pilot). "Security checks" in Stage A means the automated security tests ST-n as they arrive, and locked installs.
- Applying branch protection or changing any repository setting — the owner's action (see "Proposed branch protection").
- Type generation from the OpenAPI document (ADR-0011 rule 7) — it has nothing to generate until the first `/api` route; first slice.

## Specification

### Behaviour

**1. Tools and versions.** Use the tools of `docs/architecture.md` §8.5's table. Pin each at the version listed there or a newer release of the same major line; a version below the one listed, a different tool, or a package that does not support Python 3.14 or Node 26 is a spec issue, not a substitution. Pin the exact Python 3.14 release, the uv version, and the Node 26 release in files the tools read, so that a developer machine and CI resolve the same ones. Record the full table of pinned versions in the implementation notes, with what was checked for each (the compatibility column of §8.5, re-checked at the pinned version).

**2. Locked installs.** Both lock files — uv's and npm's — are committed. The install command uses the locked forms only: it installs exactly what the lock files say and fails if a lock file disagrees with its manifest; it never re-resolves.

**3. The packages.** Names and layout are Codex's, recorded in the implementation notes. What is binding is the boundary between them (item 5).

**4. The checks — one command each.** Record them in the Commands section of `AGENTS.md` (the only part of that file Codex edits):

| Check | Must cover |
|---|---|
| Install dependencies | Both languages, locked |
| Unit tests | pytest's unit set and Vitest. A *unit test* needs nothing outside its own process |
| Integration tests | pytest's integration set. An *integration test* needs something outside its process: a tool run as a subprocess, the repository's own files or Git state, and from TASK-002 PostgreSQL |
| Lint | Ruff's lint rules, Ruff's format check (reporting, not rewriting), the Import Linter contracts, and the front-end lint and format check |
| Format | Applies formatting; not a check |
| Type check | mypy in strict mode with Pydantic's plug-in over all Python packages, and the TypeScript compiler in check-only mode |
| Build the screens | Vite's production build |

Each command exits non-zero on any failure, and exits non-zero rather than passing when it finds nothing to check (for example, zero tests collected). Whatever wraps the commands must already exist on macOS and on the runner, or be installed by the locked install. The rows "Run the app locally", "Apply database migrations" and "Validate database migrations" are left for the tasks that build them, each marked with its task.

Add to the same section a short table **"Checks not run in CI"** — check, why it cannot run on a Linux runner, who performs it, where the result is recorded. It has no entry yet; TASK-002 to TASK-004 add theirs.

**5. The import contract** (ADR-0002 rules 1 to 3; ADR-0005 rule 1; architecture §8.5, "made exact"). Written as Import Linter contracts and run by the lint command:

1. The engine imports nothing from the web adapter, and nothing from the web framework or its server (FastAPI, Starlette, Uvicorn).
2. The database driver (asyncpg) is imported only by the engine's data-access modules.
3. The web adapter imports only the engine's command interface — never its data-access modules, never its transaction helper.
4. The test package is exempt from rule 2: it opens driver connections of its own (architecture §8.4).

The rule "no AI library in the engine" has no library to name yet and is added at A3; the rule "the server's code never imports the tools settings" is added by TASK-002 with those settings.

**6. Proof that each check can fail.** For each of these, a committed fixture that violates the rule and an automated test showing the check reports it: a Ruff lint rule; Ruff's format check; mypy strict (including one error only the Pydantic plug-in reports, proving the plug-in is active); each case of the import contract (acceptance criterion AC-5); the front-end lint (one React rule and one accessibility rule); the TypeScript check. The fixtures are checked by the same configuration as the real code — not by a copy that could drift — and are excluded from the ordinary run so that the ordinary run passes.

**7. The front-end lint and format flag** (architecture §8.5, flag 1). Settle it here: option (a) Biome with TypeScript as an ordinary install gives it, if Biome reports the React-rule and accessibility-rule fixtures of item 6; otherwise option (b), TypeScript held at the newest 6.0 release with ESLint and typescript-eslint. Record the decision, the versions, and the evidence.

**8. Credential files.** Two local files are used from TASK-002 (ADR-0013 rule 5): the application's file, `.env`, and the tools file, `.env.tools`. In this task: `.gitignore` ignores both and keeps their committed examples, `.env.example` and `.env.tools.example`; the examples exist and hold no value that is not an obvious placeholder (their variables are added by TASK-002).

**9. The GitHub Actions workflow.** One workflow file, `.github/workflows/ci.yml`, named `CI`, with **one job whose identifier and name are both `checks`**. The owner's requirements, quoted from the approval of 2026-12-14, and what each means here:

| Owner's requirement | In the workflow |
|---|---|
| "Use standard Linux runners" | A standard GitHub-hosted Ubuntu label. Never a larger runner, never self-hosted |
| "Run automatically on pull requests targeting main" / "on pushes to main" / "Support manual workflow execution" | Exactly three triggers: `pull_request` limited to the base branch `main`; `push` limited to `main`; `workflow_dispatch`. No path filters — a required check that is skipped by a filter stays pending and blocks merging (GitHub's documentation, read 2026-12-14). Never `pull_request_target` |
| "Avoid duplicate workflow runs" | Follows from the triggers: a commit pushed to a task branch with an open pull request starts one run, not two; a merge to `main` starts one |
| "Cancel superseded pull request runs" | A concurrency group per pull request, cancelling the run in progress when a newer commit arrives. Runs on `main` are never cancelled |
| "Use dependency caching where appropriate" | uv's cache keyed on its lock file; npm's keyed on its lock file |
| "Apply least-privilege GitHub Actions permissions" | A top-level `permissions` block granting `contents: read` and nothing else; no job widens it. Every action is referenced by a full commit SHA, with its version in a comment, and comes from GitHub (`actions/…`) or from uv's publisher |
| "Use isolated disposable test databases" / "Never use local development database credentials" | This task starts no database. The workflow holds no credential, refers to no repository secret, and its structure test (item 10) already refuses a literal password, so TASK-002 can only add its database with credentials that exist for one run |
| "Keep local and CI quality commands consistent" | Every check step runs a command recorded in `AGENTS.md`, unchanged. The workflow contains no tool invocation of its own for a check |
| "Document checks that require physical Mac or iPhone verification separately" | The "Checks not run in CI" table of item 4 |
| "Use GitHub-hosted runners only for automated testing with fictional test data" | No fixture or test contains a real person's or a real business's details (NFR-020) |
| "Do not deploy the application" | No step deploys, publishes, releases, uploads outside the run, or writes to the repository |
| "Do not authorize paid GitHub Actions usage" | Standard runners only; a job time limit of at most 15 minutes; no paid action or service |

The steps, in this task: check out; install uv, the pinned Python, the pinned Node; install dependencies (locked); then, each as its own named step — lint, type check, unit tests, integration tests, build the screens. A failing check does not stop the later checks from running, so one run reports every failure; the job fails if any step failed.

**10. A test of the workflow file.** An automated integration test reads `.github/workflows/ci.yml` and fails if any of these stops being true: the triggers are exactly the three above; the top-level permissions are exactly `contents: read`; the job is named `checks`; the runner label is a standard Ubuntu one; every `uses:` is pinned to a 40-character commit SHA; a concurrency group and a job time limit exist; no `secrets.` reference and no literal value for a password or connection variable appears; no `pull_request_target`. Why a test: later tasks edit this file, and this keeps a later edit from quietly widening it.

**11. Proposed branch protection — specification text for the owner's approval. Codex does not apply it.** For the branch `main`, as a branch protection rule or an equivalent ruleset:

- Require a pull request before merging; required approving reviews: **0** (a solo developer cannot approve their own pull request).
- Require status checks to pass: **`checks`**. That is the only status check this workflow reports, in every foundations task — later tasks add steps to the job, not jobs — so the rule does not change as the slice proceeds.
- Require the branch to be up to date with `main` before merging.
- Block force pushes. Block deletion.
- Recommended: do not allow administrators to bypass the rule, so that "nothing is pushed directly to `main`" is enforced and not remembered. The cost: an emergency fix also needs a pull request.
- Optional, in the repository's Actions settings: default workflow permissions read-only; approval required before workflows run on pull requests from outside contributors (the repository is public).

GitHub offers a status check for selection only after it has reported once, so the order is: the first authorised run (AC-17), then the owner applies the rule. Not verified against GitHub's documentation: that the check's name is the job's name — the owner confirms the name shown on the first run before making it required.

### Database changes

None.

### API contracts

None.

### Business rules

None. No ordering rule is implemented by this task.

### Error handling

| Condition | Response | State afterwards |
|---|---|---|
| A lock file disagrees with its manifest | The install command fails and names the file | Nothing installed from a re-resolved set |
| A check finds a violation | The command exits non-zero and prints the tool's report | No file rewritten (only the Format command rewrites) |
| A check finds nothing to check | The command exits non-zero | — |
| A step fails in CI | Later check steps still run; the job ends failed | The status check `checks` reports failure |

## Acceptance criteria

Each criterion is observable, testable, and cites its source. "Workflow" means `docs/workflow.md`; "F-1" means the owner's decision of 2026-12-14 recorded in `tasks/PLAN-A0-foundations.md`.

- [ ] **AC-1** (architecture §8.5, pinned dependencies; `docs/security.md` §1): Given a fresh clone, when the install command recorded in `AGENTS.md` is run, then it installs from `uv.lock` and the npm lock file exactly; and given either lock file edited to disagree with its manifest, the install fails without re-resolving.
- [ ] **AC-2** (ADR-0003; ADR-0006; architecture §8.5): The exact Python 3.14 release, the uv version and the Node 26 release are pinned in files the tools read; every tool of §8.5's table is pinned through a lock file at the listed version or a newer release of the same major line; the implementation notes hold the table of pinned versions.
- [ ] **AC-3** (workflow, automated quality checks): The Commands section of `AGENTS.md` records one command each for install, unit tests, integration tests, lint, format, type check and build; on the skeleton each of the five checks (unit, integration, lint, type check, build) exits 0; each exits non-zero when it finds nothing to check.
- [ ] **AC-4** (workflow, automated quality checks — "a check that can fail"): For Ruff lint, Ruff format, mypy strict, the Pydantic plug-in, the front-end lint (a React rule and an accessibility rule) and the TypeScript check, an automated test runs the check against its committed fixture and observes the violation reported; the ordinary run of each check excludes the fixtures and passes.
- [ ] **AC-5** (ADR-0002 rules 1–3; ADR-0005 rule 1; architecture §8.5): The lint command fails, naming the broken contract, in each of these fixture cases — (a) the web adapter imports asyncpg; (b) the web adapter imports an engine data-access module; (c) the web adapter imports the engine's transaction helper; (d) the engine imports FastAPI, Starlette or Uvicorn; (e) the engine imports the web adapter; (f) an engine module outside data access imports asyncpg. It passes when (g) the web adapter imports the engine's command interface, (h) an engine data-access module imports asyncpg, and (i) the test package imports asyncpg.
- [ ] **AC-6** (ADR-0003; architecture §8.5, compatibility table): Ruff lints and format-checks a fixture that uses syntax new in Python 3.14 without a syntax error, with the target version set to 3.14.
- [ ] **AC-7** (architecture §8.5, flag 1): The front-end lint and format tool is chosen by the rule of Specification item 7; the choice, the TypeScript version and the two fixture results are recorded; the TypeScript check and a Vitest test of the skeleton's root component pass.
- [ ] **AC-8** (ADR-0013 rule 5; `docs/security.md` §12; ST-15 in part): `git check-ignore` reports `.env` and `.env.tools` as ignored and `.env.example` and `.env.tools.example` as not ignored; both examples are tracked and contain no value other than a placeholder. An automated test asserts all four.
- [ ] **AC-9** (F-1 "Use standard Linux runners"; "Do not authorize paid GitHub Actions usage"): `.github/workflows/ci.yml` has one job, `checks`, on a standard GitHub-hosted Ubuntu label, with a time limit of at most 15 minutes; no larger-runner or self-hosted label appears.
- [ ] **AC-10** (F-1 triggers; workflow, automated quality checks): The workflow's triggers are exactly `pull_request` with base branch `main`, `push` to `main`, and `workflow_dispatch`, with no path filter.
- [ ] **AC-11** (F-1 "Avoid duplicate workflow runs"): Given a task branch with an open pull request, one pushed commit starts exactly one run; given a merge to `main`, exactly one run starts. Shown by the triggers of AC-10 and confirmed in the run list recorded for AC-17.
- [ ] **AC-12** (F-1 "Cancel superseded pull request runs"): The workflow has a concurrency group that is the same for two runs of one pull request and different for different pull requests and for `main`; cancelling in progress is on for pull-request runs and off for runs on `main`.
- [ ] **AC-13** (F-1 "Use dependency caching where appropriate"): uv's and npm's caches are restored and saved, each keyed on its lock file; a second run of an unchanged commit reports a cache hit for both (recorded with AC-17).
- [ ] **AC-14** (F-1 "Apply least-privilege GitHub Actions permissions"): Top-level `permissions` is exactly `contents: read`; no job-level block widens it; every action is pinned to a full commit SHA and published by GitHub or by uv's publisher; `pull_request_target` is absent.
- [ ] **AC-15** (F-1 "Keep local and CI quality commands consistent"; workflow — "The same commands run on a developer machine and in continuous integration"): Each check step of the workflow runs the command recorded for that check in `AGENTS.md`, character for character; lint, type check, unit tests, integration tests and build are separate named steps, and a failure in one does not skip the others.
- [ ] **AC-16** (F-1 "Use isolated disposable test databases", "Never use local development database credentials", "Do not deploy the application"; workflow — "It never deploys to production"; NFR-020): The workflow starts no database, contains no credential and no `secrets.` reference, and has no step that deploys, publishes, releases or writes to the repository; no fixture or test data names a real person or business. The structure test of Specification item 10 exists and fails when each of its conditions is broken in a fixture copy of the file.
- [ ] **AC-17** (F-1 "initial functioning GitHub Actions workflow"; workflow — production and real-world actions): After the owner has (i) verified the account's included Actions usage and spending controls and (ii) explicitly authorised pushing this task branch and, separately, opening its pull request, the pull-request run and one manual run of the workflow on that branch both finish with `checks` successful for the commit under review. The run addresses, the commit SHA and the exact status-check name GitHub displays are recorded in the implementation notes. Until both owner actions have happened, nothing is pushed and this criterion is not met.
- [ ] **AC-18** (F-1 "Document checks that require physical Mac or iPhone verification separately"): The Commands section of `AGENTS.md` contains the table "Checks not run in CI" with the four columns of Specification item 4.

## Required tests

Automated, in the integration set unless noted:

- AC-1: the locked-install failure (may be shown by a recorded manual run if automating it would re-install the environment under test; say which).
- AC-3: unit — one real test per language, so that the unit command has something to run.
- AC-4, AC-6, AC-7: one test per fixture named in Specification item 6, plus the Python 3.14 syntax fixture.
- AC-5: one test per case (a) to (i).
- AC-8: the four `git check-ignore` assertions and the placeholder check.
- AC-9, AC-10, AC-12, AC-14, AC-16: the workflow structure test, with a negative case for each condition.

Verified by the recorded remote runs, which need the owner's authorisation (AC-11, AC-13, AC-17). Verified by reading the workflow beside `AGENTS.md` in review (AC-15), unless Codex finds a cheap way to automate the comparison.

**Manual checks excluded from CI:** none in this task.

## Verification obligations

Items the approved documents leave to the foundations task. For each: test it, record the finding in the implementation notes, and — if the finding contradicts the approved design — raise it under "Questions / spec issues" and stop that part. Do not work around an approved decision.

| # | Obligation | Source |
|---|---|---|
| VO-1 | Ruff checking Python 3.14 syntax ("Checking 3.14 syntax: not verified") — AC-6 | Architecture §8.5, compatibility table |
| VO-2 | The TypeScript 7 flag: whether typescript-eslint still excludes TypeScript 7; the newest 6.0 release number; whether React's type definitions work with TypeScript 7; whether Biome's React and accessibility rules are adequate — AC-7 | Architecture §8.5, flag 1 |
| VO-3 | The compatibility of every pinned dependency with Python 3.14 or Node 26, re-checked at the pinned version | Architecture §8.5 ("checked again when versions are pinned") |
| VO-4 | The name GitHub shows for the status check, so that it can be made required | This task, Specification item 11 |

## Definition of done

The [definition of done](../docs/workflow.md#definition-of-done) applies in full. In addition, for this task:

- The check results are recorded twice: from the local run, and from the GitHub Actions run of AC-17 for the reviewed commit.
- Every verification obligation above has a recorded finding.
- `AGENTS.md` is changed only in its Commands section.

**Production and real-world actions.** This task leads to actions only the owner may authorise, each one explicitly and each time:

- **Pushing a branch to GitHub and opening a pull request.** Work happens on the task branch; nothing is pushed to `main` directly; no branch is pushed and no pull request is opened without the owner's explicit authorisation for it.
- **The first remote run.** Before it, the owner verifies the account's included Actions usage and spending controls. Read on 2026-12-14 in GitHub's billing documentation: "The use of standard GitHub-hosted runners is free … In public repositories"; "Larger runners are billed for public repositories". The workflow therefore uses standard runners only. That reading does not replace the owner's own check.
- **Repository settings.** Branch protection, required checks and Actions settings are proposed in Specification item 11 and applied only by the owner.

This task must not: deploy anything; start, upgrade or sign up for any paid service or plan; push to GitHub or change a repository setting without that authorisation; install Docker Desktop (the owner's own action, needed by TASK-002, not by this task).

## Constraints and notes for the implementer

- No behaviour. If a file seems to need a route, a query or a setting to be useful, it belongs to a later task.
- Add no tool that is not in architecture §8.5's table. If a check seems to need one, raise it.
- Never weaken a check to make the skeleton pass: no blanket ignore, no rule disabled without a recorded reason.
- The workflow file is implementation: every later change to it is reviewed like code.
- `docs/workflow.md` currently says the checks run "on every push to a task branch" and that Codex merges the task branch to `main`; the owner's decision of 2026-12-14 asks for pull-request triggers and no direct push to `main`. The main session is bringing the workflow document into line. Build the triggers as specified here, and merge only by the method the workflow document prescribes at the time, with the owner's authorisation for any push.
- A branch with no open pull request gets no automatic run; use the manual run for it, once pushing is authorised.

## Why it is designed this way

**One job, not several.** The usual pattern is a job per language, or per check, running in parallel. It gives faster feedback and a tidier results page. One job was chosen because the project is small, every step runs the same command a developer runs, and — the deciding point — it reports a single status check, `checks`, whose name stays the same through all four foundations tasks, so branch protection is configured once. *What it costs:* the checks run one after another, a few minutes in all. *What would change it:* a run that regularly takes more than about ten minutes, or a wish to see front-end and back-end results separately. *Cost to split later:* an afternoon, plus changing the required check names in the repository settings.

**A contract checked by a tool, not by habit.** ADR-0002's rule — adapters call the engine, only the engine touches the database — is the property the product's integrity rests on. Left to code review it erodes one convenient import at a time. As an Import Linter contract, a forbidden import fails the lint check on the day it is written. The alternative, a hand-written test that reads imports, is no dependency but is ours to maintain.

**Proving that checks can fail.** A check that has never been seen to fail may be checking nothing — a misconfigured path makes a linter pass on zero files. One failing fixture per check costs minutes and removes that doubt for every later task.

---

## First-run sequence — one-time bootstrap exception

_Added 2026-12-14. The owner approved a one-time bootstrap exception for this task in
principle on 2026-12-14 and **confirmed the split below on 2026-12-14**. It changes when
evidence is gathered, not what any criterion requires._

**Why.** GitHub offers a manual run only for a workflow file that already exists on the
default branch, and this task adds the first one. AC-17's manual run and AC-11's
merge-to-`main` run therefore cannot exist before the first merge. Raised by Codex under
"Questions / spec issues" and by the reviewer as S-1
(`reviews/TASK-001-code-review-r1.md`).

| When | What must be shown | Criteria |
|---|---|---|
| **Before the push** | Every Major finding fixed and covered by a passing delta review. Each action's commit SHA compared with its version tag in the publisher's own repository, and the result recorded (CR-9) | AC-14 |
| **Before the merge** — on the pull request | All local criteria met at the commit under review. The pull-request run finishes with `checks` successful for that commit; its address, the SHA and the displayed status-check name are recorded. One pushed commit started exactly one run. A re-run of the same commit reports a cache hit for uv and for npm | AC-1 to AC-10, AC-12, AC-14 to AC-16, AC-18; AC-17 (pull-request half); AC-11 (pull-request half); AC-13 |
| **After the merge** — on `main` | The merge started exactly one run on `main`, and it succeeded. One manual run (`workflow_dispatch`) on `main` succeeded. Both addresses recorded | AC-11 (`main` half); AC-17 (manual-run half) |

**Rules.**

- No criterion is removed or weakened. A half that has not been observed is recorded as
  not yet met, never as met.
- For this task only, Claude may set `Reviewed` with the two after-merge halves
  outstanding, naming them in the header. Codex sets `Done` only when both are recorded.
- If either after-merge run fails, fixing it is the first priority and the fix is
  reviewed like any implementation change. TASK-002 does not become `Ready` before then.
- The exception does not carry to any later task: from TASK-002 on, the workflow exists
  on `main` and every criterion is met before `Reviewed`.

**Before-the-push evidence, recorded by Claude on 2026-12-14.**

- *Reviews.* Code review round 3 (`reviews/TASK-001-code-review-r3.md`, Approve) and QA
  review round 2 (`reviews/TASK-001-qa-review-r2.md`, Approve) both cover implementation
  commit `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3`. No Blocker, Major or Minor finding
  is open.
- *Action pins (CR-9).* `git ls-remote --tags` against each publisher's own repository
  returned, for the tag named in the workflow's comment, exactly the pinned commit:
  `actions/checkout` v6.0.2 → `de0fac2e4500dabe0009e67214ff5f5447ce83dd`;
  `astral-sh/setup-uv` v7.3.1 → `5a095e7a2014a4212f075830d4f7277575a9d098`;
  `actions/setup-node` v6.3.0 → `53b83947a5a98c8d113130e565377fae1a50d02f`.
- *Still the owner's, before any push:* the account's included Actions usage and
  spending controls, the read-only workflow permission setting, and the authorisation
  to push this branch.
- *Remote evidence (QA S-4).* When Codex records the run addresses, Claude confirms that
  each run belongs to the reviewed commit and succeeded before setting `Reviewed`.

**Review of an `In Progress` task (S-3).** The round-1 code review ran while the status
was `In Progress`, at the owner's explicit request of 2026-12-14, because `In Review`
waits on AC-17. The QA review the Standard level requires has not been run.

**Run evidence verified by Claude on 2026-12-14 (QA S-4).** Read from GitHub directly,
not from the implementation notes.

| Run | Event | Commit | Result |
|---|---|---|---|
| [49383735484, attempt 1](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49383735484/attempts/1) | `pull_request` | `53555c3a41c831ccecd1a3764251b0805931c2fe` | `checks` succeeded on `ubuntu-24.04` |
| [49383735484, attempt 2](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49383735484/attempts/2) | re-run of the same commit | `53555c3a41c831ccecd1a3764251b0805931c2fe` | Succeeded; the log shows "Cache hit" and "Cache restored successfully" for uv and for npm; 78 integration tests passed |
| [49384506494](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49384506494) | `push` to `main` | `b7eaebdcb98d20f1f5875947a6b785df60400c8a` | Succeeded |
| [49434482588](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49434482588) | `workflow_dispatch` on `main` | `b7eaebdcb98d20f1f5875947a6b785df60400c8a` | Succeeded; 78 integration tests passed |

- The repository has three workflow runs in all: one for the pull request, one for the
  merge, one started by hand. AC-11 is met in both halves, AC-13 is met, AC-17 is met in
  both halves. The status check GitHub displays is named `checks` (workflow `CI`).
- `git diff --name-only ecdecb6..b7eaebd` lists only files under `docs/`, `reviews/` and
  `tasks/`. The merged implementation is the one both final reviews approved, so their
  verdicts stand (workflow, "Review validity").
- **Two departures from the sequence above, recorded as they happened.** The pull
  request was merged (2026-12-14T20:25Z) before this task was set to `Reviewed`, and
  the cache re-run was made after the merge (2026-12-15T01:01Z), not before it. Every
  criterion has since been observed and none failed, so nothing needs undoing. From
  TASK-002 on, `Reviewed` comes before the merge, as the workflow requires.
- **Spec issues closed.** S-5 (code review): the lock preflight's stricter reading of
  AC-1 is intended. S-6: Specification item 10 and AC-16 are read as "no reference to
  the `secrets` context in any form", which is what the test enforces. S-2 and QA S-5
  are answered in TASK-002, "Decisions carried from TASK-001's reviews".
- `Done` is Codex's to set. All four completion conditions are observed above.

## Implementation notes (Codex)

_Everything below this line is written by Codex. Do not edit the specification above;
raise problems with it under "Questions / spec issues"._

### Summary

Initial environment (2026-12-14) — macOS 27.2 arm64, workspace sandbox with
restricted DNS and cache writes. Registry reads from npm and PyPI worked with
expanded permissions. Git 2.50.1, GNU Make 3.81, Node 26.13.0 and npm 11.20.0
run. Default Python is 3.14.0, Homebrew has 3.14.10. Homebrew uv 0.13.9
is below the minimum, so use an isolated 0.13.15. The pinned tools subsequently ran as recorded below.
No browser or Docker needed. No repository remote accessed.

Built the empty packages, a React root that renders nothing, locked installs,
local checks and a single read-only CI job. All seven commands passed from a
fresh local clone. Remote results for AC-11, AC-13 and AC-17 are recorded below.
Status remains In Progress pending Claude’s verification of the run evidence.

### Files changed

- `engine/` (commands, transaction and data_access), `web/` and `tests/`
  establish the package boundaries. `tests/check_locks.py` checks direct pins.
- `pyproject.toml`, `uv.lock`, `.python-version`, `.node-version` and
  `frontend/` hold manifests, locks, tool configuration, the HTML entry,
  React root, mount and component test.
- `Makefile`, `AGENTS.md` (Commands only), `.github/workflows/ci.yml`,
  `tests/unit/`, `tests/integration/` and `fixtures/` implement and exercise the checks.
- `.gitignore`, `.env.example`, `.env.tools.example` and this task's status and notes.
  The requested branch was already in the header.

### Implementation decisions and reasoning

- GNU Make ships with the Mac developer tools and the Linux runner. Explicit
  virtual-environment paths also work with Mac Make 3.81's executable lookup.
  A separate task runner would add another installation step.
- The installers validate the dependency trees. A standard-library check first
  compares exact direct requirements with both lock metadata and resolved versions
  so a stale direct pin fails before any attempted resolution or partial install.
  This relies on the current simple exact pins. Revisit if adding conditional dependencies.
- Import Linter forbids every web-to-engine import except the commands module.
  Listing only today's private modules would leave new ones exposed. Driver
  exceptions cover data access and its descendants. Unused exceptions are
  permitted because these packages start empty. Direct checks let commands
  eventually reach the driver through data access. The HTTP ban is transitive.
  Tests can open their own connections. Both pytest-asyncio loop defaults are session scoped.
- Option (a) passed VO-2. Biome covers both lint and formatting with one tool.
  Static React rendering tests the empty root without a DOM emulator or browser.
- The workflow test checks named policies in the supported YAML block format
  and separately restricts executable steps. It rejects extra steps or keys, including
  credential variables. The trade-off is sensitivity to whitespace. Update the
  allowed blocks and negative cases with future workflow changes. No additional
  parser or linter is needed. Each check uses `!cancelled()` so a failure leaves
  later checks eligible and still fails the job. Non-PR groups use unique run IDs.

### Pinned versions and compatibility (VO-3)

Checked installed metadata, imports and execution on this Mac. uv checked Python
requirements and npm used strict engine checks. Transitive and platform-specific
versions are in the two locks. The CI job also passed on Ubuntu 24.04.

| Dependency | Pin | Evidence |
|---|---|---|
| Python | 3.14.10 | Homebrew arm64 interpreter selected by uv, pytest reported the same |
| uv | 0.13.15 | PyPI binary ran locked sync, enforced by tool.uv.required-version |
| FastAPI | 0.168.0 | Python >=3.11, imported |
| Pydantic | 2.14.4 | Python >=3.10, imported and mypy plug-in exercised |
| Uvicorn | 0.56.0 | Python >=3.11, imported without starting a server |
| asyncpg | 0.32.0 | Python >=3.9, imported. PyPI description covers PostgreSQL 9.5–19. No database run |
| pytest | 9.2.0 | Python >=3.10, both suites ran |
| pytest-asyncio | 1.5.0 | Python >=3.10, loaded with pytest 9.2.0 and both session defaults reported |
| Ruff | 0.17.7 | Python >=3.7, VO-1 |
| mypy | 2.4.1 | Python >=3.10, strict check and both diagnostics |
| Import Linter | 2.17 | Python >=3.11, all contracts and fixture cases ran |
| Node / npm | 26.13.0 / 11.20.0 | Node distribution index confirms bundled npm, both versions checked locally |
| React / react-dom | 19.3.1 / 19.3.1 | DOM peer ^19.3.1, static render and production build |
| @types/react / @types/react-dom / @types/node | 19.3.4 / 19.3.0 / 26.6.12 | Strict TypeScript compiled JSX, DOM mount, test and Vite config |
| Vite / @vitejs/plugin-react | 8.4.2 / 6.3.1 | Both accept Node >=22.12, plug-in accepts Vite 8, production build ran |
| Vitest | 5.1.2 | Accepts Node >=26 and Vite 8, component test passed |
| TypeScript | 7.0.2 | Node >=16.20, ordinary npm latest, VO-2 |
| @biomejs/biome | 2.6.11 | Node >=14.21.3, VO-2 and format |
| @playwright/test | 1.66.0 | Node >=20, CLI reported 1.66.0 |
| @axe-core/playwright | 4.14.1 | Node >=22.12, module loaded against installed Playwright core. Browser checks start in TASK-003 |

Action version comments correspond to publisher tag commit lookups for
actions/checkout v6.0.2, astral-sh/setup-uv v7.3.1 and actions/setup-node v6.3.0.
Full SHAs are in the workflow.

### How to run and verify

Use the pinned Node and uv on PATH from the repository root. See AGENTS.md for an isolated install of uv 0.13.15.
Make and the integration suite both use the shell PATH. Run the commands below in order. Format applies changes. Lint
only reports. The integration suite injects fixtures into temporary projects
or targets individual files directly. No real customer or business data is used.

### Check results

QA round 1 fixes, fresh offline local clone of `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3`, based on
local main `c9f9558c9a195c9284c5f9ac53cc4adcfd7ab8e8`. Git status remained clean.
On macOS arm64, the documented uv bootstrap ran outside the clone with a
temporary target. `uv pip install --target "$scratch/uv-0.13.15" uv==0.13.15`
exited 0 (one cached package), `export PATH="$scratch/uv-0.13.15/bin:$PATH"`
exited 0 and `uv --version` exited 0 (0.13.15).

| Command | Exit | Summary output |
|---|---|---|
| `make install` | 0 | uv sync --locked installed 32 packages, npm ci added 54. npm warned about the fsevents 2.3.3 install script lacking allowScripts coverage |
| `make format` | 0 | 12 Python files unchanged, 4 front-end files formatted with no fixes |
| `make lint` | 0 | Ruff defaults and INP001 passed, 12 already formatted, 3 contracts kept and 0 broken, Biome checked 4 files |
| `make typecheck` | 0 | mypy found no issues in 12 source files, tsc --noEmit emitted no diagnostics |
| `make unit` | 0 | pytest 1 passed, Vitest 1 passed |
| `make integration` | 0 | 78 passed in 8.00s |
| `make build` | 0 | Vite transformed 15 modules, emitted nonempty index.html and 218.94 kB JS |
| Migration validation | n/a | No migrations in TASK-001 |
| GitHub Actions | Passed | The Ubuntu job named `checks` succeeded on all four attempts below. |

#### GitHub Actions evidence for PR #2

| Event | GitHub head SHA | Result for `checks` |
|---|---|---|
| [Pull request, attempt 1](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49383735484/attempts/1) | `53555c3a41c831ccecd1a3764251b0805931c2fe` | Passed |
| [Merge push to main](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49384506494) | `b7eaebdcb98d20f1f5875947a6b785df60400c8a` | Passed |
| [Pull request, attempt 2](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49383735484/attempts/2) | `53555c3a41c831ccecd1a3764251b0805931c2fe` | Passed, 78 integration tests, uv and npm cache hits |
| [Manual dispatch on main](https://github.com/rijothedeveloper/restaurant_new/actions/runs/49434482588) | `b7eaebdcb98d20f1f5875947a6b785df60400c8a` | Passed, 78 integration tests, uv and npm cache hits |

The run list showed one automatic pull-request run and one push run on main.
The rerun kept the same run ID. The manual dispatch has its own ID.
Both authorised runs reported successful cache restoration with key prefixes
`setup-uv-2-x86_64-unknown-linux-gnu-ubuntu-24.04` and `node-cache-Linux-x64-npm`.
Only docs, reviews and the task file differ between approved implementation
`ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3` and the merged tree.
All seven local commands also exited 0 on the merge commit, including 78 integration tests.

### Acceptance criteria → tests

C denotes `tests/integration/test_checks.py` and W denotes
`tests/integration/test_workflow.py`. Each negative test requires a rejection.

| Criterion | Result | Test or evidence |
|---|---|---|
| AC-1 | Met | Fresh clone above, C `test_locked_recipes`, `test_locked_install` for both direct pins and `test_transitive_lock_edit` for uv’s own offline refusal. No packages installed or locks rewritten on failure |
| AC-2 | Met | C `test_versions`, locked installation and compatibility table |
| AC-3 | Met | Commands above, C `test_empty_input` for all five checks including both unit runners, `tests/unit/test_skeleton.py::test_empty_interface` and `frontend/src/App.test.tsx` |
| AC-4 | Met | C `test_diagnostics` through Make (F401, unformatted, no-untyped-def, pydantic-field, three Biome rules and TS2322). Strict mypy without plug-in on model.py returned 0 as a control |
| AC-5 | Met | C `test_imports` runs make lint for a–i including all three HTTP packages and a bare engine import. Nine forbidden cases named the broken contract and three allowed cases passed. C `test_missing_package_marker` rejects six namespace cases |
| AC-6 | Met | C `test_template_string`, VO-1 |
| AC-7 | Met | C `test_diagnostics`, App.test.tsx, type check and VO-2 |
| AC-8 | Met | C `test_credentials` checks both pairs with Git including --no-index and tracked placeholder contents |
| AC-9 | Met | W `test_workflow` and `test_reject_mutation` for job, runner and timeout plus `test_valid_timeout` |
| AC-10 | Met | W same tests for exact events, branches and filters |
| AC-11 | Met | One automatic run per event, as recorded above |
| AC-12 | Met | W checks event plus PR number or run ID and conditional cancellation, rejects altered expressions |
| AC-13 | Met | Both caches restored on PR attempt 2 at the original SHA. See timing deviation below |
| AC-14 | Met | W checks permissions, publishers, SHA format and forbidden event |
| AC-15 | Met | W compares named steps with AGENTS.md and requires the failure-independent condition |
| AC-16 | Met | W enforces the complete step list and rejects 31 mutations for their named reasons across the workflow conditions. Fixture inspection found only synthetic values |
| AC-17 | Met | PR and manual main runs both passed under the confirmed first-run sequence |
| AC-18 | Met | W `test_manual_table` checks the heading and four columns |

### Verification obligations

| ID | Finding |
|---|---|
| VO-1 | Ruff lint and format check both accepted the Python 3.14 t-string in fixtures/template.py with target py314 |
| VO-2 | npm reported typescript-eslint 8.76.0 requires TypeScript >=4.8.4 and <6.1.0. Newest 6.0 was 6.0.3. React declarations compiled under 7.0.2. Biome rejected conditional useState (useHookAtTopLevel) and missing image text (useAltText). Option (a) selected |
| VO-3 | Pinned table above. All selected packages installed on their target runtimes. asyncpg has no py.typed marker, so check the first actual typed use when database code arrives |
| VO-4 | GitHub displayed the job name `checks` on the PR and main |

### Deviations from spec

The cache rerun occurred after the merge. The agreed sequence called for
it before merge. The original PR SHA was unchanged and both hits were observed.

### Questions / spec issues

The owner confirmed the first-run split. Claude’s confirmation of the remote
evidence and the Reviewed metadata are still outstanding under QA S-4.

### Follow-ups suggested

Complete the TASK-001 status transition after verification. TASK-002 remains Draft.

### Review responses

Round 1 against `87455ff0957ad7a9f8cc19b1292666225f6619c5`. Code review round 2 approved
the fixes at `bd7cbe426fbfd6166da6a5fb627e9a2afc218678`. The original 61 tests passed but I overstated
AC-4 coverage because the tests bypassed the Make recipes. The updated results
above cover the fixes. Per the owner's task-specific instruction and S-3, status
returns to In Progress while AC-17 is outstanding. QA round 1 subsequently reviewed that implementation. No remote run was performed.

| Finding | Evaluation and action |
|---|---|
| CR-1 Major | Reproduced. In a scratch copy removing Ruff lint left all four original Python diagnostic cases green. C now copies each fixture into a checked path, runs the documented Make target and requires the filename and diagnostic on failure. Added a warning-only Biome fixture and front-end empty-input checks. Removing each of the five calls or the warning flag independently failed the corresponding test. |
| CR-2 Major | Reproduced the green lint with a missing package marker. The ordinary INP001 rule missed a missing parent above a regular child package. Make now runs a separate Ruff pass with preview scoped to INP001, keeping the default rules unchanged. Both shapes fail in engine, web and tests. Removing that pass failed all six cases. |
| CR-3 Minor | Kept the direct-pin preflight. In a scratch copy changing only the root React requirement in package-lock.json to 19.3.0 left the resolved entry at 19.3.1. npm ci --offline exited 0 and installed 54 packages. The guard catches this mismatch before installation. Missing specifiers and absent resolved entries now reach a named mismatch. C checks the expanded install recipe with make -n. Removing either locked installer line failed the test. |
| CR-4 Minor | Removed both hidden binary preferences. Verified the AGENTS.md method from outside the checkout with Homebrew uv 0.13.9 and an isolated temporary target on PATH, using cached packages. No global tool changes. |
| CR-5 Minor | W checks triggers, permissions, jobs, runner, timeout, concurrency, credentials, action publishers and pins separately. Each mutation requires its own rejection reason. Time limits of 1, 10 and 15 pass. Both test modules now resolve paths from their files. |
| CR-6 Note | The reviewer observed import-untyped for asyncpg. TASK-002 needs an approved typing decision before implementation. No suppression added. |
| CR-7 Note | Extend the package lists and fixture coverage when a new top-level package arrives. |
| CR-8 Note | Update the empty interface and credential placeholders when their owning tasks add behaviour. Keep the related pins aligned. |
| CR-9 Note | Initial publisher tag lookups matched checkout v6.0.2 at de0fac2e4500dabe0009e67214ff5f5447ce83dd, setup-uv v7.3.1 at 5a095e7a2014a4212f075830d4f7277575a9d098 and setup-node v6.3.0 at 53b83947a5a98c8d113130e565377fae1a50d02f. Workflow unchanged. No fresh remote lookup this round. Runner versions remain unverified. |
| CR-10 Note | Preserved the locks, CI workflow, contracts and diagnostic checks. |


#### QA round 1

The QA verdict was Approve with notes on `bd7cbe426fbfd6166da6a5fb627e9a2afc218678`.
Both fixes are in `ecdecb6d3d2fbdab0e8e7661f5f4aa933d68bbe3` and were approved in code round 3 and QA round 2.
The workflow and both committed locks are unchanged.

| Finding | Evaluation and action |
|---|---|
| QA-1 Minor | Agreed. Both new mutations initially hit the commands assertion. The secrets check now rejects the standalone context token case-insensitively, including bracket access. This conservative text check also rejects the word in a comment. The credentials check also rejects a URL containing a username and password. Each new case requires its own named failure before step validation. |
| QA-2 Minor | Agreed. Added an offline Make install case that changes only the transitive Starlette version from 1.10.0 to 1.9.0 in a temporary uv.lock. The direct checks pass. uv sync --locked rejects the inconsistent wheel version. The test requires uv’s parse diagnostic, unchanged edited lock, no installed distributions and no node_modules. |
| QA-3 Note | No change requested. The reviewer verified front-end formatting failure and repair manually. |
| QA-4 Note | No change requested. Future top-level packages need explicit coverage. Static contracts have limits for indirect and dynamic imports. |
| QA-5 Note | Remote evidence received after QA review is recorded under Check results. |
