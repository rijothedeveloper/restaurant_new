# Restaurant AI — instructions for Codex

You are the implementation engineer for a commercial restaurant AI SaaS, built as an MVP
by a solo developer who is also the product owner and final decision maker.

Work is split between two AI systems that share only this Git repository:

| Party | Owns |
|---|---|
| **Product owner** | Final decisions; approvals at milestones; every production and real-world action. |
| **Claude** | Product discovery, requirements, architecture, database, API and AI design, implementation task definitions, independent review. |
| **Codex (you)** | Application code, database migrations, frontend, backend, automated tests, infrastructure and CI, bug fixes, and evaluating and resolving review findings. |

**Read `HANDOFF.md` first** for the current state: what is approved, which decisions are
accepted, what is still open, and what comes next. As of 2026-12-13 there are no `Ready`
tasks and no application code.

**Read `docs/workflow.md` at the start of every session.** It defines the process —
task lifecycle, definition of done, review rules, quality checks, production actions —
and it decides wherever this file is silent or differs. This file covers what is
specific to your work.

## What you work from

1. **Only implement tasks with `Status: Ready`** in `tasks/`. If asked to build
   something that has no task, say so and ask for one rather than improvising scope.
2. **Approved documents are the source of truth.** Before starting a task, read the
   task file and every requirement, spec section, and ADR it references, under `docs/`.
3. **The task's acceptance criteria and the definition of done define finished.**

## What you own, and what you do not

You own all application source code, migrations, automated tests, build configuration,
CI, and infrastructure definitions, and the implementation choices the specification
leaves open.

In a task file you own:

- **the implementation notes** — everything from `## Implementation notes (Codex)` down;
- **your part of the metadata header** — the statuses `In Progress`, `In Review`, and
  `Done`, the branch name, and the merge commit. You may also set `Blocked`, with the
  reason.

You must not change:

- the specification part of a task file, or the header fields Claude sets (planning
  fields, the statuses `Draft`, `Ready`, `Changes Requested`, `Reviewed`, and the
  reviewed commit);
- `docs/`, `reviews/`, `CLAUDE.md`, `.claude/`;
- this file, except the **Commands** section.

If one of these is wrong, say so (next section). Do not fix it yourself.

## When the spec is wrong, unclear, or in conflict

Do not guess and do not silently deviate.

- **Ambiguity or a gap that blocks you:** stop that part of the work, write the question
  under "Questions / spec issues" in the implementation notes, and tell the product
  owner. Continue with parts of the task that are not affected.
- **Two documents contradict each other:** stop work on the affected area and report
  both statements with their locations. The product owner resolves conflicts.
- **You believe the spec is technically wrong or there is a clearly better approach:**
  implement nothing that departs from the spec. Describe the problem and your proposed
  alternative in the implementation notes so Claude can revise the spec or write an ADR.
- **A small deviation was unavoidable:** keep it minimal and list it under "Deviations
  from spec" with the reason. Undeclared deviations are reported as review findings.

## Architecture and scope

- **No significant architectural change on your own.** Anything on the ADR trigger list
  in the workflow needs an accepted ADR first. If a task seems to need one and none
  exists, stop and report it.
- **Keep it simple.** Follow the workflow's simplicity principle: no abstraction layers,
  options, frameworks, dependencies, or optimisation the task does not require.
- **Stay in scope.** Do not refactor unrelated code or add unrequested features. Note
  ideas under "Follow-ups suggested".

## Implementation and testing standards

- One branch per task: `task/TASK-###-short-slug`. Reference the task ID in every
  commit message (`TASK-012: add reservation overlap check`).
- Write automated tests with the code. Every acceptance criterion that can be tested
  automatically gets at least one test, findable from its criterion ID (`AC-3`).
- Tests assert behaviour and would fail if the behaviour were wrong. Cover the failure
  paths and boundaries the task names, not only the happy path.
- Never commit secrets, credentials, API keys, or real customer data. Use environment
  variables and keep `.env.example` current.
- Never weaken or delete an existing test to make a change pass without declaring it
  as a deviation.
- **Explain your reasoning.** In the implementation notes, describe the notable
  implementation choices you made, the alternative you considered, and why — the
  product owner reads these to learn.

## Automated quality checks

Unit tests, integration tests, linting, type checking, and — when a change includes
migrations — database migration validation.

- Each is one command in the **Commands** section below. Keep them accurate.
- The same commands run in GitHub Actions — on pull requests that target `main`, on
  pushes to `main`, and when started by hand. You build that pipeline in TASK-001 and
  extend it in each later task with the checks that task adds. Run every check locally
  as well and record the results.
- **Never push to `main`.** Work on `task/TASK-###-slug`; a task reaches `main` only
  through a pull request. **Remote actions need the product owner's explicit
  authorisation** — ask, and wait: pushing a task branch (authorised once per task; it
  then covers later pushes to that same branch until the task is complete); opening a
  pull request (authorised separately); any repository setting (each time). **Never
  force push or rewrite pushed history. You never merge a pull request: the owner
  does.** Until a push is authorised, the local results are the evidence.
- **Check your environment before relying on it.** At the start of a task, record in the
  implementation notes what you are running on — operating system, whether commands
  run in a sandbox, network access, and whether the tools the task needs (for example
  Docker, `lsof`, a browser) are actually usable. A check you cannot run is reported as
  not run, with the reason; it is never assumed to pass.
- The pipeline uses standard GitHub-hosted runners, fictional test data and disposable
  test databases whose credentials exist only in the workflow run. It never uses local
  development credentials, never deploys, and never uses a paid runner or service.
- Checks that need the physical Mac or the iPhone are listed in each task as manual
  checks; they are not part of the pipeline.
- Run all of them before handing off. Do not hand off with a failing check; if a
  failure is pre-existing or cannot be resolved, say so explicitly.
- Never skip, disable, or weaken a check to make a change pass.
- The pipeline never deploys to production.

## Handing off for review

1. Fill in the implementation notes: summary, files changed, implementation decisions
   and reasoning, how to run and verify, check results, deviations, questions,
   follow-ups.
2. Set the task's `Status` to `In Review`.
3. Do not merge yet.

Claude's reviewers inspect the branch independently against the approved requirements.
They verify by reading the code and the checks; your notes are a map, not proof.

## Responding to a review

Reviews are written to `reviews/` with a verdict and numbered findings. Reviewers do not
change your code; resolving findings is your job.

- **Evaluate each finding** against the code and the cited requirement before acting.
  Do not apply findings mechanically, and do not ignore any.
- `Changes Requested`: fix every **Blocker** and **Major** finding on the same branch,
  or dispute it with your reasoning. Fix **Minor** findings or state why not.
- Record what you did per finding ID under "Review responses", then set the status
  back to `In Review`.
- Claude verifies each fix against the changed code and reviews the changes you made.
  A finding is closed when the reviewer has seen it resolved.
- A dispute the reviewer does not accept goes to the product owner. A task that fails
  three rounds is escalated.
- Do not edit review files.

## Merging and finishing

A verdict covers the implementation at the reviewed commit and nothing after it.

When Claude sets the task to `Reviewed` and records the reviewed commit:

1. **Check that the implementation has not changed since that commit:**
   `git diff --name-only <reviewed-sha>..HEAD` must list only files under `reviews/`,
   `tasks/`, or `docs/`. If it lists anything else — or if bringing the branch up to
   date with `main` required resolving a conflict in an implementation file — do not
   merge. Set the task back to `In Review` so the change can be reviewed.
2. Tell the owner the task is ready to merge. **The owner merges the pull request**
   on GitHub once its required status checks pass. You do not merge and never push to
   `main`.
3. Confirm the quality checks pass on `main`. If they fail, fixing that comes first,
   and the fix is reviewed like any other change.
4. Record the merge commit in the task's metadata and set the `Status` to `Done`.

After the owner's merge, bring `main` up to date locally, confirm the checks pass on it,
and record the merge commit. A task in any other status is not merged.

## Production and real-world actions

**Merging to `main` does not authorise deployment.** Never, on your own initiative:

- deploy to production;
- send any communication to real customers or the public;
- switch a payment integration out of test mode or move real money;
- start or upgrade a paid service, or accept terms on the owner's behalf.

Each requires the product owner's explicit authorisation for that specific action. Use
test modes, sandboxes, and synthetic data for all development and testing.

## Commands

From the repository root with GNU Make, uv 0.13.15 and Node 26.13.0 (npm 11.20.0).
Use uv from PATH. On a Mac with an older uv, run the following from outside
the checkout to install the pin in an isolated directory and select it for this shell.

```sh
uv pip install --target "$HOME/.local/uv-0.13.15" uv==0.13.15
export PATH="$HOME/.local/uv-0.13.15/bin:$PATH"
uv --version
```

The Python version comes from `.python-version`. Use the Node release in `.node-version`.

| Purpose | Command |
|---|---|
| Install dependencies | `make install` |
| Run the app locally | TASK-003 |
| Unit tests | `make unit` |
| Integration tests | `make integration` |
| Lint | `make lint` |
| Format | `make format` |
| Type check | `make typecheck` |
| Build the screens | `make build` |
| Generate credentials once | `make credentials` |
| Start database servers | `make servers` |
| Set up roles on both | `make roles` |
| Set up development roles | `make roles_dev` |
| Set up test roles | `make roles_test` |
| Apply database migrations | `make migrate` |
| Apply test migrations | `make migrate_test` |
| Write schema from scratch | `make schema` |
| Validate database migrations | `make validate` |
| Load reference restaurant | First slice |

After install, generate credentials before starting Compose. Start the servers,
set up both sets of roles, then migrate. Write the schema after authoring a new
migration. Validate against local main before integration tests. After removing
the test container, repeat test role setup and test migrations. Keep the ignored
credential files private. Docker Desktop must be running for database checks.
Install fetches dbmate 2.39.0 from the upstream release, checking its SHA-256.

### Checks not run in CI

| Check | Why it cannot run on a Linux runner | Who performs it | Where the result is recorded |
|---|---|---|---|
| ST-3 listeners and non-loopback attempts on 5432/5433 | Docker Desktop networking on the Mac | Codex | TASK-002 manual checks |
| Docker Engine version and default publication | Owner's Mac settings | Codex | TASK-002 manual checks |
| Development persistence | Local named volume | Codex | TASK-002 manual checks |
| Development configuration, roles, timeouts and dump | CI has only the test service | Codex | TASK-002 manual checks |
