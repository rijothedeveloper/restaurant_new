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
| _none yet_ | | | | | | |
