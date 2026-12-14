# ADR-0002: Architecture style — a modular monolith with one ordering engine and interface adapters

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-014, REQ-024, REQ-025, REQ-026, REQ-046, REQ-053, REQ-054, REQ-085, BR-055, NFR-006, NFR-012, NFR-032, NFR-033; brief G-2, G-10 |
| **Review group** | 1 — the shape of the system |

## Context — the decision and the problem it solves

**Decision needed:** how the product's code is divided, and how many separately running programs there are.

Stage A puts three interfaces on the same order: the cart view, the assistant's chat, and the staff dashboard. The approved requirements make four demands that a code structure can either protect or endanger:

- Identical validated carts give identical orders whatever the interface — a rule, 100% (REQ-054, G-2).
- "The assistant proposes; the ordering rules decide" (BR-055). Nothing said in a conversation changes a price or a total (REQ-046).
- Every order is exactly what the diner confirmed, at the menu's price, created once, and only on confirmation (REQ-024, REQ-025, REQ-026 — the brief's I-1 to I-4). One failure is a defect, not a rate.
- Ordering by cart keeps working when the assistant fails (REQ-053), and the assistant must run against a simulated AI provider (REQ-085).

Around these: one person builds and runs it, on their own equipment (NFR-033); the load is five diners at once and thirty orders an hour (NFR-006); SMS, WhatsApp and voice must stay possible with nothing built for them (NFR-032); and the workflow's default is one deployable application and one primary database.

The owner asked for "a modular monolith with a shared deterministic ordering engine and channel-specific adapters" to be evaluated as a candidate. Two terms: the owner's *channel* is the requirements' *interface* (a way of ordering); an *adapter* is the piece of code that connects one interface to the engine.

## Options considered

### Option A — Modular monolith: one application, one ordering engine, thin adapters (recommended)

One program and one database. Inside the program the code is divided into *modules* — folders with a declared public surface:

- **The ordering engine** — menu, availability, option validation, prices, tax and totals, the cart, opening hours and pickup eligibility, the review a diner confirms, order creation, status changes, the clock, the integrity records, and the storing of every record the product keeps (rule 2 below).
- **Adapters** — one per interface: the diner's web pages, the conversation (which also holds the connection to the AI provider, real or simulated), the staff dashboard, and the founder's command-line tools.

Three rules make it *modular* and not merely "one program":

1. Adapters call the engine. The engine never calls an adapter, and imports nothing from the web framework or the AI provider.
2. The engine is the only code that reads or writes the database, so no adapter can read or write ordering data except by an engine command. Records that are not ordering data — a conversation's messages, its handovers and outcome, its AI usage and cost — are composed by the conversation adapter and stored through engine commands; the engine keeps them as given.
3. Both are enforced mechanically: an import-boundary rule in the lint check, and the integrity tests run against the engine and again through each adapter.

No "channel framework" is built — no plugin system, no generic channel interface. The engine's list of commands is the only abstraction; an adapter is ordinary code that calls it.

- **For:** one place computes every price and creates every order, so REQ-054 is true by construction and not by keeping two code paths in step. Order creation is one database transaction in one process, the easiest setting in which to guarantee exactly-once. The AI provider sits behind one narrow seam, which REQ-053 and REQ-085 need in any case. Most acceptance criteria become tests of the engine that need no browser and no AI.
- **Against:** the boundary costs a little thought up front (what is an engine command?), one more lint rule, and occasional friction when the quickest fix would be to reach across it. A boundary drawn in the wrong place is awkward to move later.

### Option B — One application with no declared engine boundary (the simpler alternative)

The same single program and database, written the way a small web application usually is: each page's handler does what it needs — reads tables, applies a rule, writes a row.

- **For:** nothing to design, no boundary rule; ESTIMATE: 2–4 founder hours less at the start (see Estimated costs). Operationally identical to A.
- **Against:** nothing stops the chat handler or the dashboard handler from computing a price or writing an order row itself. That is precisely the defect G-2 and I-2 forbid, and an AI implementer takes the shortest path unless a rule prevents it. The same rule would live in several handlers and drift.
- **Cost to migrate later:** extracting an engine from tangled handlers after the assistant exists touches every handler and most tests. ESTIMATE: 2–4 tasks, about 10–30 founder hours, plus re-running every integrity test and reassessing the milestones already accepted (EVAL-030).

### Option C — Separate services (ordering, conversation, dashboard) talking over the network

- **For:** each part can be deployed and scaled alone; a natural fit for several teams.
- **Against:** nothing in Stage A needs it (NFR-006). Creating an order would cross a network call, which is where duplicates and half-finished work come from (REQ-025, NFR-012). Three programs to start, log and debug on one laptop. It departs from the workflow's default with no requirement forcing it.

### Option D — A hosted backend service (database, sign-in and functions from one vendor) with much of the logic in the browser

- **For:** quick to start; live updates and sign-in come included.
- **Against:** Stage A runs only on the founder's equipment (NFR-033), so a hosted backend is the wrong shape for it; the ordering rules would be spread across vendor-specific functions and access rules, which are harder to test deterministically and to review; the heaviest lock-in of any option. Using it at all would mean an account and accepting a supplier's terms, which is the owner's to authorise. (Not investigated further in this pass.)

### Option E — The engine as a separate library in a second language (the owner's "Rust where justified")

- **Against:** no requirement asks for speed the main language cannot give (NFR-006), and a second language is a moving part. Covered in ADR-0003.

### Comparison

| | A — modular monolith | B — no boundary | C — services | D — hosted backend |
|---|---|---|---|---|
| Development complexity | Low; one boundary rule | Lowest at first, rising as rules duplicate | High: contracts, retries, versions | Low at first; vendor concepts to learn |
| Operational complexity (one person) | One program, one database | The same | Three or more programs | A vendor console, or emulators locally |
| Order integrity (I-1…I-4) | One transaction, one code path | One transaction, several code paths | Spans the network | Depends on the vendor's transaction model |
| Cost to move away later | To C: extract along the existing boundary | To A: 10–30 founder hours (ESTIMATE) | To A: merge services | Rewrite |

## Decision — recommendation and justification

We propose **Option A**: one application and one database, with the ordering rules in a single engine module that every interface reaches through adapters, under the three rules above.

It is recommended over the simpler Option B for one reason: Stage A's central promises (G-2, G-10) are statements that *there is only one place where an order's contents and price are decided*. A states that in the code's structure and has a machine check it; B leaves it to vigilance, and the reviewers of this project are told to treat a second code path as a defect anyway. The extra cost is small because A adds no running part — only a rule. C and D add parts that no approved requirement forces.

The engine's commands, the adapters' duties and what the assistant may and may not ask for are set out in [architecture.md](../architecture.md), sections 2 and 3.

## Estimated costs

- **Stage A:** no service, licence or hosting is involved in this choice: $0. Founder time, ESTIMATE: 2–4 hours more than Option B in A0 (reading the boundary, reviewing one lint rule in the foundations task) — basis: the 4–8 founder hours per task of requirements §10.4.
- **Indicative, later:** no difference from B. Against C, at least one fewer hosted program to pay for and monitor; the amount belongs to the hosting decision (Group 5).

## Learning value

Software architecture in its most reusable form: modularity, dependency direction, and "ports and adapters" (a core that can be driven equally by a web page, a conversation or a test). Also automated testing of a domain core. Learning did **not** influence this recommendation: A wins on the integrity requirements alone.

## Vendor lock-in and reversibility

No vendor is involved. The cheap direction of change is the usual one: a module with a clean boundary can later be lifted out into its own service (A to C), which is why "monolith first" is standard advice. Going from A to B needs nothing — one stops enforcing the rule.

## Consequences

- **Gains:** REQ-054 holds by construction; the simulated AI provider (REQ-085) and the assistant-unavailable behaviour (REQ-053) fall out of the adapter seam; most acceptance criteria are testable without a browser or a paid service.
- **Costs:** discipline at the boundary; a short "what the engine offers" list to keep current in the architecture document; the risk of a misplaced boundary, limited by building one thin slice first.
- **Future voice and messaging channels:** each would be one more adapter calling the same engine commands, so the menu, rules, orders and dashboard would not be redone. The engine identifies a cart by its own identifier, never by a browser cookie, and records the interface as a value on the order (BR-033). Nothing is built for these channels now (NFR-032).
- **Follow-up:** the foundations task includes the import-boundary check; `docs/api.md` and `docs/ai-design.md` are written against the engine's command list.

## Revisit when

- A second running program is forced by a requirement — for example a voice media connection that must live outside the web process (Stage B or C), or timed work that must happen with no browser open (SMS escalation, M-6).
- More than one copy of the application must run at once, for availability or load. ESTIMATE of where to start measuring, not a measured limit: about ten times NFR-006 — fifty diners at once or three hundred orders an hour.
- The product serves many restaurants and one restaurant's load must be isolated from another's.

## Background for the owner

**What problem it solves.** The risk that the same business rule is written twice and the two copies disagree. Take the Garlic Naan at $3.95. In the cart view a diner taps "+" twice; in the chat a diner types "two garlic naan". If each interface worked out the price itself, a price change to $4.25 would have to be made in both, and one day would be made in only one. With an engine, both end in the same command — *add a line: Garlic Naan, quantity 2* — and one piece of code answers "$7.90".

**How it works.** A *monolith* is one program that is built, started and stopped as a unit. A *module* is a part of it with a stated public surface, which the rest of the code must use. An *adapter* translates between the outside world and that surface: the web adapter turns a button press into a command; the conversation adapter turns the AI's interpretation of a sentence into the same command. A *deployable* is anything that has to be installed and kept running separately.

```mermaid
flowchart LR
    cart[Cart view] --> web[Diner web adapter]
    chat[Chat] --> conv[Conversation adapter]
    dash[Dashboard] --> staff[Staff adapter]
    web --> eng
    conv --> eng
    staff --> eng
    conv -. "what did the diner mean?" .-> ai[("AI provider:<br/>real or simulated")]
    eng["Ordering engine<br/>prices · validation · orders · statuses"] --> db[(Database)]
    later["Later: SMS, WhatsApp<br/>or voice adapter"] -.-> eng
```

**Why it is appropriate here.** One person can start it with one command and read one log. The rule the owner set — AI interprets, deterministic logic decides — becomes a line in the diagram: the conversation adapter has an arrow to the engine and none to the database.

**What would happen without it.** With no boundary (Option B), the assistant's code would sooner or later write to an order or quote a price it computed itself, and only a test would notice. With services (Option C), a diner's "confirm" would travel over the network between programs; if the reply were lost, the diner's retry could create a second order unless extra machinery prevented it.

**When we would outgrow the simpler solution.** Option B stops being adequate at the second interface — which Stage A reaches at A3 — so it is outgrown inside Stage A itself. Option A is outgrown only when one program is no longer enough: see "Revisit when".

**Sources.** Workflow, "Principles" (`docs/workflow.md`). Martin Fowler, "Monolith First", 3 June 2015 — <https://martinfowler.com/bliki/MonolithFirst.html> (checked 2026-12-13). Alistair Cockburn, "The Hexagonal (Ports & Adapters) Architecture", 2005 — <https://alistair.cockburn.us/hexagonal-architecture/> (checked 2026-12-13).

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" in the Decision section reads as "We will". The owner's words for this record, as recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0002 to ADR-0006, and directions for the next pass (2026-12-13)":

> ADR-0002 — ACCEPTED
>
> Approve the modular monolith with a shared deterministic ordering engine and thin channel adapters.
>
> Maintain enforceable architectural boundaries.
>
> Ensure the subsequent design addresses:
>
> - Idempotent order submission.
> - Database-enforced uniqueness.
> - Transaction boundaries.
> - Concurrent order modifications.
> - Duplicate requests and retries.
> - Confirmation tied to the exact cart version.
> - Separation of AI interpretation from business decisions.
>
> All ordering channels must use the same authoritative business rules.

| Owner's direction | Where it will be met |
|---|---|
| Idempotent order submission | ADR-0008 (order submission integrity); `docs/api.md`, the confirm operation; architecture.md section 8.1 |
| Database-enforced uniqueness | ADR-0008; `docs/data-model.md`, constraints |
| Transaction boundaries | ADR-0005, rule 3 (one engine command is one transaction); ADR-0008; architecture.md section 8.1 |
| Concurrent order modifications | ADR-0008; `docs/data-model.md`. Read within the approved requirements as set out in architecture.md section 12 |
| Duplicate requests and retries | ADR-0008; `docs/api.md` |
| Confirmation tied to the exact cart version | ADR-0008; architecture.md section 8.1 (REQ-024) |
| Separation of AI interpretation from business decisions | Rules 1 and 2 above; architecture.md section 3; `docs/ai-design.md` (Group 4) |
| "Maintain enforceable architectural boundaries" | Rule 3 above: the import-boundary check, chosen in architecture.md section 8.5 and set up in the foundations task, where it is part of the lint quality check; code review |
| "All ordering channels must use the same authoritative business rules" | The single engine (rule 1; architecture.md section 2); REQ-054 and EVAL-040, with the integrity tests run through every adapter |
