# Handoff — state of the project on 2026-12-13

For Codex and for any new session. This file points to the documents; it does not replace
them. Where it differs from a document under `docs/`, the document decides.

## Where things stand

- **No application code exists, and none is authorised yet.** There are no `Ready` tasks.
- **Approved:** `docs/workflow.md`, `docs/product-brief.md`, `docs/requirements.md`
  (Stage A baseline, 2026-12-13).
- **Accepted decisions:** ADR-0001 to ADR-0011 in `docs/decisions/` (index in its
  `README.md`). Each accepted record ends with an "Acceptance" section holding the
  owner's directions — read it with the record.
- **Draft, not authoritative:** `docs/architecture.md`, `docs/voice-feasibility-plan.md`.
- **Not written yet:** `docs/data-model.md`, `docs/api.md`, `docs/ai-design.md`, any task.
- The repository is local only. There is no remote, and none may be added without the
  owner's authorisation.

## The decided stack, in one place

| Decision | Record |
|---|---|
| One application; one ordering engine; thin channel adapters; boundaries checked by an import rule | ADR-0002 |
| Python 3.14, FastAPI, Pydantic 2 | ADR-0003 |
| PostgreSQL 18 in Docker Compose, database only, loopback ports; a separate test server | ADR-0004 |
| Native SQL through asyncpg; plain-SQL migrations with dbmate | ADR-0005 |
| React, TypeScript and Vite, built and served by FastAPI | ADR-0006 |
| One restaurant in operation, every record owned by a restaurant; an architectural exception, no requirement behind it | ADR-0007 |
| Stored review, cart change count, one order per cart, cart lock then menu lock | ADR-0008 |
| Opaque browser token in an HttpOnly cookie; no sign-in in Stage A | ADR-0009 |
| Server-sent events with a once-a-second change-stamp tick | ADR-0010 |
| JSON over HTTP; typed business outcomes with fitting HTTP status codes; structured errors | ADR-0011 |

Development tools (uv, pytest, Ruff, a type checker, the front-end equivalents) are
proposed in `docs/architecture.md` section 8.5 and fixed in the foundations task.

## Outstanding decisions (owner)

- **Q-024** (`docs/open-questions.md`): AS-1 name and phone in the first slice; AS-2 the
  iPhone phone-check procedure; AS-7 the five-second alert in a hidden tab — to be
  validated, not assumed; AS-8 installing Docker and accepting its terms, which are the
  owner's own actions.
- **Q-025**: whether a frozen or discarded dashboard tab counts as "Operational"; a
  wording difference to settle before Stage C.
- **Q-022, Q-023**: the voice experiment's consent gate and plan. Separate from Stage A.
- **Q-002 to Q-007**: legal questions; consultation dates under Q-007.
- **Group 4** (AI provider, model, orchestration, evaluation tooling) — needed before
  milestone A3. **Group 5** (hosting, sign-in, containers for deployment, telemetry) —
  before any external deployment; not part of Stage A.

## Remaining design work (Claude)

1. `docs/data-model.md` for the first slice, on ADR-0004, 0005, 0007 and 0008 — including
   migration testing, database initialisation, restaurant-scoped constraints, and the
   check of database identity and credentials before destructive test operations.
2. `docs/api.md` for the first slice, on ADR-0009 to ADR-0011.
3. `docs/architecture.md` completed (sections 8.1 to 8.5) and put to the owner for approval.
4. `docs/ai-design.md` and the Group 4 records.
5. Task plans, each approved by the owner before any task is `Ready`.
6. Housekeeping: record D-8 as decided in the brief's decision table; update the
   "Current state" paragraph of `CLAUDE.md`.

## Next implementation milestones (Codex — none started)

Milestones A0 to A5 are defined in `docs/requirements.md` and mapped in
`docs/architecture.md` section 6. In order:

1. **Foundations slice (A0):** repository layout, the automated quality checks, the
   Compose file and its isolation checks, the import-boundary rule, an empty engine.
   The commands it fixes are recorded in `AGENTS.md`.
2. **First end-to-end slice:** menu → cart → validation → order submission → restaurant
   dashboard → staff acknowledgement (`docs/architecture.md` section 5).
3. Later slices follow the milestones; the AI conversation waits for Group 4.

Nothing here authorises implementation, a paid service, an external deployment, or
publication to a remote repository.
