# Tasks

Implementation task definitions. Claude writes them from approved requirements and
specs; the product owner approves them; Codex implements them. The lifecycle and status
values are defined in [../docs/workflow.md](../docs/workflow.md#task-lifecycle).

## Rules

- One file per task: `TASK-###-short-slug.md`, created from [TEMPLATE.md](TEMPLATE.md).
  Numbers are sequential and never reused.
- Tasks are planned a slice at a time — a slice is a small group of tasks that delivers
  one capability the owner can see working. The owner approves a slice's task plan as a
  whole, which makes its tasks `Ready`.
- A task may be implemented only when its status is `Ready`.
- Every task has numbered, testable acceptance criteria and is subject to the
  [definition of done](../docs/workflow.md#definition-of-done).
- Every task lists the requirement IDs it implements, and every acceptance criterion
  cites one. No requirement, no task.
- The file has three parts. The metadata header is shared: Claude and Codex each update
  the fields their responsibilities cover. Below it, the specification belongs to
  Claude and the implementation notes — from `## Implementation notes (Codex)` down —
  belong to Codex. Neither edits the other's part. See
  [task file ownership](../docs/workflow.md#task-file-ownership).
- A task must be understandable on its own. Codex has no access to the conversation that
  produced it, so anything that matters is in the task or in a document it links to.
- Keep tasks small: one coherent, verifiable outcome, reviewable in one sitting.
- Bugs found after a task is `Done` get a new task that cites the original.

## Roadmap

Tasks in dependency order: a task appears below everything it depends on, so the table
reads top to bottom as the order of work.

| Task | Slice | Title | Requirements | Review level | Depends on | Status |
|---|---|---|---|---|---|---|
| [TASK-001](TASK-001-project-skeleton-and-quality-checks.md) | A0 — Foundations | Project skeleton, quality checks and the first GitHub Actions workflow | None (NFR-020; ADRs; workflow) | Standard | — | Reviewed (2026-12-14) at `ecdecb6`; merged as `b7eaebd`; `Done` is Codex's to record |
| [TASK-002](TASK-002-database-roles-and-migration-pipeline.md) | A0 — Foundations | Database, roles and migration pipeline | None (NFR-012, NFR-033; ADR-0004, ADR-0005, ADR-0013) | Standard + focused: database migration; authorisation | TASK-001; Docker Desktop installed by the owner | Reviewed (2026-12-15); merged by the owner through pull request 4 on 2026-12-15; Codex records `Done` |
| [TASK-003](TASK-003-server-shell-request-pipeline-and-isolation.md) | A0 — Foundations | Server shell, request pipeline and isolation | None (NFR-015, NFR-020, NFR-033; ADR-0011) | Standard + focused: authorisation | TASK-002 | Draft — approved in structure; becomes `Ready` when TASK-002 is `Done` |
| [TASK-004](TASK-004-phone-check-mode-and-iphone-verification.md) | A0 — Foundations | Phone-check mode and the iPhone verification | None (NFR-033) | Standard + focused: authorisation | TASK-003 | Draft — approved in structure; becomes `Ready` when TASK-003 is `Done` |

The slice plan is [PLAN-A0-foundations.md](PLAN-A0-foundations.md) (approved 2026-12-14).

**After the foundations:** the first end-to-end slice (menu to staff acknowledgement),
then the later Stage A milestones. **Before an external pilot, not yet planned as
tasks:** cloud infrastructure described with Terraform under `infra/terraform/`
(ADR-0014), after the hosting decision. No current task needs Terraform or a cloud
credential.
