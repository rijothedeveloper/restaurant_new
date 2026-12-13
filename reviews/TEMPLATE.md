# TASK-000 — <Code | QA | Focused: area | Lightweight> review, round 1

| | |
|---|---|
| **Task ID** | [TASK-000](../tasks/TASK-000-short-slug.md) |
| **Review type** | Code \| QA \| Focused: <area> \| Lightweight |
| **Round** | 1 (full) \| 2 (delta from `<previously reviewed full SHA>`) |
| **Reviewer** | code-reviewer \| qa-reviewer |
| **Review date** | YYYY-MM-DD |
| **Branch** | `task/TASK-000-short-slug` |
| **Base commit** | `<full SHA on main the branch was compared against>` |
| **Reviewed commit** | `<full SHA of the implementation commit inspected>` |
| **Verdict** | Approve \| Approve with notes \| Changes Requested |

_All of the fields above are required. This verdict applies to the implementation at
the reviewed commit only; later implementation changes need a delta review._

## Summary

Two to four sentences: what was reviewed, the overall judgement, and the most important
thing the owner should know.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Major | 0 |
| Minor | 0 |
| Note | 0 |

## Reviewed against

The approved documents used as the standard, with their status.

- Requirements: REQ-###, NFR-###
- Specs: docs/…#section
- ADRs: ADR-NNNN

## Test results

Each check, at the reviewed commit: the exact command and its result, or the CI run for
that commit. State plainly anything that could not be run or verified, and why.

| Check | Command or CI run | Result |
|---|---|---|
| Unit tests | | |
| Integration tests | | |
| Lint | | |
| Type check | | |
| Migration validation | | n/a if no migrations |

## Requirement coverage

_Full Code and QA reviews._ One row per acceptance criterion. "Evidence" is what the
reviewer personally verified.

| Criterion | Requirement | Met? | Evidence (code and test locations) | Notes |
|---|---|---|---|---|
| AC-1 | REQ-### | Yes \| No \| Partly \| Not verified | `path/file:line`, `path/test:line` | |

## Previous findings

_Round 2 and later only._ Each finding from the previous round, checked against the
changed code — not against the implementer's description of the fix.

| Finding | Codex's response | Verified? | Evidence |
|---|---|---|---|
| CR-1 | Fixed \| Disputed | Resolved \| Not resolved \| Withdrawn | `path/file:line` |

## Findings

### CR-1 — <short title> · Blocker | Major | Minor | Note

- **Location:** `path/to/file:line`
- **Reference:** AC-# / REQ-### / docs/…#section / ADR-NNNN
- **What:** the problem, concretely, with the input or scenario that triggers it.
- **Why it matters:** the real consequence, and the principle behind it.
- **Suggested direction:** how to approach the fix. Not a patch.

_(QA reviews number findings `QA-1`, …; focused reviews `FR-1`, ….)_

## Architecture compliance

_Code reviews only._ Whether the implementation follows the architecture, API, data, and
AI specs and all accepted ADRs. List any new dependency, component, or pattern, and
whether it needed an ADR.

## Review level and scope check

Whether the task's review level is right for what the diff actually contains — a
Lightweight change that alters behaviour, or a focus area (payments, authentication,
database migrations, customer-facing AI) touched but not named. Changes not accounted
for by the task, and deviations the implementation notes did not declare — or "None
found".

## Spec issues

Problems in the requirements, specs, or task itself (ambiguity, contradiction,
untestable criteria) for Claude's architect to resolve. These are not held against the
implementation.

## Worth learning from

Good decisions in the implementation, or concepts this review illustrates, briefly
explained for the product owner.
