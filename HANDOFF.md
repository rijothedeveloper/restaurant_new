# Handoff — state of the project on 2026-12-13

For Codex and for any new session. This file points to the documents; it does not replace
them. Where it differs from a document under `docs/`, the document decides.

## Where things stand

- **No application code exists, and none is authorised yet.** There are no `Ready` tasks.
- **Approved:** `docs/workflow.md`, `docs/product-brief.md`, `docs/requirements.md`
  (Stage A baseline, 2026-12-13).
- **Approved:** `docs/data-model.md`, `docs/security.md`, `docs/api.md` and `docs/ui-design.md` (2026-12-13); `docs/architecture.md` (2026-12-14).
- **Limit of the first slice:** isolated development, demonstration and verification only. Its dashboard cannot show a lost connection (REQ-065 is A4); a working indicator is mandatory before any live pilot.
- **Accepted decisions:** ADR-0001 to ADR-0013 in `docs/decisions/` (index in its
  `README.md`). Each accepted record ends with an "Acceptance" section holding the
  owner's directions — read it with the record.
- **Draft, not authoritative:** `docs/voice-feasibility-plan.md`; `docs/pos-plan.md` (a plan for a native POS as a later stage — it authorises nothing and changes nothing in Stage A); `docs/pos-implementation-backlog.md` (that plan broken into task-sized entries — not `tasks/` files, none `Ready`, nothing for Codex to implement); none of the foundations documents.
- **Not written yet:** `docs/ai-design.md`, any task.
- The repository has one remote, `origin` on GitHub, added and first pushed at the owner's
  instruction on 2026-12-13. Each later push still needs the owner's instruction.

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
- **Native POS (Q-033, Q-034 — resolved 2026-12-18):** planned as Stage E in the Draft `docs/pos-plan.md`. The owner's payment-processor decisions of 2026-12-18 (Square, then Helcim, behind one provider boundary) are in its section 9. Awaiting the owner: the six proposed changes to approved documents in its section 19.1 (PC-1 to PC-6). Until then the brief's exclusions stand, and nothing about Stage A changes.
- **Q-025**: whether a frozen or discarded dashboard tab counts as "Operational"; a
  wording difference to settle before Stage C.
- **Q-022, Q-023**: the voice experiment's consent gate and plan. Separate from Stage A.
- **Q-002 to Q-007**: legal questions; consultation dates under Q-007.
- **Group 4** (AI provider, model, orchestration, evaluation tooling) — needed before
  milestone A3. **Group 5** (hosting — Google Cloud is the owner's preferred candidate; sign-in; containers for deployment; telemetry) —
  before any external deployment; not part of Stage A.

## Remaining design work (Claude)

1. The foundations slice — plan approved 2026-12-14 (`tasks/PLAN-A0-foundations.md`); task files `tasks/TASK-001` to `TASK-004`.
2. `docs/ai-design.md` and the Group 4 records — before milestone A3.
3. Task plans, each approved by the owner before any task is `Ready`.
4. **Before an external pilot — cloud work, none of it authorised yet** (ADR-0014:
   Terraform is the infrastructure-as-code tool). In order: the hosting decision record
   and the smallest deployment that supports the approved pilot, with recurring costs
   estimated before provisioning; environment state, access, recovery and short-lived
   GitHub Actions credentials; configurations under `infra/terraform/` with their checks
   in GitHub Actions; then plan, review, the owner's approval, apply, verify. Local
   PostgreSQL stays on Docker Compose and schema migrations stay with dbmate.

## Next implementation milestones (Codex — none started)

Milestones A0 to A5 are defined in `docs/requirements.md` and mapped in
`docs/architecture.md` section 6. In order:

1. **Foundations slice (A0):** TASK-001 skeleton, quality checks and the first GitHub
   Actions workflow → TASK-002 database, roles and migrations → TASK-003 server shell
   and isolation → TASK-004 phone-check mode. The commands they fix are recorded in
   `AGENTS.md`. Work is on task branches and reaches `main` only through a pull
   request, which the owner merges by hand. A task branch's pushes are authorised once
   per task and a pull request separately. **TASK-001 is `Reviewed`** and merged (pull request 2, 2026-12-14; Codex records `Done`); **TASK-002 is `Reviewed`** and merged (pull request 4, 2026-12-15; Codex records `Done`);
   **TASK-003 is `Ready`** (2026-12-18, after TASK-002 reached `Done`); TASK-004 is `Draft`, approved in structure, becoming `Ready` when
   TASK-003 is `Done`. Docker is installed on the owner's Mac. **TASK-001 is authorised for local implementation by Codex** (2026-12-14); no push, pull request or remote operation is authorised, the repository stays public (Q-032, resolved); planning commits go to GitHub on the branch `docs/a0-foundations-baseline`, never directly to `main`. The owner changes GitHub settings personally.
2. **First end-to-end slice:** menu → cart → validation → order submission → restaurant
   dashboard → staff acknowledgement (`docs/architecture.md` section 5).
3. Later slices follow the milestones; the AI conversation waits for Group 4.

Nothing here authorises implementation, a paid service, an external deployment, or
publication to a remote repository.
