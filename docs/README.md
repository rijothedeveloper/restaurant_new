# Documentation index

The documents here are the authoritative source of approved requirements and design.
A document is authoritative only when its status is `Approved`. How documents are
created, approved, and changed is described in [workflow.md](workflow.md).

## Documents

| Document | Purpose | Owner (Claude subagent) | Status |
|---|---|---|---|
| [workflow.md](workflow.md) | The development process, statuses, and ID schemes | main session | Approved 2026-12-12 |
| [traceability.md](traceability.md) | Requirement → task → review matrix | `business-analyst` | Live |
| [open-questions.md](open-questions.md) | Conflicts, questions, and assumptions awaiting the owner | all | Live |
| [decisions/](decisions/) | Architecture decision records | `software-architect` | — |
| [discovery-notes.md](discovery-notes.md) | Working record of discovery: the owner's inputs verbatim, interview answers, research. Input to the brief, never authoritative | `product-manager` | Live |
| [customer-discovery-kit.md](customer-discovery-kit.md) | What the owner takes to restaurants: interview guide, qualification criteria, data requests, pilot terms | `product-manager` | Draft |
| [product-brief.md](product-brief.md) | Vision, users, goals, the four stages and their scope, success measures, outstanding decisions | `product-manager` | Approved 2026-12-12; last changed, with the owner's approval, 2026-12-13 |
| [requirements.md](requirements.md) | Functional and non-functional requirements, business rules and AI evaluation criteria, with acceptance criteria. Stage A only so far | `business-analyst` | Approved 2026-12-13 (Stage A) |
| `architecture.md` | Components, stack, deployment, security, cross-cutting concerns | `software-architect` | Not started |
| `api.md` | API contracts | `software-architect` | Not started |
| `data-model.md` | Entities, schema, constraints, tenancy, data handling | `database-architect` | Not started |
| `ai-design.md` | AI features: models, prompts, grounding, guardrails, evaluation, cost | `ai-architect` | Not started |

Documents marked "Not started" are created when their stage begins, so that an empty
placeholder is never mistaken for an approved specification. Update this table whenever
a document is created or its status changes.

## Status header

Every specification document begins with:

```markdown
| | |
|---|---|
| **Status** | Draft |
| **Owner** | business-analyst |
| **Approved by / on** | — |
| **Last changed** | 2026-12-12 |
```

and ends with a change log:

```markdown
## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-12 | Initial draft | — |
```
