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
| [decisions/](decisions/) | Architecture decision records | `software-architect` | ADR-0001 accepted; ADR-0002, 0003, 0005 and 0006 accepted by the owner 2026-12-13; ADR-0004 (revised) and ADR-0007 to ADR-0011 (group 3) accepted by the owner 2026-12-13 |
| [discovery-notes.md](discovery-notes.md) | Working record of discovery: the owner's inputs verbatim, interview answers, research. Input to the brief, never authoritative | `product-manager` | Live |
| [customer-discovery-kit.md](customer-discovery-kit.md) | What the owner takes to restaurants: interview guide, qualification criteria, data requests, pilot terms | `product-manager` | Draft |
| [product-brief.md](product-brief.md) | Vision, users, goals, the four stages and their scope, success measures, outstanding decisions | `product-manager` | Approved 2026-12-12; last changed, with the owner's approval, 2026-12-13; a pointer line added 2026-12-18, no change of meaning |
| [requirements.md](requirements.md) | Functional and non-functional requirements, business rules and AI evaluation criteria, with acceptance criteria. Stage A only so far | `business-analyst` | Approved 2026-12-13 (Stage A) |
| [voice-feasibility-plan.md](voice-feasibility-plan.md) | Plan for Step 1 of the voice feasibility experiment (D-19): dataset, scoring, criteria, limitations, candidate services and the consent gate. Authorises nothing | `ai-architect` | Draft |
| [pos-plan.md](pos-plan.md) | Plan for a native POS as Stage E (Q-033, Q-034): evaluation of the request, gap analysis, what is reused, what to change now and what can wait, architecture, offline, payments (Square and Helcim behind one provider boundary), entities, contracts, hardware, backlog, estimates, risks, readiness. Authorises nothing | Claude (main session) | Draft |
| [pos-implementation-backlog.md](pos-implementation-backlog.md) | Task-level backlog for Stage E, from pos-plan.md: 112 entries across E1, E2, EH, E3 and E4, each with scope, dependencies, expected modules, database and API changes, acceptance criteria, tests, failure cases, hours and definition of done; unresolved decisions listed apart. Not `tasks/` files. Authorises nothing | Claude (main session) | Draft |
| [architecture.md](architecture.md) | Components and their boundaries, the first slice, the proposed stack, cross-cutting design, the decision map | `software-architect` | Approved — Product owner, 2026-12-14 |
| [api.md](api.md) | API contract for the first slice: addresses, bodies, outcome and status codes, the cookie, the live-update stream | Claude (main session) | Approved — Product owner, 2026-12-13 |
| [ui-design.md](ui-design.md) | Screens and interaction flows for the first slice | `ux-designer` | Approved — Product owner, 2026-12-13 |
| [data-model.md](data-model.md) | Entities, schema, constraints, transactions and locking, restaurant scoping, migrations, data handling | `database-architect` | Approved — Product owner, 2026-12-13 |
| [security.md](security.md) | Stage A threat model, isolation, database roles, cookie and order access, input handling, privacy, logging, secrets, AI boundaries, timeouts, security tests; what is mandatory now, before a pilot, and later | `security-architect` | Approved — Product owner, 2026-12-13 |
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
