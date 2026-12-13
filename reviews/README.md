# Reviews

Independent review reports on implemented tasks. Written by Claude's `code-reviewer` and
`qa-reviewer` subagents. The review process, severities, and verdicts are defined in
[../docs/workflow.md](../docs/workflow.md#review).

## Rules

- Reviewers inspect the implementation against **approved requirements and specs**, by
  reading the code and running the tests themselves. The implementer's notes are a map,
  not evidence.
- **Reviewers do not modify application code, tests, or configuration.** They report
  findings; Codex makes the fixes. The reviewer subagents have no file-writing tools —
  the main Claude session saves each report here exactly as returned.
- Which reviews a task needs depends on its
  [review level](../docs/workflow.md#review-levels): code and QA reviews for any change
  to application functionality, one lightweight review for a low-risk non-functional
  change, and an extra focused review for payments, authentication, database
  migrations, and customer-facing AI.
- One file per review, created from [TEMPLATE.md](TEMPLATE.md):
  - `TASK-###-code-review.md`
  - `TASK-###-qa-review.md`
  - `TASK-###-focused-<area>-review.md`
  - `TASK-###-light-review.md`
- Every report records the task ID, branch, base commit SHA, reviewed commit SHA, test
  results, and review date. A verdict covers the implementation at the reviewed commit
  only; later implementation changes get a delta review before merging, while commits
  that touch only `reviews/`, `tasks/`, or `docs/` leave approvals standing.
- A re-review after changes is a new file with a round suffix (`TASK-###-code-review-r2.md`).
  Earlier rounds are never edited or deleted; they are the history.
- Codex evaluates each finding, fixes or disputes it, and answers in the task's "Review
  responses". It does not edit review files.
- Claude then verifies each fix against the changed code in a new round. A finding is
  closed only when the reviewer has seen it resolved.
- Disagreements that survive a round are decided by the product owner. A task failing
  three rounds is escalated.

## Index

| Task | Review | Round | Reviewed commit | Verdict | Date |
|---|---|---|---|---|---|
| _none yet_ | | | | | |
