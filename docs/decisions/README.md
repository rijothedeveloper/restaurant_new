# Architecture decision records

An ADR captures one significant decision: the situation, the options, what was chosen,
and what it costs. Its value comes later, when someone — usually you, six months on —
asks "why on earth did we do it this way?" and the answer is written down, along with
the conditions under which it should be reconsidered.

When an ADR is required is defined in
[../workflow.md](../workflow.md#architecture-decision-records).

## Rules

- One decision per ADR. File name `NNNN-short-title.md`, numbered in sequence.
- Start from [0000-template.md](0000-template.md).
- Claude proposes (`Proposed`); only the product owner accepts (`Accepted`).
- Accepted ADRs are not edited. To change a decision, write a new ADR and mark the old
  one `Superseded by ADR-NNNN`. The trail of reasoning is the point.
- Every ADR provides the owner's eleven items and answers the five teaching questions
  (owner, 2026-12-13; the template shows where each goes). Within that, stay tight: no
  padding. If one ADR needs several unrelated sets of options, it is probably several
  decisions.
- ADRs are presented to the owner in review groups of at most five related decisions.
  The groups, their order and the decisions still to be drafted are in the decision map
  in [../architecture.md](../architecture.md#12-decision-map).

## Index

| ADR | Title | Group | Status | Date |
|---|---|---|---|---|
| [0001](0001-multi-model-development-workflow.md) | Multi-model development workflow | — | Accepted | 2026-12-12 |
| [0002](0002-architecture-style.md) | Architecture style: a modular monolith with one ordering engine and interface adapters | 1 | Accepted | 2026-12-13 |
| [0003](0003-backend-language-and-framework.md) | Backend language and framework: Python, FastAPI and Pydantic | 2 | Accepted | 2026-12-13 |
| [0004](0004-primary-database.md) | Primary database: PostgreSQL 18, run in a container by Docker Compose in Stage A | 2 | Accepted | 2026-12-13 |
| [0005](0005-data-access-and-migrations.md) | Data access and schema migrations: native SQL, and plain-SQL versioned migrations | 2 | Accepted | 2026-12-13 |
| [0006](0006-web-front-end-and-deployables.md) | Web front end and deployables: a React and TypeScript application served by the backend | 2 | Accepted | 2026-12-13 |
| [0007](0007-one-restaurant-or-many.md) | One restaurant or many: one restaurant in operation, every record owned by a restaurant, no isolation built | 3 | Accepted | 2026-12-13 |
| [0008](0008-order-submission-integrity.md) | Order submission integrity: a stored review, one order per cart, and one lock per cart | 3 | Accepted | 2026-12-13 |
| [0009](0009-browser-identity-without-sign-in.md) | Tying a browser to its cart and its orders without sign-in: an opaque token in a cookie the page cannot read | 3 | Accepted | 2026-12-13 |
| [0010](0010-live-updates.md) | Live updates to open screens: one held-open connection per tab that says "ask again" | 3 | Accepted | 2026-12-13 |
| [0011](0011-api-style.md) | API style and how clients integrate: JSON over HTTP — things to read, engine commands to change, outcomes as typed answers | 3 | Accepted | 2026-12-13 |
| [0012](0012-refinements-from-the-data-model.md) | Refinements to ADR-0005 and ADR-0008 arising from the data model: two founder commands in the lock order, a revision counter as the witness, a narrower deadlock claim, one refusing trigger | 3 | Accepted | 2026-12-13 |
| [0013](0013-database-roles.md) | Database roles in Stage A: bootstrap, migration and runtime are three roles; refines ADR-0004 item 5 | 2 | Accepted | 2026-12-13 |
| [0014](0014-terraform-for-cloud-infrastructure.md) | Terraform describes cloud infrastructure, when there is any; nothing changes in Stage A | 5 | Accepted | 2026-12-14 |
