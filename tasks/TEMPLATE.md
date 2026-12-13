# TASK-000: <imperative title — what will exist when this is done>

| Field | Value | Set by |
|---|---|---|
| **Status** | Draft | Claude: Draft, Ready, Changes Requested, Reviewed · Codex: In Progress, In Review, Done |
| **Slice** | <slice name> | Claude |
| **Requirements** | REQ-###, NFR-### | Claude |
| **Architecture documents** | docs/architecture.md#…, docs/api.md#…, docs/data-model.md#…, ADR-NNNN | Claude |
| **Depends on** | TASK-### or — | Claude |
| **Review level** | Standard \| Lightweight | Claude |
| **Focused review** | None \| Payments \| Authentication \| Database migration \| Customer-facing AI | Claude |
| **Created** | YYYY-MM-DD | Claude |
| **Ready on** | — | Claude |
| **Branch** | `task/TASK-000-short-slug` | Codex |
| **Reviewed commit** | — (full SHA, when set to Reviewed) | Claude |
| **Merge commit** | — (full SHA, when set to Done) | Codex |

_The header is shared: each system updates the fields in its "Set by" column. Below it,
the specification belongs to Claude and the implementation notes belong to Codex._

## Objective

One or two sentences: the outcome, and who benefits.

## Context

Why this task exists and where it fits. What already exists that it builds on. Enough
background that someone with no access to the conversation understands the purpose.

## Implementation scope

What this task builds.

- …

## Out of scope

Functionality deliberately excluded, and which task covers it, if any.

- …

## Specification

State what must be built and the binding constraints; leave ordinary implementation
detail to the implementer. Everything needed is written here or quoted from the linked
approved document — the implementer has no access to any conversation. Write "None" in
a subsection that does not apply; do not delete it.

### Behaviour

What the system does, step by step, from trigger to outcome.

### Database changes

Tables, columns, types, constraints, indexes, and data migrations this task adds or
alters, as specified in `docs/data-model.md` — or "None".

### API contracts

Each operation added or changed: method and path, authentication, request and response
shapes, validation, status codes — as specified in `docs/api.md` — or "None".

### Business rules

The domain rules this task must enforce, each citing its requirement.

- **BR-1** (REQ-###): …

### Error handling

Each failure the task must handle: the condition, what the user or caller sees, what is
logged, and what state the system is left in.

| Condition | Response | State afterwards |
|---|---|---|
| | | |

## Acceptance criteria

Each criterion is observable, testable, and cites a requirement.

- [ ] **AC-1** (REQ-###): Given … when … then …
- [ ] **AC-2** (REQ-###): …

## Required tests

The cases that must be covered by automated tests, including failure paths and
boundaries. Note anything that can only be verified manually, and how.

- …

## Definition of done

The [definition of done](../docs/workflow.md#definition-of-done) applies in full. In
addition, for this task:

- … (or "Nothing task-specific")

If this task leads to a production or real-world action (deployment, customer
communication, live payments, a paid commitment), name it here. The action itself waits
for the product owner's explicit authorisation.

## Constraints and notes for the implementer

Security, tenancy, performance, or compatibility constraints; things that must not
change; known pitfalls.

- …

## Why it is designed this way

A short explanation of the key design choice in this task and the alternative that was
not taken — for the product owner's learning, and so the implementer does not
"improve" it away.

---

## Implementation notes (Codex)

_Everything below this line is written by Codex. Do not edit the specification above;
raise problems with it under "Questions / spec issues"._

### Summary

What was built.

### Files changed

- …

### Implementation decisions and reasoning

The notable choices made where the specification left room, the alternative considered,
and why this one — written for the product owner to learn from.

### How to run and verify

Exact commands, and what to look for.

### Check results

| Check | Command | Result |
|---|---|---|
| Unit tests | | |
| Integration tests | | |
| Lint | | |
| Type check | | |
| Migration validation | | n/a if no migrations |

Commit the results refer to: `<full SHA>`

### Acceptance criteria → tests

| Criterion | Test(s) |
|---|---|
| AC-1 | `path/to/test_file::test_name` |

### Deviations from spec

Each deviation and the reason, or "None".

### Questions / spec issues

Ambiguities, contradictions, or problems found in the specification, or "None".

### Follow-ups suggested

Things noticed but deliberately not done, or "None".

### Review responses

_Added after each review round._

| Finding | Evaluation | Action taken |
|---|---|---|
| CR-1 | Agreed \| Disputed — reason | … |
