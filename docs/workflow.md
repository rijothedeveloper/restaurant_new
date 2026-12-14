# Development workflow

| | |
|---|---|
| **Status** | Approved |
| **Owner** | Claude (main session) |
| **Approved by / on** | Product owner, 2026-12-12 |
| **Last changed** | 2026-12-14 |

How work moves from an idea to accepted software in this project. Both `CLAUDE.md` and
`AGENTS.md` defer to this document for process details.

## Roles

| Party | Responsible for |
|---|---|
| **Product owner** | The final decision on everything. Approves at the milestones listed under [Approvals](#approvals), authorises every [production and real-world action](#production-and-real-world-actions), and resolves conflicts and disputes. |
| **Claude** | Product discovery, requirements, business analysis, software architecture, technical specifications (database, API, AI system design), implementation task definitions, and independent review of the implementation. |
| **OpenAI Codex** (GPT Astra) | Implementation, database migrations, automated testing, infrastructure and CI, bug fixes, and evaluating and resolving review findings. |

Claude does not write application code. Codex does not change approved requirements,
specifications, ADRs, or reviews.

## One repository, shared Markdown

Both AI systems work in the same Git repository, and it is the only thing they share —
neither can see the other's conversations. The Markdown documents in the repository are
therefore the complete interface between them:

- `docs/` — approved requirements and specifications (the source of truth)
- `docs/decisions/` — architecture decision records
- `tasks/` — implementation tasks, written by Claude, implemented by Codex
- `reviews/` — Claude's review reports
- `CLAUDE.md`, `AGENTS.md` — each system's standing instructions

If something matters, it is written into one of these. An agreement that exists only in
a chat does not exist for the other system. Code lives on `main`; each task is built on
its own branch, `task/TASK-###-short-slug`. Each system commits the files it owns.

## Principles

**Keep it simple.** One person builds, deploys, and runs this product.

- Choose the simplest design that satisfies the approved requirements. Default to one
  deployable application, one primary database, and managed services. Every additional
  moving part — a second service, a queue, a cache, a new datastore, a framework — must
  be forced by an approved requirement and recorded in an ADR.
- Prefer boring, well-documented, widely used technology.
- No premature optimisation. Optimise only against a measured problem or a numeric
  non-functional requirement. Design for the MVP's real scale, and write down the point
  at which the design should be revisited instead of building for it now.
- No speculative abstraction, configurability, or features. Code and specification
  that no requirement asks for is scope creep and is reported as such in review.
- When a more complex option is recommended, the simpler one is presented beside it,
  with what it would cost to migrate later.

**Keep the process practical.** The process serves a solo developer; it is not the
product. AI effort costs time and money, so it is spent where it buys something.

- A subagent is used when the work needs its specialised role or its independence.
  Small edits, status updates, and direct answers are handled without delegating.
- Unchanged implementation is not reviewed twice. Later review rounds cover the changes
  since the last reviewed commit and the earlier findings — nothing else.
- Review depth follows risk (see [Review levels](#review-levels)).
- Each fact lives in one document, and other documents link to it. Standing
  instructions may restate a rule briefly for emphasis, but this document decides.
- If a step stops earning its cost, the step is changed — by proposing a change to this
  document, not by skipping it.

**Explain important decisions.** The product owner is building engineering judgement
through this project. Every important engineering decision states what was decided, the
realistic alternatives, the trade-off accepted, and what would make us revisit it — in
plain language, with terms defined on first use. This applies to specifications and
ADRs, to the reasoning behind notable implementation choices in Codex's implementation
notes, and to review findings, which say why a problem matters and not only which rule
it breaks. Routine choices do not need an essay.

## Stages

| # | Stage | Who | Output | Gate |
|---|---|---|---|---|
| 1 | Discovery | Claude (`product-manager`) | `docs/product-brief.md` | **Owner approves** the brief |
| 2 | Requirements | Claude (`business-analyst`) | `docs/requirements.md`, traceability rows | **Owner approves**; no open conflicts |
| 3 | Design | Claude (`software-architect`, `database-architect`, `ai-architect`) | `docs/architecture.md`, `docs/api.md`, `docs/data-model.md`, `docs/ai-design.md`, ADRs | **Owner approves** specs and accepts ADRs |
| 4 | Task planning | Claude (`software-architect`) | The task files for one slice | **Owner approves** the slice's task plan; tasks become `Ready` |
| 5 | Implementation | Codex | Code, migrations, tests on a task branch; implementation notes | Codex sets the task `In Review` |
| 6 | Review | Claude (`code-reviewer`, `qa-reviewer`) | `reviews/TASK-###-*.md` | Every required review passes → `Reviewed` |
| 7 | Resolution | Codex, then Claude | Fixes; a new review round | Repeats until every required review passes |
| 8 | Merge | Owner merges the pull request; Codex records it | Task branch merged to `main`; task `Done` | Ready-to-merge conditions met |
| 9 | Slice acceptance | Owner | The working increment, demonstrated | **Owner accepts** the slice |

A **slice** is a small group of tasks that together deliver one capability the owner can
see working. Work is planned, built, and accepted a slice at a time.

The stages are a default order, not a waterfall. It is normal to design and build one
thin slice end to end before detailing the next. What is not optional: technical design
and implementation for a capability do not begin until its product requirements are
approved, and nothing is implemented without a `Ready` task.

## Approvals

The product owner's time is the scarcest resource in the project. Approval is asked for
where a decision is costly to reverse or changes what is being built — and not elsewhere.

**Owner approval is required for:**

| Milestone | What is approved |
|---|---|
| Product brief | Target customer, problem, goals, MVP scope and what is out of scope |
| Requirements baseline | The requirements for the MVP, or for the next slice |
| Architecture and technical specifications | The architecture, data model, API, and AI design a slice depends on |
| Every ADR | Each significant architectural decision, before it is built on |
| Slice task plan | The set of tasks for a slice, approved together |
| Slice acceptance | The finished, reviewed increment |
| Production and real-world actions | Each one, explicitly — see [below](#production-and-real-world-actions) |
| Any change to an approved document | A changed requirement, scope, specification, or superseded ADR |
| Conflicts and disputes | Conflicting requirements; a review finding that Codex disputes; an assumption that affects scope, cost, or architecture |

**No approval is requested for routine development decisions**, including:

- implementation detail within an approved specification: internal names, file layout,
  private helpers, and library choices within the chosen stack;
- test design, refactoring within a task's scope, and how review findings are fixed;
- the order of tasks within an approved slice;
- merging a task that is ready to merge;
- drafts, and edits to documents that do not change their meaning (typos, formatting,
  clarifications), index tables, and the traceability matrix;
- the wording of review reports.

These are decided by whichever system owns the work and recorded where the work lives —
the task's implementation notes, the review, or the document's change log — so the owner
can look at any of them without having been asked about each.

When it is unclear which side of the line a decision falls on, the test is: *would the
owner be surprised or need to undo something if they found out later?* If yes, ask.

Only the product owner approves, and silence is not approval. Claude records each
approval and its date in the document after the owner gives it.

## Production and real-world actions

Merging to `main` means a change is reviewed and integrated. **It authorises nothing
outside the development environment.** Each of the following requires the product
owner's explicit authorisation for that specific action:

- **Production deployment** — every deployment to an environment that real customers use.
- **Real customer communication** — any email, text message, notification, call, or
  other message sent to real customers or the public by the product or on its behalf.
- **Live payment processing** — switching any payment integration out of test mode, or
  any transaction that moves real money.
- **Paid infrastructure commitments** — starting or upgrading any paid service, plan, or
  contract, or anything else that incurs cost or accepts terms.

Consequently:

- Authorisation is specific and explicit. It is never inferred from an approved task,
  a passing review, a merged branch, or an earlier authorisation of something similar.
- Automated pipelines may build, test, and deploy to non-production environments. They
  never deploy to production as a result of a merge.
- Development and testing use test modes, sandboxes, and synthetic data — never real
  customers, live payment credentials, or real customer data.
- A task that will lead to one of these actions says so, and the action itself waits
  for the owner. Neither AI system performs one on its own initiative.

## Identifiers

| Thing | Format | Lives in |
|---|---|---|
| Functional requirement | `REQ-001` | `docs/requirements.md` |
| Non-functional requirement | `NFR-001` | `docs/requirements.md` |
| Acceptance criterion | `AC-1` (scoped to its task) | task file |
| Architecture decision | `ADR-0001` | `docs/decisions/0001-short-title.md` |
| Task | `TASK-001` | `tasks/TASK-001-short-slug.md` |
| Open question or conflict | `Q-001` | `docs/open-questions.md` |
| Review finding | `CR-1` (code), `QA-1` (QA), `FR-1` (focused), scoped to its review | review file |

IDs are never reused or renumbered. A withdrawn requirement keeps its ID and is marked
`Withdrawn`, so old tasks and reviews that cite it still make sense.

## Document status

Every specification document under `docs/` starts with a status header.

| Status | Meaning |
|---|---|
| `Draft` | Work in progress. Not authoritative. Must not be implemented. |
| `Approved` | The product owner approved it on the stated date. Authoritative. |
| `Superseded` | Replaced by another document or ADR, which is named. |

A change in meaning to an approved document requires re-approval of the change; add a
line to the document's change log saying what changed and why.

## Task lifecycle

```
Draft ──owner approves slice plan──▶ Ready ──▶ In Progress ──▶ In Review ──┐
                                                    ▲                      │ Claude reviews
                                                    │                      ▼
                                                    └── Changes Requested ◀┤
                                                        (Codex resolves)   │ every required review passes
                                                                           ▼
                                                                       Reviewed ──owner merges───▶ Done
```

| Status | Set by | Meaning |
|---|---|---|
| `Draft` | Claude | Being written. Not to be implemented. |
| `Ready` | Claude, after the owner approves the slice's task plan | Approved for implementation. |
| `In Progress` | Codex | Being implemented on `task/TASK-###-slug`. |
| `In Review` | Codex | Implementation notes are complete; awaiting review or re-review. |
| `Changes Requested` | Claude | A review found Blocker or Major issues. Back to Codex. |
| `Reviewed` | Claude | Ready to merge: the ready-to-merge conditions are met at the recorded commit. |
| `Done` | Codex | Merged to `main` by the owner, through the pull request, and the completion conditions are met. |
| `Blocked` | Either | Cannot proceed; the reason and the `Q-###` are stated in the task. |

### Task file ownership

A task file has three parts.

| Part | Owner | Contents |
|---|---|---|
| **Metadata header** | Shared | Status, slice, requirement and spec references, review level, branch, commits, dates |
| **Specification** — from the header down to `## Implementation notes (Codex)` | Claude | Goal, context, scope, specification, acceptance criteria, required tests, constraints |
| **Implementation notes** — from that heading down | Codex | What was built and why, how to verify it, deviations, questions, review responses |

Both systems update the metadata header, each within its own responsibilities:

- **Claude** sets the planning fields (slice, requirements, spec references,
  dependencies, review level, focused-review areas, dates), the statuses `Draft`,
  `Ready`, `Changes Requested`, and `Reviewed`, and the reviewed commit.
- **Codex** sets the statuses `In Progress`, `In Review`, and `Done`, the branch name,
  and the merge commit.
- **Either** may set `Blocked`, with the reason.

The separation below the header is strict. Codex never edits the specification; Claude
never edits the implementation notes. Each raises problems with the other's part in its
own: Codex under "Questions / spec issues", Claude in a review.

### What every task contains

A task is not `Ready` unless it has:

- the requirement IDs it implements;
- a goal, the context, and what is in and out of scope;
- the specification, or links to the exact approved spec sections;
- **acceptance criteria** — each one observable, testable, numbered (`AC-1`), citing a
  requirement, and written with concrete values, including the failure and boundary
  cases that matter;
- the tests that are required;
- its review level, and any focused-review areas it touches;
- the **definition of done** below, plus anything task-specific added to it.

A good task is small enough to implement and review in one sitting, delivers something
verifiable, and can be understood without the conversation that produced it.

### Definition of done

Acceptance criteria say what *this* task must achieve. The definition of done is the
standard *every* task must also meet. It has two parts, because some conditions must
hold before a merge and others can only be true after it.

**Ready to merge** — Claude sets the task to `Reviewed`, and records the reviewed
commit, when all of these hold:

1. Every acceptance criterion is met.
2. Every acceptance criterion is covered by an automated test that would fail if the
   behaviour were wrong — or, where the task says it cannot be automated, by a
   documented manual check.
3. The [automated quality checks](#automated-quality-checks) pass on the reviewed commit.
4. The implementation notes are complete, and every deviation from the specification
   is declared.
5. Every review the task's level requires has a passing verdict that covers the final
   implementation commit; every Blocker and Major finding is resolved and verified by
   Claude; every Minor finding is fixed or answered.
6. Nothing is waiting on the owner: no disputed finding, no unresolved spec issue, no
   change to an approved document that has not been approved.
7. Documentation matches what was built (see [Keeping documentation current](#keeping-documentation-current)).
8. No secrets, credentials, or real customer data are committed.

**Complete** — Codex sets the task to `Done` when all of these hold:

1. Immediately before merging, Codex confirmed that the implementation has not changed
   since the reviewed commit (see [Review validity](#review-validity)).
2. The owner has merged the task branch to `main`, through its pull request.
3. The automated quality checks pass on `main` after the merge.
4. The merge commit is recorded in the task's metadata.

A task that is ready to merge is merged without a separate approval request. If the
checks fail on `main`, fixing them is the first priority and the fix is reviewed like
any other implementation change. Claude brings the traceability matrix and the task
index up to date afterwards, at the latest before the slice is presented for acceptance.

`Done` means integrated, not released. See
[Production and real-world actions](#production-and-real-world-actions).

## Automated quality checks

Every implementation change is checked automatically for:

- **unit tests**;
- **integration tests**;
- **linting**;
- **type checking**;
- **database migration validation**, whenever a change includes migrations — at
  minimum, that they apply cleanly to an empty database and to a database at the
  previous schema version.

How they run:

- Each check is one command, recorded in the Commands section of `AGENTS.md`. The same
  commands run on a developer machine and in continuous integration, so a result does
  not depend on where it was produced.
- **The checks also run in GitHub Actions**, on standard GitHub-hosted runners: on every
  pull request that targets `main`, on every push to `main`, and when started by hand.
  A task branch reaches `main` only through a pull request; nothing is pushed to `main`
  directly. Remote actions need the product owner's explicit authorisation: pushing a
  task branch is authorised once per task and then covers later pushes to that same
  branch until the task is complete; opening a pull request is authorised separately;
  a repository setting is authorised each time. No force push, and no rewriting of
  history that has been pushed. **The owner merges each pull request by hand**, after
  the checks pass and the task is `Reviewed`. The pipeline uses fictional test data and disposable test databases
  only, never local development credentials, and no paid usage. Checks that need the
  physical Mac or the iPhone are documented manual checks and are not part of it.
- The checks are set up in the first implementation slice, as a task specified by
  Claude and implemented by Codex, once the technology stack has been decided. A check
  that does not apply to the chosen stack is recorded as not applicable, with the
  reason, in `docs/architecture.md`.
- A failing check blocks `Reviewed` and blocks the merge. Checks are never skipped,
  disabled, or weakened to make a change pass; changing what the checks enforce is an
  implementation change and is reviewed as one.
- The pipeline stays simple and fast. It never deploys to production.

A CI result for the exact commit under review is machine-produced evidence that the
checks pass, and reviewers may rely on it. They still read the tests, and run whatever
they need to see behaviour for themselves.

## Review

### Review levels

Review depth follows risk.

| Level | Applies to | Reviews required |
|---|---|---|
| **Standard** | Any change to application functionality — anything a user, another system, or the stored data could observe | An independent code review **and** an independent QA review. Mandatory. |
| **Lightweight** | Low-risk, non-functional changes: formatting, comments, renames that change no behaviour, developer documentation, editor and tooling configuration | One short code review confirming that the change is non-functional as claimed and that the checks pass |
| **Focused** — in addition to Standard | A change that touches **payments**, **authentication or authorisation**, **database migrations**, or a **customer-facing AI integration** | The two Standard reviews, plus one focused review per area touched |

- **Standard** is the default. A change is not Lightweight if it could alter runtime
  behaviour, dependencies, stored data, security, or what the quality checks enforce.
- **A focused review** is a separate pass by `code-reviewer`, briefed with that one
  area and nothing else, against the specification for it: money, idempotency, and
  provider handling for payments; every entry point and tenant boundary for
  authentication; safety on existing data and agreement with `docs/data-model.md` for
  migrations; grounding, guardrails, fallbacks, evaluation results, and cost limits
  against `docs/ai-design.md` for AI integrations. It produces its own report.
- **Claude sets the level in the task**, and the owner sees it when approving the slice
  plan. The level is a prediction; the diff decides. A reviewer who finds that a
  Lightweight change alters behaviour, or that a change touches a focus area the task
  did not name, raises the level and says so in the report. A level is never lowered
  once implementation has started without the owner's agreement.
- Documents Claude writes under `docs/` go through document approval, not code review.

### Review principles

- **Reviewers examine the actual implementation changes** — the diff of the task branch
  against `main` and the code as it stands — not a description of them. Codex's
  implementation notes tell a reviewer where to look; they are never evidence.
- **The standard is the approved requirements and specifications.** Reviewers read
  those first, form their own expectation of a correct implementation, and only then
  inspect the code.
- **Reviewers are independent.** They are briefed with the task ID and branch only, not
  with anyone's opinion of the work, and reviewers do not see each other's reports
  before writing their own.
- **Reviewers do not modify application code, tests, or configuration — ever.** They
  report; Codex fixes.
- Every finding states its severity, location, the requirement or specification it
  relates to, why it matters, and a suggested direction.

### What every review records

A review report is valid only if it records:

- the **task ID**;
- the **branch name**;
- the **base commit SHA** — the commit on `main` the branch was compared against;
- the **reviewed implementation commit SHA** — the exact commit that was inspected;
- the **test results** — each check that was run, with its command and outcome, or the
  CI run for the reviewed commit;
- the **review date**;
- the review type, the round, and the verdict.

Full SHAs are recorded, so there is never doubt about which code a verdict refers to.

### Review validity

A verdict applies to the implementation as it stood at the reviewed commit, and to
nothing after it.

- **Every later implementation change must be reviewed before merging.** Implementation
  means everything that is not documentation: code, tests, migrations, configuration,
  dependencies, CI, and infrastructure.
- **Later changes get a delta review**, not a repeat of the whole review: the reviewer
  inspects the diff from the last reviewed commit to the new one. Each review the
  task's level requires must cover the final implementation commit, by a full review or
  a delta review.
- **Documentation-only commits do not invalidate a verdict.** Commits after the
  reviewed commit that touch only `reviews/`, `tasks/`, or `docs/` — review reports,
  task metadata, implementation notes, review responses — leave every approval
  standing. This is checked mechanically, by listing the files changed since the
  reviewed commit (`git diff --name-only <reviewed-sha>..HEAD`).
- **A changed standard reopens the review.** If the meaning of the task's specification,
  or of an approved document it cites, changes after review, the affected part is
  reviewed again against the new text.
- **Bringing a branch up to date with `main`** leaves approvals standing when it needs
  no conflict resolution in implementation files and the checks pass on the result.
  Resolving a conflict in an implementation file is an implementation change.
- **Codex checks this immediately before merging.** If the implementation has changed
  since the reviewed commit, it does not merge; it sets the task back to `In Review`.

### Severities and verdicts

| Severity | Meaning | Effect |
|---|---|---|
| `Blocker` | Violates an approved requirement or ADR, is a security or data-integrity defect, or an acceptance criterion is not met. | Must be fixed. |
| `Major` | Likely bug, missing test for an acceptance criterion, undeclared deviation from the specification, or significant unjustified complexity. | Must be fixed. |
| `Minor` | Maintainability or clarity issue with low risk. | Fix or justify. |
| `Note` | Observation, praise, learning point, or suggestion for later. | No action required. |

| Verdict | When |
|---|---|
| `Approve` | No Blocker, Major, or Minor findings. |
| `Approve with notes` | Only Minor findings and Notes. |
| `Changes Requested` | Any Blocker or Major finding. |

If a reviewer finds that the *specification* is wrong rather than the code, that is
reported as a spec issue for Claude's architect to resolve — it is not held against the
implementation.

### Resolving findings

1. **Codex evaluates each finding** rather than applying it mechanically. For each one
   it either fixes it on the same task branch, or — if it believes the finding is
   mistaken — disputes it with its reasoning. Blocker and Major findings must be fixed
   or disputed; Minor findings are fixed or answered.
2. **Codex records the outcome** per finding ID under "Review responses" in the task
   file and sets the task back to `In Review`.
3. **Claude verifies.** The reviewer that raised the findings checks each one against
   the changed code — not against Codex's description of the fix. A finding is closed
   only when the reviewer has seen it resolved. Every required review whose verdict
   does not yet cover the new commit then covers it with a delta review; a reviewer
   whose verdict already covers it is not run again.
4. **Each round is a new file** (`TASK-###-code-review-r2.md`). Earlier rounds are never
   edited; they are the history.
5. **Disputes go to the product owner.** A reviewer who is persuaded by Codex's
   reasoning withdraws the finding in the next round and says why. If the two still
   disagree, the owner decides.
6. **Three rounds is the limit.** A task still failing after its third round is
   escalated to the owner, because by then the problem is usually the task or the
   specification, not the code.

## Architecture decision records

Significant architecture decisions are recorded as ADRs in `docs/decisions/`. An ADR is
required **before** specifying or building any of the following:

- choosing or replacing a programming language, framework, database, hosting platform,
  AI provider, or model family;
- adding a deployable service or infrastructure component (queue, cache, search engine,
  vector store, background worker platform);
- the tenancy model, authentication and authorisation approach, or who owns which data;
- the style of the public API or how clients integrate;
- anything expensive to reverse once data or customers depend on it;
- any departure from an already accepted ADR.

An ADR is not needed for library choices within the chosen stack, internal refactors,
naming, or anything that can be changed in an afternoon.

Claude proposes an ADR; the product owner accepts it. ADRs are immutable once accepted.
To change a decision, write a new ADR that supersedes the old one, so the reasoning
trail stays intact.

## Keeping documentation current

The documents are only a source of truth while they are true. Whenever an approved
requirement or the architecture changes, the documentation is updated as part of that
change — not afterwards.

- **A requirement changes:** `docs/requirements.md` is updated first and approved (see
  below), then every specification, task, and traceability row it affects.
- **The architecture changes:** a new ADR is accepted, and in the same change
  `docs/architecture.md` and any affected data, API, and AI specifications are brought
  into line, with the superseded ADR marked.
- **Implementation shows the specification was wrong:** the specification is corrected
  and approved. Code and documents are never left disagreeing. A deviation that is to
  be kept is a change to an approved document and is approved as one.
- **Every such change** is recorded in the document's change log, and the document
  index and traceability matrix are updated.
- **Reviewers check it.** Code that contradicts an approved document is a finding;
  a document that no longer describes the system is a spec issue. A task is not ready
  to merge until the documentation matches what was built.

### Changing an approved requirement

1. The owner requests or agrees to the change.
2. `business-analyst` drafts it, checks it for conflicts, and lists the specifications,
   ADRs, tasks, and already-built code it affects.
3. The owner approves the change with that impact in view.
4. Affected specifications and tasks are updated; work already `Done` that no longer
   complies gets a new task rather than a silent edit.

## Conflicts and open questions

Before writing or changing a requirement, specification, or task, check it against the
approved documents. A conflict exists when two statements cannot both be satisfied —
two requirements, a requirement and an ADR, a new request and an approved document.

When a conflict or blocking question is found:

1. Stop work on the affected area. Unaffected work may continue.
2. Record it in `docs/open-questions.md` as `Q-###`: both statements quoted with their
   locations, the impact, the options, and a recommendation.
3. Ask the product owner. Only the owner resolves it.
4. Record the resolution, update the affected documents, and get them re-approved.

Assumptions are treated the same way. An assumption that affects scope, cost, or
architecture is logged as a question, not written into a document as though it were a
fact; business decisions are the owner's and are never made by default.

## Traceability

`docs/traceability.md` maps every requirement to the tasks that implement it and the
reviews that verified it.

- Requirements cite the product-brief goal they serve.
- Tasks cite the requirement IDs they implement; each acceptance criterion cites one.
- Tests are findable from the acceptance criterion they cover.
- Review findings cite the requirement or specification section they concern.

The matrix is updated when a requirement is added, changed, or withdrawn; when a task is
created or changes status; and when a review verdict is recorded. Two things are flagged
whenever they appear: a requirement with no task (a gap), and a task or code with no
requirement (scope creep).

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-12 | Initial draft | — |
| 2026-12-12 | Added Roles, shared-repository, Principles, Approvals, definition of done, finding-resolution loop, and documentation-currency sections. Replaced per-task owner approval and acceptance with approval of a slice's task plan and acceptance of the finished slice; tasks meeting the definition of done are merged by Codex without a separate approval. | Methodology approved by the owner, subject to the refinements below |
| 2026-12-12 | Owner's refinements: definition of done split into ready-to-merge and complete; reviews record task, branch, base and reviewed commit SHAs, test results, and date; verdicts bound to the reviewed commit, with delta reviews for later changes and documentation-only commits exempt; automated quality checks and GitHub Actions; three-part task file with shared metadata header; production and real-world actions require explicit authorisation; Standard, Lightweight, and Focused review levels; practical-process principle; implementation reasoning added to the learning principle. | Product owner, 2026-12-12 |
| 2026-12-14 | Automated quality checks: GitHub Actions from the first task, triggered by pull requests to `main`, pushes to `main` and by hand (previously "every push to a task branch"); a task reaches `main` only through a pull request; remote pushes, pull requests and repository settings need the owner's explicit authorisation; no paid usage. | Product owner, 2026-12-14 |
| 2026-12-14 | Remote actions: a task branch's pushes authorised once per task; a pull request authorised separately; no force push or rewriting of pushed history; the owner merges each pull request by hand, and Codex then records the merge and sets `Done` (previously Codex merged). | Product owner, 2026-12-14 |
