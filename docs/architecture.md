# Architecture — Stage A

| | |
|---|---|
| **Status** | Approved |
| **Owner** | software-architect |
| **Approved by / on** | Product owner, 2026-12-14 |
| **Last changed** | 2026-12-14 |

How Stage A of the approved [requirements](requirements.md) is to be built: the parts of the system, what each owns, how an order travels through them, and which decisions are still to be taken. It covers the whole of Stage A at a high level and the first end-to-end slice in more detail, as the owner directed on 2026-12-13 (discovery-notes §2).

**How to read it.**

- **What is decided and what is not.** The owner accepted ADR-0002, ADR-0003, ADR-0005 and ADR-0006 on 2026-12-13; those now decide. The revised ADR-0004 and the Group 3 records (ADR-0007 to ADR-0011) were accepted the same day, each with directions recorded in its Acceptance section, as were ADR-0012 (refinements to ADR-0005 and ADR-0008 from the data model) and ADR-0013 (three database roles). Groups 4 and 5 are not yet proposed. Only an `Accepted` ADR decides. This document itself is still `Draft`.
- **Where it stands.** Review groups 1 to 3 are decided (section 12). `docs/data-model.md`, `docs/security.md`, `docs/api.md` (first slice) and `docs/ui-design.md` (first slice) were approved on 2026-12-13. Each fact lives in one of them: where one of them carries a rule, this document states that the rule exists, which component owns it, and where it is written — and the approved document governs if the two differ. The AI design is written with Group 4 (section 11).
- **`ASSUMPTION`** marks something assumed in order to proceed; all are collected in section 13 for the owner.
- **Words.** As in the requirements: *diner*, *assistant*, *ordering rules*, *interface* (the brief's and the owner's "channel"). The **ordering engine** is the code that implements the ordering rules. An **adapter** connects one interface to the engine.

## 1. System context

```mermaid
flowchart TB
    diner["Diner — browser<br/>cart view and chat"]
    staff["Staff — browser<br/>dashboard"]
    founder["Founder — terminal<br/>menu, settings, test conditions, evaluation"]
    subgraph own["The founder's own equipment (NFR-033)"]
        app["The application — one codebase:<br/>one server process, and founder commands run from the terminal<br/>includes the simulated AI provider (REQ-085)"]
        db[("PostgreSQL<br/>one database")]
    end
    ai["Real AI service — external, paid<br/>only after the owner's separate authorisation"]
    diner --> app
    staff --> app
    founder --> app
    app --> db
    app -. "outbound only" .-> ai
```

Stage A is one application and one database on the founder's machine, as decided in ADR-0002 and ADR-0006; the database is PostgreSQL 18, run in a container on that machine as decided in ADR-0004. The only thing outside is the AI service, and until the owner authorises a paid service even that is replaced by the simulated provider (REQ-085). Deliberately absent, because no Stage A requirement admits them: a payment provider (REQ-030), any message, email or telephone channel (NFR-021), a point-of-sale system, sign-in of any kind (NFR-033), and hosting.

## 2. Components and their boundaries

```mermaid
flowchart TB
    subgraph browser["Browser"]
        ui_d["Diner site and chat panel"]
        ui_s["Staff dashboard"]
    end
    subgraph app["The server — one process, connects as app_runtime"]
        web["Diner web adapter"]
        conv["Conversation adapter"]
        port{{"AI provider port"}}
        real["Real provider"]
        simp["Simulated provider"]
        sa["Staff adapter"]
        live["Live updates"]
        eng["ORDERING ENGINE<br/>menu · validation · prices and tax · cart · hours and pickup<br/>review snapshot · order creation · statuses · clock · integrity records"]
    end
    cmd["Founder commands<br/>a terminal process per command, same codebase<br/>the same engine code, on that process's own connection"]
    db[("PostgreSQL")]
    ui_d --> web
    ui_d --> conv
    ui_s --> sa
    conv --> port
    port --> real
    port --> simp
    web --> eng
    conv --> eng
    sa --> eng
    cmd --> eng
    eng --> db
    live -->|"once a second: the clock and the change stamp"| eng
    live -.-> ui_d
    live -.-> ui_s
```

Every arrow into the engine is a call *to* it. The engine announces nothing: live updates asks it once a second (ADR-0010 rule 5, "Nothing is announced from inside a transaction").

**The one dependency rule** (ADR-0002, accepted): adapters call the engine; the engine calls no adapter; and the engine is the only code that reads or writes the database, so no adapter can read or write ordering data except by an engine command. Records that are not ordering data — a conversation's messages, its handovers and outcome, its AI usage and cost — are composed by the conversation adapter and stored through engine commands; the engine keeps them as given. (The same statement is rule 2 of ADR-0002 and rule 1 of ADR-0005.) It is checked by an import rule in the lint check, not left to habit.

**The engine is a library, run by two kinds of process.** The server process loads it once; each founder command is a separate terminal process that loads the same engine code. Founder commands are not part of the server process, and "through the engine" means the engine's code on that process's own connection. The engine never chooses a database role or reads a credential: the process that starts it hands it one connection setting, and the engine can be started against any connection setting without the web application (which is also what lets tests address it directly — section 8.4). Which process connects as which role is the table in section 8.3 (ADR-0013).

**The engine knows nothing of HTTP, cookies or browsers** (`docs/api.md` section 10, the approved statement of this boundary). Every engine command takes and returns plain values; none takes a cookie, a status code or a request. The web adapters own addresses, methods, headers, JSON field names, the cookie and the derivation of the holder key from it, the table that turns an outcome into an HTTP status, problems, request identifiers, the size limit and the `Host` check. The engine owns the commands, the outcome object (the same for every adapter — BR-055), the holder key as given, the question "is this cart held by this key", the change stamp and the clock.

**One request pipeline in front of every adapter.** The `Host` check, the phone-link rule (section 8.3), the request identifier, the size limit and the cookie-to-holder-key derivation are one piece of web-adapter code applied before routing to everything the server process serves: pages, static files, both API groups, both streams, the documentation page and unknown addresses (`docs/security.md` section 8). No adapter and no route repeats or skips them; live updates derives nothing itself.

| Component | Owns | Must never | Driven by |
|---|---|---|---|
| **Browser screens** | Presentation and accessibility; on the dashboard, sound, the connection indicator (from A4 — the first slice has none: `docs/ui-design.md` UX-2), and acting at the moments BR-045 sets — alert, reminders, overdue mark — counted from the submission time and the clock the engine supplies; on tracking, showing BR-049's five-minute notice when it falls due (how each stays on time: as decided in ADR-0010 — AS-7) | Calculate a price, tax or total; decide whether something is valid, eligible or in which status; hold the only copy of a cart | REQ-002, REQ-013, REQ-034, REQ-062…REQ-066, REQ-072; BR-045 and BR-049, as to acting at the moment; NFR-010, NFR-015 |
| **Diner web adapter** | Turning browser requests into engine commands and engine outcomes into HTTP replies (`docs/api.md`); deriving the holder key from the cookie and passing it with every call (ADR-0009) | Contain a business rule; reach the database; decide by itself whether a cart, review or order belongs to this browser — the engine decides that; begin, commit or hold a transaction | REQ-002…REQ-036, NFR-011 |
| **Conversation adapter** | The conversation itself: fixed texts, message limits, the exchange with the AI provider, carrying out what it proposes *through the engine*, handover, the unavailable behaviour, the spending ceiling, and deciding what is recorded about a conversation and its cost — records it composes and hands to the engine to store | Reach the database; change a cart or create an order except by an engine command; write or reword allergy text; state an amount it worked out itself | REQ-040…REQ-056, REQ-082, REQ-083, NFR-023, NFR-030.2 |
| **AI provider port** — real, simulated | Turning a conversation into words to say and commands proposed; reporting usage | Reach the engine or the database at all | REQ-053, REQ-085 |
| **Staff adapter** | The queue and order views; passing staff actions to the engine | Change an order's contents; decide whether a status change is allowed | REQ-060…REQ-074 |
| **Ordering engine** | Everything the brief lists as authoritative: menu, availability, option validation, line prices, tax, totals, the cart and its allergy statements, hours and pickup eligibility, the review a diner confirms, order creation, status changes and their history, the clock, the integrity records and check. Also the storing of every record the product keeps: it is the only code that reads or writes the database, and it keeps as given the conversation, handover, outcome and AI-usage records the conversation adapter hands it. **Ownership:** every command and read reachable from a diner interface takes the holder key as a required argument and decides, inside its own transaction, that the named cart, line, review or order is held by that key; if not, it answers the one "not found" and changes nothing. Staff and founder commands are separate engine commands that take no key; no diner route calls them. **Transactions:** the engine alone opens, commits and rolls back (section 8.1) | Call the AI provider; import the web framework; take a cookie, a status code or a request; treat one interface differently from another beyond recording it (BR-033); let any change skip validation; hand a connection or an open transaction to its caller; choose a database role | BR-001…BR-044, BR-046…BR-048, BR-055; of BR-045 and BR-049, only the facts their timings are counted from — the timing values, each order's submission time and the clock; REQ-013, REQ-024…REQ-026, REQ-054, REQ-081; NFR-012, NFR-030, NFR-031.2 |
| **Live updates** | Telling open browsers that a cart, an order or the queue has changed: two held-open streams (`docs/api.md` section 7), each tick one short engine read of the clock and the change stamp. It is part of the web adapters, behind the same request pipeline; the diner stream passes the holder key the pipeline derived | Be the record of anything: a browser that missed a message asks the engine again and gets the truth (REQ-066); hold a database connection between ticks; be called by the engine | NFR-001, NFR-003, REQ-016.1 — mechanism as decided in ADR-0010 |
| **Founder commands** | Loading and changing the menu and settings, producing test conditions, reset, the evaluation run, the integrity check and reports — from a terminal, with no screen (A-44); each run is its own process, connecting as the role section 8.3 names | Offer any entry point from a browser (`docs/security.md` section 15: no screen offers the reset, a deletion or a menu command); run inside the server process | REQ-005, REQ-080, REQ-081, NFR-022, NFR-031 |

No general "channel framework" is built. The engine's list of commands is the only abstraction; each adapter is ordinary code that uses it.

## 3. The AI boundary

The owner's rule: "AI must interpret customer intent, while deterministic application logic controls prices, availability, validation, order creation and state transitions." It is enforced by what the assistant is *able to ask for*, not by asking it to behave.

The conversation adapter is the only code that talks to the AI provider, and it offers the provider a fixed list of requests. Each is an engine command that the cart view also uses, so the assistant "can change the cart only in ways the cart view could" (requirements §3).

| The assistant can ask the engine to… | No request exists by which the assistant could… |
|---|---|
| look up the menu: items, options, prices, labels, availability, hours and pickup rules (REQ-045, REQ-047) | set or override a price, a tax, a total or a discount (REQ-046; I-2) |
| read the cart as it is now (REQ-014) | make an item available, or add one that is not on the menu (REQ-004, REQ-046.1) |
| add, change or remove a line, with its note (REQ-041, REQ-044) | write, change, shorten or remove an allergy declaration (REQ-056.3, REQ-056.4) |
| set the pickup choice, name and phone number (REQ-049) | change or cancel an order, or move any order's status (REQ-029.2, BR-042; requirements §2.2, where every change of status after creation is caused by staff) |
| attach the diner's own message, by reference, as an allergy statement (REQ-055) | create an order whose contents it supplies (REQ-026.2; I-4) |
| produce a read-back, and propose confirmation of the latest one (REQ-050, REQ-051) | reach the database, the dashboard, or another browser's cart or conversation (A-20, NFR-022.2) |
| record a handover with its reason (REQ-052) | |

Every request comes back "applied" or "refused, because…". The engine's refusal is final, and its reason is what the assistant relays (REQ-041.3, REQ-046). The exact list, its wording and the prompts belong to `docs/ai-design.md` (Group 4); this table fixes only what kind of thing may be on it.

**Taken out of the model's hands altogether** — done by ordinary code, so identical every time and working on the simulated provider:

1. The greeting is a fixed text the adapter sends (REQ-040, BR-050).
2. Message length and the forty-message limit are checked before the provider is called (BR-053, REQ-041.4, REQ-052.5).
3. Recognition of the listed allergy terms runs in the engine on every diner message, whether or not the model notices; what is stored is the diner's message, never text the model wrote (REQ-055.4, BR-047).
4. The explicit allergy declaration in the chat is a control that calls the engine directly, so it works when the AI service is down (REQ-056.2).
5. The contents of a read-back — lines, amounts, times, allergy statements — are produced by the engine from the cart and stored as the thing confirmed; the model does not retype the figures (REQ-050.2, REQ-081.1). `ASSUMPTION` AS-5, for `ai-architect` to confirm.

**Confirmation in the chat needs two keys.** The model proposes that the diner's reply is an explicit confirmation; the engine then requires that the read-back is the latest, that the cart is unchanged since it, not blocked and still eligible — and applies a fixed, non-AI test of the reply's wording, to be defined in `docs/ai-design.md` (BR-051). That test should reject what BR-051 rules out — a hedge, a question, a change — and should not be a short list of permitted replies, because refusing a natural "yep, go ahead" would lower the completion rate (E-2). A model that mistakes "I think so" for yes therefore cannot create an order by itself (REQ-051.2; I-4). `ASSUMPTION` AS-6: without such a test, I-4 in conversation would rest on the model's judgement alone, which a rule that must hold every time cannot.

**What stays with the AI**, and is measured as a rate or judged in evaluation: which item was meant, whether to ask (I-5), following a correction, recognising allergy wording that uses no listed term, and every sentence it writes. That includes I-7, "no allergen assurance": no engine rule can enforce it, because it is about wording. It is bounded by what the model is given — approved labels only — and tested by EVAL-033.

Exchanging the real provider for the simulated one changes only the box behind the port, and nothing in the engine or in what either interface permits (REQ-085.5).

## 4. How a request flows

Every request, from any interface, takes the same path: **browser → the request pipeline (section 2) → adapter → one engine command → one database transaction → reply**; and, once the change is saved, **every open view concerned learns of it at its next tick from live updates** and reads again. The adapter translates and never decides; the transaction belongs to the engine and is finished before the command returns (section 8.1), so the reply is written with no transaction open. If the engine refuses, nothing is saved and the reason travels back.

A chat turn adds a loop around the same path: the adapter checks the message's length and count; the engine stores the message and looks for listed allergy terms; the adapter sends the conversation and the current cart to the AI provider port; the provider answers with words, or with requests from the list in section 3; the adapter carries out each request through the engine and returns the result to the provider; when the provider has a final reply it is shown, and the cart view is told of any change. If the provider fails or exceeds its time limit, the diner is told the assistant is unavailable and the cart is exactly as it was (REQ-053).

## 5. The first end-to-end slice

The owner's first slice: **Menu → Cart → Validation → Order submission → Restaurant dashboard → Staff acknowledgement.** It follows requirements §10.7, opportunity 1 — one thin path first, then widened — and that opportunity's condition: no free-text field reaches an order until the allergy declaration, the staff flag and the staff review all exist.

It is preceded by a foundations slice (milestone A0): the project skeleton and the automated quality checks running against an empty product, as the workflow requires.

| | Requirements |
|---|---|
| **Menu** | REQ-001 in part — about ten dishes covering every modifier pattern of REQ-001.2 (§10.7, opportunity 4); REQ-002.1–.2; REQ-003; REQ-004.1; REQ-005 (a price and an availability change, by founder command) |
| **Cart** | REQ-010.1–.3; REQ-011; REQ-012; REQ-013.1–.5; NFR-011 |
| **Validation and review** | REQ-021.1 ("as soon as possible" only) and REQ-021.5 (every time shown in the restaurant's local time); REQ-023, without the fields left out below; REQ-030; REQ-031.1–.3 |
| **Order submission** | REQ-024.1, .2, .4, .5; REQ-025.1, .2, .5; REQ-026; REQ-027; REQ-028 in its minimal form (the status shown and kept up to date) |
| **Dashboard** | REQ-060.1–.3 and .5, without the diner's name and phone number (AS-1); REQ-062; REQ-064; NFR-001 |
| **Acknowledgement and statuses** | REQ-067.1, .2, .4, .5; REQ-069; NFR-003 |
| **Integrity and records** | REQ-081; NFR-012; NFR-030.1; EVAL-030's cart-view tests for I-1 to I-4, written with the slice |
| **Conditions on all of it** | NFR-005, NFR-010, NFR-015 (on the pages that exist), NFR-020.1, NFR-021, NFR-031 (price, availability, restart), NFR-033 |
| **Business rules** | BR-001…BR-006, BR-008…BR-011, BR-020 in part (every time kept and shown in the restaurant's local time zone), BR-022, BR-024 ("as soon as possible"), BR-025…BR-027, BR-031…BR-033, BR-040, BR-043, BR-044 |

| Deliberately left out of the first slice | Arrives |
|---|---|
| Every free-text field: the note on a line (REQ-010.4, BR-007); the allergy declaration and statements with the staff flag and review (REQ-033, REQ-035, REQ-036, REQ-073, REQ-074); and the diner's name (REQ-020, BR-030). The phone number is not free text — BR-030 makes it ten digits — but is left out with the name so that REQ-020 arrives whole: `ASSUMPTION` AS-1, with the other options, in section 13 | The next slice, all together |
| Opening hours, the ordering window and the founder's settable clock (REQ-022, REQ-002.3, REQ-024.3; the rest of BR-020 — its rules for opening, closing and the cutoff; BR-021, BR-023, BR-028). Until the settable clock exists the engine's clock is the database server's time (`docs/data-model.md` section 1.1, row 26), so no first-slice test can fix a literal time of day — open point AS-11 | Widening, within A2 |
| Rejection with reasons (REQ-068), the finished-orders view (REQ-070), the tax-rate change (REQ-013.6–.7, REQ-024.6, BR-012), the full menu (REQ-001.1), tracking detail (REQ-029, REQ-031.6–.7) | Widening, within A1–A2 |
| The assistant (A3); reminders, overdue, connection state, reconnection, simultaneous cart changes, cancellation, the five-minute notice and scheduled pickup (A4) | Their milestones |

Under AS-1 as recommended, three criteria are met only in part in the first slice and completed in the next: confirmation is offered without contact details (REQ-023.2), and the queue and the opened order show no name and no phone number (REQ-060.1, REQ-060.2).

The order's full lifecycle — all six statuses and the permitted changes of requirements §2.2 — is in the design from this slice even though only accept, ready and collected are offered, so that later slices add actions and do not reshape the lifecycle (requirements §10.3, row 8).

**RO-1 through the slice** (6:00 pm; one Butter Chicken, Medium, Regular; two Garlic Naan; one Mango Lassi):

```mermaid
sequenceDiagram
    autonumber
    actor D as Diner
    participant W as Diner web adapter
    participant E as Ordering engine
    participant DB as PostgreSQL
    participant L as Live updates
    participant S as Staff adapter
    actor T as Staff
    D->>W: open the site
    W->>E: show the menu
    E-->>W: menu — Butter Chicken $15.95, Medu Vada unavailable
    W-->>D: the menu
    D->>W: add Butter Chicken, Medium, Regular
    W->>E: add line
    E->>E: check every modifier group and price the line
    E->>DB: save the line
    E-->>W: cart — 1 line, $15.95
    W-->>D: the cart
    Note over D,E: then 2 Garlic Naan ($7.90) and 1 Mango Lassi ($4.95)
    D->>W: review my order
    W->>E: build the review
    E->>DB: store the review, priced by the engine now, exactly as presented
    E-->>W: review — $28.80 + $2.38 tax = $31.18, estimated pickup about 6:20 pm, pay at pickup
    W-->>D: the review
    D->>W: confirm this review
    W->>E: confirm
    Note over E,DB: one transaction
    E->>DB: lock the cart — if it already became an order, return that order
    E->>DB: read the menu and settings as they are now
    E->>E: rebuild the review and compare it with the stored one — any difference, create nothing
    E->>DB: create the order as a fixed copy, record Submitted, mark the cart submitted
    E-->>W: the order
    W-->>D: order number, "Order sent — waiting for the restaurant to accept"
    L->>E: once a second — has anything changed? (reads committed data)
    E-->>L: the change stamp differs
    L--)T: the dashboard shows the order in the queue and sounds the alert, within 5 seconds
    Note over L,T: one held-open connection per tab carries the tick; the dashboard then re-reads the queue from the engine (ADR-0010). The 5 seconds is to be validated in a hidden tab, not assumed
    T->>S: accept, 20 minutes (at 6:05 pm)
    S->>E: accept
    E->>DB: Submitted to Accepted only if still Submitted, confirmed pickup 6:25 pm, record it
    E-->>S: accepted
    S-->>T: the order shows as accepted
    L->>E: once a second — has anything changed? (reads committed data)
    E-->>L: the change stamp differs
    L--)D: tracking shows accepted, "pickup confirmed for 6:25 pm", within 5 seconds
    T->>S: mark ready, then collected
    S->>E: each change, one step at a time
```

Replies travel back through the adapter that made the request; the engine calls no adapter; open screens learn of a saved change from committed data, as decided in ADR-0010, which live updates carries to the open screens (section 2). Had the Garlic Naan changed to $4.25 between steps 15 and 16 — after the review was shown, before the diner confirmed — step 20 would find the difference, step 21 would not happen, and the diner would be shown the change and a total of $31.83 to confirm again (REQ-024.1). The diagram is simplified: the pickup choice (`docs/api.md` AP-1), the menu lock and the order counter are not drawn — the calls are `docs/api.md` section 8 and the statements `docs/data-model.md` sections 6.2 to 6.4. Its clock times (6:00 pm, 6:05 pm) are RO-1's; whether a first-slice test can show them literally is AS-11.

**The screens of the slice** are `docs/ui-design.md`'s: the menu at `/`, the cart and pickup at `/cart`, the review at `/review`, the order at `/orders/{number}`, and the dashboard at `/staff`. They are built files served by the server process (ADR-0006) through the same request pipeline as the API, so `/staff` is refused on the phone link as a page and not only as data (section 8.3). The first slice has no connection indicator — it arrives with A4 (REQ-065) — so a dashboard that has lost its connection looks like a quiet one; the first slice is for isolated development, demonstration and verification only, and connection visibility is a condition of any pilot (`docs/ui-design.md` UX-2; `docs/security.md` section 15).

**Integrity that must be in the slice from the first order** — none of it is added afterwards:

| Rule | What the slice does | Delivered with it |
|---|---|---|
| Confirm what was shown (REQ-024; I-1, I-2) | The confirmation names the review that was presented; inside the transaction the engine rebuilds it from the current menu and compares | Tests that change a price, availability and the cart between review and confirm |
| One confirmation, one order (REQ-025; I-3) | At most one order per cart, enforced by the database; a repeat finds the existing order | Tests with repeated, simultaneous and interrupted confirmations |
| No order without confirmation (REQ-026; I-4) | Only the confirm command creates an order, and only for a stored review | Tests that never confirm; a check that nothing else can create one |
| No loss or duplication on interruption (NFR-012) | Creating the order and closing the cart are one transaction | A test that stops the product between confirmation and reply |
| Verifiable afterwards (REQ-081, NFR-030.1) | The presented review, the confirmation and every status change are stored | The integrity check as a founder command, expected count zero |

The detailed API contracts and table designs for this slice are **not** in this document. They are in `docs/api.md` and `docs/data-model.md`, both approved on 2026-12-13, on the decisions of ADR-0007 to ADR-0013. The diagram above is left as first drawn: its confirm steps are detailed in ADR-0008, how the browser is recognised in ADR-0009, and what the note on live updates leaves open in ADR-0010.

## 6. Stage A, milestone by milestone

| Milestone | What the architecture adds |
|---|---|
| A0 | The skeleton of the one application, the database, and the automated quality checks |
| A1 | The engine's menu, validation, pricing and cart; the diner web adapter and its screens; founder commands for the menu, prices, availability and tax rate |
| A2 | Review, confirmation and order creation; the staff adapter and dashboard; live updates; the integrity check; opening hours and the settable clock; allergy handling end to end |
| A3 | The conversation adapter; the AI provider port with the simulated provider first and a real one after authorisation; the evaluation run; cost records |
| A4 | In the browser: reminders, overdue, connection state, reconnection. In the engine: cancellation, scheduled pickup. Across both: simultaneous cart changes, the five-minute notice |
| A5 | No new component: the evaluation at full size and the rehearsal |

## 7. Technology stack

| Concern | Choice | Decision record | State |
|---|---|---|---|
| Shape of the system | One application, one ordering engine, adapters | ADR-0002 | Accepted 2026-12-13 |
| Backend | Python 3.14, FastAPI, Pydantic 2 | ADR-0003 | Accepted 2026-12-13 |
| Database | PostgreSQL 18 | ADR-0004 | Accepted 2026-12-13 |
| How the database runs in Stage A | In a container run by Docker Compose, the database only, published on the loopback address; the application and the front-end tooling run on the Mac | ADR-0004 | Accepted 2026-12-13 |
| Data access and migrations | Native SQL through asyncpg; plain-SQL migrations applied by dbmate | ADR-0005 | Accepted 2026-12-13 |
| Screens | React and TypeScript, built with Vite, served by the backend | ADR-0006 | Accepted 2026-12-13 (its Option A) |
| Database roles | Three: `postgres` for set-up, `app_migrator` for the schema and the founder's deletions, `app_runtime` for the server | ADR-0013 | Accepted 2026-12-13 |
| Tenancy, order integrity, browser identity, live updates, API style | One restaurant with restaurant-aware data; a stored review confirmed under a cart lock; a cookie and a holder key; a once-a-second tick over a held-open connection; commands under `/api` with outcomes and problems | ADR-0007 to ADR-0011; ADR-0012 refines ADR-0005 and ADR-0008 | Accepted 2026-12-13 |
| Development tools | Proposed in section 8.5; fixed in the foundations task | No ADR needed (workflow) | Proposed |
| Everything else | — | Section 12 | Groups 4 and 5 not yet proposed |

## 8. Cross-cutting design — outlines

Each of these is one of the owner's ten design topics that belongs to this document. Where an approved document now carries the detail — `docs/data-model.md`, `docs/security.md`, `docs/api.md`, `docs/ui-design.md` — a subsection states that the rule exists, which component owns it and where it is written, and does not restate it.

### 8.1 Order integrity and concurrency

- One engine command is one database transaction: all of it is saved or none of it (NFR-012).
- **Who owns the transaction** (ADR-0005 rule 3, "opened in one place"; the owner's direction "Transaction boundaries"):
  1. An engine command is one call that takes and returns plain values. It takes one connection from the engine's pool, opens the transaction through the engine's one helper, issues its statements in the order of `docs/data-model.md` section 6.10, commits or rolls back, and releases the connection — all before it returns.
  2. No connection, transaction, cursor or lazy result crosses the engine's boundary, and the engine exports no way to open one, so an adapter cannot join two commands into one transaction. A chat turn is several commands, each its own transaction.
  3. Between begin and commit the engine awaits nothing but the database — no person, no AI call, no other network call (data model L-6).
  4. Handlers, dependencies, middleware and start-up code never begin, commit or hold a transaction. A live-update stream holds no connection between ticks; each tick is one short engine read.
  5. Ownership is decided inside the same transaction: a diner-reachable command checks the holder key against the row it has locked or read, never in a separate earlier call (section 2; `docs/api.md` section 10).
  6. Checked by the import contract of section 8.5, by CT-26 and CT-31 (data model section 6.12) and by ST-14 (`docs/security.md` section 18).

  *Why this and not the usual pattern.* The common FastAPI arrangement is a per-request dependency that opens a transaction and hands it to the handler. It is less code, but the transaction then stays open while the reply is written — and, from A3, across an AI call — holding the cart lock and the order counter; and a second adapter could forget it. Keeping it inside the command costs a little repetition in the engine and makes the rule impossible to break from outside.
- A confirmation refers to a stored review. Inside the transaction the engine locks the cart, rebuilds the review from the menu, settings and clock as they now are, and compares. Any difference: no order, the new review, and what changed (REQ-024).
- At most one order per cart is a rule the database enforces, so a repeated, retried or simultaneous confirmation finds the order that exists (REQ-025).
- A status change states the status it expects to leave; if the order has already moved on, nothing changes (BR-040).
- Changes to one cart take turns; the last change to the same line wins, and every open view is told (REQ-016).
- How "what was shown" is identified, how a repeat is recognised, and the exact locking: as decided in ADR-0008, refined by ADR-0012. The lock order and strengths — the cart row `FOR UPDATE`; the restaurant row `FOR SHARE`, or `FOR NO KEY UPDATE` for a menu or settings command; the `order_counters` row last — and the order of every statement are `docs/data-model.md` sections 6.2 to 6.4 and 6.10. The engine's data-access modules follow them statement for statement; CT-15, CT-16, CT-31 and CT-32 check it.
- Transactions that create, change or delete an order at one restaurant take turns at the counter row, which issues order numbers and feeds the change stamp (data model section 6.7). The stamp is read from that counter, never from a count of rows. For a read: the stamp, then the data. For a change: the write, the stamp, then the data, replied only after the commit (`docs/api.md` section 1).
- One refusing database trigger, `orders_status_moves_forward`, stands behind the conditional status update, as the unique constraint stands behind the cart lock (ADR-0012). The engine's own statement still decides.
- "No deadlock" is an argument with stated assumptions and tests, not a certainty (data model sections 6.10 to 6.12). If PostgreSQL nevertheless detects one, the engine rolls back, reports a fault and does not retry (section 8.2).
- The reset and a participant's deletion (NFR-022) stand outside the ordinary lock order: each locks the `carts` and `orders` tables first, advances `order_revision`, and runs alone by construction; the reset uses `DELETE`, states the database it is about to empty with its counts, and asks for confirmation (ADR-0012; data model sections 6.8 and 9.5). They run as `app_migrator` from the terminal (section 8.3).

### 8.2 Error handling and recovery

- Database timeouts, the single exception boundary, rollback and pool recovery, and "no automatic retry": `docs/security.md` sections 10 and 17 and `docs/data-model.md` section 6.11. What this document adds is where each of those sits:
  1. **The engine translates.** The engine's database layer converts every driver error into one engine fault type carrying only a kind — *unavailable* (the database cannot be reached; a database timeout) or *defect* (a refused constraint, the status trigger refusing, a detected deadlock, anything else) — with the error code (SQLSTATE), the constraint name and the table. It never carries the driver's message, detail, hint or statement, which can repeat the refused row (rules A-2, L-2). No driver exception leaves the engine: adapters may not import the driver (section 8.5), so they could not recognise one.
  2. **One boundary, in the web adapters** (`docs/security.md` L-1). It is the outermost layer of the HTTP application, so no exception reaches the framework's or the server's default handler or logger. It writes one log line — request identifier, exception type, where it was raised, and the fields of item 1 — and answers with `docs/api.md` section 3's problem: 500 `fault` for a defect or any other unexpected error, 503 `unavailable` for the unavailable kind. The framework's own replies for an unknown address, a wrong method and an invalid body are replaced, so every error has the one shape.
  3. **Debug mode is off in every run mode** (`docs/security.md` section 8, item 5).
  4. **Paths outside a request** — the stream's tick loop, the start-up checks, a founder command — log through the same function and under the same rules.
  5. **The timeouts belong to the role, not the code.** The three limits of `docs/security.md` SD-3 are attributes of `app_runtime` and its test twin, applied by the role set-up command; the founder's menu, settings and clock commands inherit them, and `app_migrator`, dbmate, the loader, the reset and the deletion run without them (ADR-0013 rule 8). A connection attempt, and the wait for a free connection in the engine's pool — which is not a database lock and so is not bounded by `lock_timeout` — each have a limit of their own, answered as unavailable. The limits are read from settings, so a test can shorten them. They bound accidents, not a hostile statement: a session may raise its own.
  6. **Rollback before reuse.** Any error inside a command rolls the transaction back; the connection returns to the pool only after the rollback, and one that fails to roll back is closed (`docs/security.md` section 17, rule 1). This is the engine helper's job (section 8.1).

- The outcomes kept distinct for the browser: **refused by the ordering rules** — expected, with a reason the diner can act on ("a spice level is required", REQ-003.1); **no longer what you were shown** — the new review (REQ-024); and **a fault (500) or unavailable (503)**. The transaction that failed saved nothing — but the page cannot tell a failure from a reply lost after a successful save, so on a 500, a 503 or no reply at all it follows `docs/api.md` section 3, "When no outcome arrives": it reads again, shows what is true, and leaves the decision to the person. **Neither the engine nor the page ever sends a command again by itself** — an add above all, which is not idempotent.
- `docs/security.md` section 17, rule 3, says a timeout "is answered as a fault"; `docs/api.md` section 3 answers it 503 `unavailable`. This document follows `docs/api.md` for the code and reads the other as "a problem of the fault shape". The wording difference is open point AS-12.
- Recovery after a restart needs no special machinery: everything that matters is in PostgreSQL, and each screen asks the engine for the current cart, order or queue when it loads (NFR-011, NFR-012, REQ-066.4).
- An AI failure is confined to the conversation adapter by a time limit (REQ-053). A lost dashboard connection is shown by the browser (from A4; the first slice shows nothing — `docs/ui-design.md` UX-2 and `docs/security.md` section 15 make a working indicator a condition of any pilot), and on return the dashboard asks for everything outstanding and does not rely on replayed messages (REQ-065, REQ-066).
- How the outcomes are carried to the browser: as decided in ADR-0011; the codes themselves are `docs/api.md`'s. Deferred: time limits for the AI service (`docs/ai-design.md`).

*Why the boundary must be outermost, and what was checked.* Read on 2026-12-14: Starlette's documentation says a 500 handler is not used when debug is on ("a traceback response"), and that error-logging middleware "should ensure that it re-raises the exception all the way up to the server" — so an exception that reaches the framework's own outer handler is also handed to the server, whose logger writes the traceback with the driver's text. The security review read asyncpg's source the same day: the text of a PostgreSQL error includes its `DETAIL` and `HINT`. Not verified: the exact way to keep Uvicorn's error logger from writing such a traceback — the foundations task confirms it with ST-11 and the marker test (ST-12).

**Engine faults and HTTP replies are two things** (the owner's direction, 2026-12-14). Inside the engine a failure is a fault of one of two kinds — *defect*, or *timeout or unavailable* — carrying a kind, the SQLSTATE, the constraint name and the table, and never the driver's message, detail, hint or statement. Only the web adapter's boundary turns it into an HTTP reply: 500 `fault` or 503 `unavailable`, in the structured problem of `docs/api.md` section 3. A later adapter would turn the same fault into its own channel's wording.

### 8.3 Security and data handling

- **Isolation in place of sign-in (NFR-033).** The application accepts connections from the same machine only (the *loopback* address). PostgreSQL runs in a container whose port is published on the loopback address only; the controls and the checks for that are in ADR-0004, and the container's defaults in `docs/security.md` section 3. There is no tunnel, no hosting and no public name. No accounts exist, and this is not the staff authentication that external deployment requires.
- **Two run modes, both failing closed (`docs/security.md` SD-2).** The *ordinary mode* and the *phone-check mode* below. In both, the server process is started only by the project's one start command (section 8.5), which owns the listening socket — the address is never a command-line argument someone can change. The order is fixed: read the address from settings; refuse a wildcard address, an address the Mac does not have, and in the ordinary mode any address but `127.0.0.1` (IPv4 exactly — not `localhost`, not `::1`); bind; list the process's own listeners and print them; serve only if the list is exactly the expected one. A check that fails, or that cannot be made, stops the process before any request is served. What binds what:

  | Listener | Ordinary mode | Phone-check mode |
  |---|---|---|
  | The server process (pages, API, streams) | `127.0.0.1`, one port | `127.0.0.1` and the one phone-link address; nothing else |
  | PostgreSQL, development and test (the container's published ports) | `127.0.0.1:5432` and `127.0.0.1:5433` | The same; the mode does not touch them |
  | The Vite development server (development only) | Loopback only | Stopped |
  | Founder commands, dbmate, tests | Bind nothing; they connect out to the database on loopback | The same |

  *Why the start command and not a start-up hook.* Uvicorn runs the application's start-up code before it binds, so a hook cannot see the listener, and a stock launch takes the address from the command line (`--host 0.0.0.0` would serve the dashboard to the network). Uvicorn can instead be handed sockets that are already bound (its `server.py`, read by the security review on 2026-12-14; its settings page, read the same day, documents binding "to socket from this file descriptor" and a default host of `127.0.0.1`). The simpler alternative — the stock launch with the address in the run command — costs nothing to build and leaves SD-2 and ST-1 with nothing to hold on to.
- **The cookie.** Its name, attributes and the holder key derived from it are `docs/api.md` section 2 (ADR-0009; `docs/security.md` section 5). `Secure` is absent because the phone reaches the site over plain HTTP; that is permitted only inside this isolated environment.
- **The process-to-role map (ADR-0013).** The engine is handed one connection setting by the process that starts it (section 2):

  | Process | Connects as | Credential read from |
  |---|---|---|
  | The server process: every adapter and live updates | `app_runtime` | The application's file only, once, into one typed settings object (`docs/security.md` section 12) |
  | Founder commands for the menu, settings and the clock (terminal) | `app_runtime` (ADR-0013 rule 4; AS-10, confirmed) | The application's file |
  | The integrity check and reports (terminal; read only) | `app_runtime` (AS-10, confirmed by the owner) | The application's file |
  | The loader, the reset and a participant's deletion (terminal) | `app_migrator` | The second file, through a separate settings object the server never imports |
  | dbmate and the migration check | `app_migrator`; on the test server, the test migrator | The second file |
  | The role set-up command; Docker Compose | `postgres` | The second file |
  | Engine tests | The test runtime role | The second (tools) file, through a tests-only settings object; never the application's file (ADR-0004 item 4; AS-9, decided) |
  | Test clean-up, the per-test reload through the loader, the tests' barrier helpers | The test migrator | As above |

  **These rows are the complete list of what may use `app_runtime`:** the server process, the founder's menu, settings and clock commands, and the read-only integrity check and reports. Nothing else does. The server process never loads an administrative, migration or test credential. `app_runtime`'s grants are not widened to make an administrative operation possible: an operation that needs more runs outside the server process, from the terminal, as `app_migrator` (the owner's direction, 2026-12-14). The guard of `docs/data-model.md` section 9.5 on every destructive test operation is unchanged.

  No engine statement changes the schema, disables a trigger or sets `session_replication_role` (`docs/security.md` section 4); as `app_runtime` the database refuses them, and ST-13 shows it.
- **The iPhone check (NFR-010.1).** The check is required: the owner decided A-68 on 2026-12-13, and the diner site is still also checked in Safari on an iPhone. An iPhone cannot reach a loopback address, so for the check — and for trial participants using the founder's phone — the application, and never the database, is made reachable by that one phone, in a *phone-check mode* that is switched on deliberately and off again afterwards. How NFR-033 is kept while it is on is set out under "The phone check" below. `ASSUMPTION` AS-2 stays open until the owner accepts that procedure. One consequence for the screens: the phone reaches the site over plain HTTP, where browsers withhold certain features, so the diner site must not depend on them.
- **No real data (NFR-020, NFR-021).** The demonstration notice is part of every page; nothing in the system can send a message.
- **Untrusted text.** Everything a diner types is passed to the database as a parameter and shown as text, never as markup. For the model it is data, not instructions; the defences are `docs/ai-design.md`'s, and the engine boundary is the backstop — whatever the model is talked into, no request exists that changes a price or creates an unconfirmed order (REQ-046.2).
- **Secrets.** The database passwords (ADR-0004) and, once authorised, the AI service key live in local environment files that Git ignores; committed example files hold placeholders only (workflow, definition of done, item 8). The application's file carries only the runtime role's credential; the `postgres` and `app_migrator` passwords are in a second file the application's settings never read (ADR-0013 rule 5). The rules — read once into one typed settings object, no secret read elsewhere or printed, start-up stops naming a missing variable, file mode 600, generated and not chosen — and the stated limit of local credential isolation are `docs/security.md` section 12 and ADR-0013, "Stated limit".
- **`docs/security.md` (approved 2026-12-13) is the security design.** It keeps the phone-check design below, adds the threat model, the three tiers and the security tests, and its rules govern where this section is briefer — among them the three layers and the ordered checks before routing (section 8), the logging rules (section 10; section 8.6 here) and what the phone-check mode may and may not do, outbound traffic included (section 16). Database roles: ADR-0013.
- Deferred: what is sent to the AI provider and its terms (Group 4); retention and deletion (`docs/data-model.md`, NFR-022). One restaurant or many (brief D-8): as decided in ADR-0007. How a browser is tied to its cart with no sign-in: as decided in ADR-0009.

**The phone check: how NFR-033 is enforced and verified.** The owner's direction of 2026-12-13: "Do not assume that an iPhone hotspot alone guarantees network isolation. Document how NFR-033 will be enforced and verified during testing on my own iPhone." So isolation is made to rest on what the Mac is configured to do, and the hotspot is treated as untrusted.

| What could let anyone else in | Control | Kind | Check, and the expected result |
|---|---|---|---|
| The application listening on every address | The mode is given one address — the Mac's address on its link to the iPhone — and listens there and on loopback only. It will not start on a wildcard address, or on an address the Mac does not have | Enforced by configuration | After binding and before serving, the mode lists what is listening on its port: that address and loopback, nothing else. Otherwise it stops (the order is that of "Two run modes" above) |
| The Mac's other networks staying up: home Wi-Fi, Ethernet, a VPN | Switched off for the check. The mode will not start while any interface other than loopback and the phone link has an IPv4 address (the exact rule is fixed in the foundations task) | Enforced by configuration, after a manual step | The mode prints the interfaces that have an address: loopback and the phone link only |
| Another device on the phone's hotspot | The mode answers one client address only — the iPhone's, given when it is switched on — and refuses every other. The hotspot password is changed before each session and sharing with family members is off | The address rule: enforced by configuration. Who has joined: assumed | Once, in the foundations task: a second device of the founder's on the hotspot cannot open the site |
| The database ports | Never published beyond `127.0.0.1` (as decided in ADR-0004); the mode does not touch them | Enforced by configuration | On the Mac: ports 5432 and 5433 listen on `127.0.0.1` only, and a connection to them at the phone-link address is refused. Nothing is tested from the iPhone — Safari fails on a PostgreSQL port whether it is open or closed |
| The dashboard reaching the phone, or a page elsewhere in a browser calling the site under another name | On the phone-link address only the diner's pages and their requests are served — trial participants never get the dashboard (NFR-033.3). It is an allow-list: the diner pages and assets, `/api/diner` and the diner stream; everything else — the page at `/staff`, `/api/staff`, the staff stream, the API documentation page and the OpenAPI document — is refused. The rule is decided by the local address the connection was accepted on, and the one-client rule by the peer address; the `Host` check is additional and never substitutes for either. Always, not only in the mode: a request is served only if its `Host` header names the configured local address or, in the mode, the phone-link address; this also closes *DNS rebinding*, where a web page tricks a browser into calling a local site under a foreign name | Enforced by configuration | On the iPhone the dashboard's address, one staff API address and the documentation page do not open; a request to the application with another `Host` value is refused; a request arriving on the phone link with a loopback `Host` still gets only the diner site (ST-2, ST-16). To be confirmed in the foundations task: that the server gives each request the local address it was accepted on — the ASGI specification (read 2026-12-14) defines `server` as "the listening address for this server" and makes it optional |
| IPv6 | The mode listens on an IPv4 address only; the database mapping is IPv4 loopback only | Enforced by configuration | No IPv6 listener on any of the three ports |
| Anything else: the Vite development server, macOS Internet Sharing, the mode left on | The check uses the built screens served by the application; the development server is stopped and Internet Sharing is off. The mode runs in the foreground and the founder stops it. No tunnel tool is part of the project | Manual step | Steps 1 and 7 of the checklist |

**The mode is application behaviour, so the simpler alternative is set beside it.** *Simpler:* no mode — the founder starts the ordinary server on the phone-link address from the run command and follows the checklist by hand. It costs nothing to build, but nothing refuses a wildcard address, a second device on the hotspot, or the dashboard on the phone; NFR-033 and NFR-033.3 then rest on the hotspot and on the founder's care, which the owner has said not to assume. *The mode:* one start-up option and a few fixed rules — one listening address, one client address, diner pages only, the `Host` check — ESTIMATE 2–4 founder hours within the foundations task, reviewed as an entry-point change. **Recommended: the mode.** Moving from the simpler form to the mode later costs the same hours; the `Host` check is wanted in either case.

| How the phone reaches the Mac | What isolation rests on | Read in Apple's documentation | To be confirmed in the foundations task |
|---|---|---|---|
| A USB cable, with the Mac's Wi-Fi off — **proposed first** | A link that only the cable carries to the Mac; but the phone's hotspot may still admit other devices on the phone's side, so the controls above still apply | "You can connect a Mac or Windows device to the Personal Hotspot on your iPhone using the USB cable" | That the Mac gets an address the iPhone can open; whether it works with "Allow Others to Join" off; whether other hotspot devices can reach the Mac |
| The iPhone's Wi-Fi hotspot — the fallback | The hotspot password and who is let in — which is why it is not relied on | The password is "at least eight characters long"; "If you're connecting another Apple device and you're signed in to the same Apple Account on both devices, you don't need to enter a password"; "If you use Family Sharing, you can share your Personal Hotspot with any member of your family"; the number of devices "depends on your carrier and iPhone model" | Whether devices on the hotspot can reach one another; how to see which have joined |
| The home network with the Mac's firewall — **not used** | Everyone else on that network. The firewall decides by application, not by who is calling, so it cannot admit one phone and refuse the rest | "A firewall can protect your Mac from unwanted contact initiated by other computers"; for each app or service one can "choose whether to allow or block connections through the firewall"; the page describes no rule by the caller's address | — |

The iOS Simulator is a complement for layout work only: NFR-010.1 and the owner's decision on A-68 require the check on an iPhone, and a simulator on the Mac is not one.

**The checklist, run each time the mode is switched on.** A failed step means the mode stays off; the phone check is not made until the cause is found.

1. Other networks off: Wi-Fi off (cable) or joined to the iPhone's hotspot only; Ethernet unplugged; any VPN off; Internet Sharing off; the Vite development server stopped. *Expected:* one active interface besides loopback.
2. Hotspot password changed since the last session; family sharing of the hotspot off. *Expected:* done — this step cannot be checked from the Mac.
3. Docker Desktop not updated since the database checks last passed, or those checks re-run (ADR-0004). *Expected:* loopback only on 5432 and 5433.
4. Switch the mode on with the Mac's address on the phone link and the iPhone's address. *Expected:* it prints the one address and port it listens on, and the one client it answers.
5. On the Mac: connect to ports 5432 and 5433 at the phone-link address. *Expected:* refused. On the iPhone: open the site, then the dashboard's address (`/staff`), one staff API address and the API documentation page. *Expected:* the site opens; none of the other three does.
6. Make the check.
7. Switch the mode off and list what is listening. *Expected:* the application on loopback only.

The date, the link used and each result are recorded. The mode writes its own checks to a local log whose place the foundations task fixes; steps 2 and 5 are noted by the founder; and the record is shown when a milestone is presented for acceptance, which is when NFR-033 is checked (NFR-033.5).

**What is still assumed after every check:** that no device the founder is unaware of is on the hotspot forging the iPhone's address; that the iPhone itself relays nothing; that the founder follows the checklist; and that reading the traffic does no harm — it is plain HTTP, and every item of data is fictional (NFR-020). The items marked "to be confirmed" in the table above are assumptions until the foundations task has tested them.

Sources, read 2026-12-13: Apple, "Share your internet connection from your iPhone" — <https://support.apple.com/guide/iphone/share-your-internet-connection-iph45447ca6/ios>; "How to set up a Personal Hotspot" — <https://support.apple.com/en-us/111785>; "Block connections to your Mac with a firewall" — <https://support.apple.com/guide/mac-help/block-connections-to-your-mac-with-a-firewall-mh34041/mac>. Secure contexts over plain HTTP — MDN, <https://developer.mozilla.org/en-US/docs/Web/Security/Secure_Contexts>.

### 8.4 Testing and evaluation

- Most acceptance criteria are statements about the rules, so most tests address the engine directly, on a real PostgreSQL: fast, repeatable, no browser, no AI. RO-1 to RO-3 to the cent come first. There is no test-only clock: a test that needs a particular time sets the product's clock through the founder command, which arrives with the A2 widening; no test changes the server's real clock or relies on the wall-clock time of the run (`docs/data-model.md` section 9.6, point 7). Until the widening a test cannot fix a literal time — how first-slice tests then state times is open point AS-11.
- Integrity tests (EVAL-030) are written with the behaviour they protect: against the engine, including simultaneous confirmations; then through the web adapter; later through the conversation adapter on the simulated provider (REQ-085.3).
- Browser logic with requirements of its own — the dashboard's alert timing — has unit tests with a controllable clock. A small number of whole-journey browser tests cover J-1 and J-4 and run the automated accessibility check (NFR-015.4).
- **Concurrency tests.** The 34 obligations CT-01 to CT-34, their six forcing techniques and the slice each arrives with are `docs/data-model.md` section 6.12 (with the first slice: CT-01 to CT-16, and CT-23 to CT-34 in part; CT-01, CT-05 and CT-27 are repeated through the web adapter). They are not restated here. What the architecture provides so that they can be written:
  1. The engine starts against any connection setting without the web application (section 2).
  2. **No hook, flag or delay exists in the engine's code for a test's benefit.** Tests force an interleaving from outside, with connections of their own.
  3. The engine's pool in a test run holds at least as many connections as the largest "together" in the list (10); otherwise commands queue in the pool and a test passes without contention.
  4. Engine sessions can be told from a test's helper sessions by configuration alone — for example an `application_name` in the connection setting.
  5. Helper connections: a barrier helper connects as the test migrator, because `app_runtime`'s grants do not allow the table lock a barrier needs; a helper that watches or ends a session connects as the role of that session; tests that hold a transaction open set their own timeouts. (PostgreSQL 18 manual, read by the database review on 2026-12-14. Whether one role can see another role's wait state is not verified — the foundations task confirms it. Data model section 6.12 does not name these roles; this is where they are stated.)
  6. The import contract of section 8.5 exempts the test package, which opens driver connections of its own.
- **Security tests.** ST-1 to ST-18, the slice each arrives with, and the milestone record (SD-4) are `docs/security.md` section 18. What the architecture provides for them: the start command that owns the socket, with a listener-listing step a test can substitute so that "cannot be made" can be provoked (ST-1); the one request pipeline in front of everything served (ST-2, ST-6, ST-16); an application built by a function that takes its engine, so a test provokes a fault with no test-only route (ST-11); one named application log a test can read, and the test server's own log readable by the test run (ST-5, ST-12; section 8.6); the two settings objects and files of section 8.3 (ST-13, ST-15); timeouts a test can shorten (ST-14).
- **On-device checks** — made on the iPhone in the phone-check mode (section 8.3), not assumed, and recorded with the checklist: those of `docs/ui-design.md` section 8 (the fixed bar and the item sheet with Safari's toolbars at 360 pixels; the live-update connection surviving the screen locking and re-reading on unlock; a page restored by "back" re-reading) and the cookie-persistence item of `docs/api.md` section 2. They cannot be automated; under the workflow each is a documented manual check in the task that owns it.
- The evaluation run (REQ-080) is a founder command; its design is `docs/ai-design.md`'s.
- All five of the workflow's automated checks apply to this stack — unit tests, integration tests, linting, type checking (for both languages) and migration validation. None is recorded as not applicable.

**The clock, and tests that depend on time** (AS-11, decided: the first slice tests relative times; the settable clock stays in the widening).

- *What the engine reads.* PostgreSQL's `clock_timestamp()` — plus the stored offset, from the widening — once per command, after its locks are held (`docs/data-model.md` sections 4.1 and 6.3). `clock_timestamp()` is the actual time at the moment it is called and moves on during a transaction; `now()` is fixed at the transaction's start, which would be the time *before* a command waited for its locks. Reading once means every time a command records is the same instant. Times are stored as instants (`timestamptz`) and shown in the restaurant's time zone, never the Mac's or the browser's.
- *What a first-slice test may assert.* Relations between values the engine returns: the estimate is the submission time plus the preparation duration; a status change is not earlier than the one before it; the clock in a reply is not earlier than a time already recorded. Local times are checked by converting the engine's instant with the restaurant's time zone.
- *What it may not rely on.* The test process's clock or time zone; the time of day or the date of the run — no first-slice rule depends on either, since opening hours arrive with the widening; two commands sharing an instant or a calendar day. A test therefore passes at any hour, including one that straddles midnight.

### 8.5 Local development and future deployment

- **Stage A is local only.** The application (FastAPI under its server), the front-end tooling and dbmate run directly on the Mac; one command starts the application, and the screens are built into files it serves (ADR-0006). As decided in ADR-0004, Docker Compose runs PostgreSQL only, as two servers: *development*, whose data is kept, and *test*, whose data is thrown away — each published on the loopback address, on its own port, with its own database name and its own three roles and passwords (ADR-0013 rule 7). Both run with `log_error_verbosity = terse` (data model DM-18). There is no other environment. The one start command owns the application's listening socket (section 8.3). The Vite development server binds loopback only; the foundations task confirms that (Vite's documented default for `server.host` is `'localhost'`, read 2026-12-14) and what `Host` the backend receives through its proxy, which was not verified.
- **Creating a database** (the owner's direction on ADR-0005: "Include migration testing and database initialization in the subsequent design"). Four steps, each one command recorded in `AGENTS.md`: start the servers; create the roles with the repeatable set-up command, as `postgres` — roles are in no migration and not in the image's first-start scripts (ADR-0013 rule 6); apply every migration with dbmate, as `app_migrator`; load the reference restaurant with the loader, as `app_migrator`. The structure comes from the migrations and from nowhere else — the container image's own start-up scripts are not used for it (ADR-0004). That the loader is a founder command through the engine and not a migration is settled: `docs/data-model.md` sections 9.4 and 10.5. The test database is created the same way at the start of every test run, from the migrations, with both fixture restaurants loaded.
- **Two different ways of emptying, not to be confused.** *The reset* (NFR-022.1) is a founder command through the engine, as `app_migrator`: it uses `DELETE`, never `TRUNCATE`, and never removes the database's storage (data model section 6.8). *Test clean-up* is the test harness, as the test migrator: between tests one `TRUNCATE … RESTART IDENTITY` by direct SQL, then both fixture restaurants reloaded through the loader. The ten test-isolation rules are data model section 9.6.
- **The destructive-operation guard** (the owner's direction on ADR-0004, "Verify database identity and credentials in addition to the port before allowing destructive test operations"). Every test operation that empties tables or creates or drops a database first calls the guard of data model section 9.5 — the port, the database name with the test prefix and a test role as `session_user`, checked on the very connection that does the damage. Every dbmate call names its connection setting explicitly; scratch databases carry the test prefix.
- **Testing migrations.** The workflow's check, run on the throw-away test server and never on development data: (1) every migration applies, in order, to an empty database; (2) the new migrations apply to a database built from the migrations as they stand on `main` — the previous schema version — loaded with both fixture restaurants and an order in each status before the new migrations apply, after which the integrity check reports zero (data model section 9.2). It runs as the test migrator, behind the guard above. Two further conditions keep it honest: the schema file committed beside the migrations equals a fresh dump taken after (1), which catches a forgotten dump or an old migration edited after the fact; and a dump step that produces nothing is an error (ADR-0005; how `pg_dump` is supplied is in ADR-0004). What this cannot show — that a migration is safe for rows already stored — belongs to `docs/data-model.md`'s migration guidance and to the focused migration review.
- **Future deployment is not designed now.** Four habits keep it open at no cost: configuration through environment variables; no application state in local files — everything in PostgreSQL (logs are local files, and are not state); no dependence on there being only one machine, beyond the live-update mechanism, as decided in ADR-0010; and plain HTTP and the cookie's absent `Secure` attribute never leave the isolated environment (`docs/api.md` section 2). Packaging the application in a container is a Group 5 decision (section 12), not a Stage A one.

**Development tools — an evaluation** (the owner's direction on ADR-0003: "Evaluate uv, pytest, Ruff and a static type checker during the development tooling decisions"). These are choices inside the accepted stack, so they need no ADR (workflow). They are proposals: the foundations task fixes them, pins exact versions, and records each check as one command in the Commands section of `AGENTS.md`. Versions are those current on 2026-12-13.

| Job | Proposed | Main or simpler alternative | Why |
|---|---|---|---|
| Python version, environment and dependencies | uv 0.13.15 | pip with `venv`: comes with Python, but has no lock file of its own. Poetry: a lock file, but does not install Python | One tool for all three: its documentation says it "Installs and manages Python versions" and provides "a universal lockfile", so every machine resolves the same versions. Cost: one more tool, from one vendor |
| Running the application | Uvicorn 0.56.0 | Not evaluated further: at Stage A's load any maintained server of this kind will do | The usual companion to FastAPI. Its authors class it "Beta" |
| Tests | pytest 9.2.0 with pytest-asyncio 1.5.0 | `unittest`: in the standard library, but more to write for every test and little help with asynchronous code | The most widely used Python test runner. See the note below |
| Lint and format | Ruff 0.17.7 for both | Flake8, Black and isort: three tools and three configurations | One tool, one configuration |
| Static type checking | mypy 2.4.1, strict, with Pydantic's plugin | Pyright 1.1.414 — see the comparison below | The longest-established checker, and the one Pydantic supports with a plugin of its own |
| The import boundary of ADR-0002 | Import Linter 2.17, run as part of the lint check | A hand-written test that reads the imports: no dependency, but ours to maintain. Code review alone: not enforceable | "Import Linter allows you to impose constraints on the imports between your Python modules". Rules 1 and 2 of ADR-0002 — the engine imports no adapter, no web framework and no AI library; no adapter imports the database driver — become written contracts, and breaking one fails the lint check. Made exact: the driver is imported only by the engine's data-access modules; adapters and founder commands import only the engine's command interface, never its data-access modules or its transaction helper; the server process's code never imports the second file's settings object (section 8.3); the test package is exempt from the driver rule (section 8.4) |
| Front end: packages | npm, which comes with Node | pnpm | Nothing more to install |
| Front end: unit tests | Vitest 5.1.2 | Jest | Uses the Vite configuration already present |
| Front end: type checking | The TypeScript compiler, checking only | — | Part of TypeScript |
| Front end: lint and format | **Open — see the flag below.** Biome 2.6.11, or ESLint 10.17.0 with typescript-eslint 8.75.0 | Each is the other's alternative | — |
| Front end: whole journeys and accessibility | Playwright 1.66.0, with an automated accessibility check | — | Drives a real browser through J-1 and J-4 (section 8.4; NFR-015.4) |

*Type checkers compared.* **mypy** is installed like any other Python dependency, and Pydantic "ships with a mypy plugin that adds a number of important Pydantic-specific features", "tested against the latest mypy version". **Pyright** (Microsoft) is the main alternative; it is distributed through npm and needs Node, so the Python checks would depend on the JavaScript toolchain — the package of the same name on PyPI is a community wrapper around it. **ty** (from the makers of uv and Ruff) and **Pyrefly** (Meta) are both described as stable by their authors and are newer; how well they understand Pydantic models was not verified. Proposed: mypy. What would change it: asyncpg's package record does not mark it as typed (whether it carries type information all the same was not verified), so the foundations task tries the checker on the first engine module; if mypy is poor there, Pyright is next.

*Pinned dependencies* (`docs/security.md` section 1 relies on this). Both lock files — uv's and npm's — are committed and installs use the locked forms; the PostgreSQL image is pinned by tag and digest (ADR-0004 item 1); dbmate is installed at a pinned version from a stated source. Auditing and scanning are tier T2 (`docs/security.md` section 8).

*What asynchronous tests against a real PostgreSQL need.* A plugin that runs `async` tests (pytest-asyncio). The test server of ADR-0004, migrated at the start of the run. A known starting state for each test, reached by emptying tables and not by rolling a transaction back — the integrity tests (EVAL-030) use several connections that really commit, which a rolled-back transaction cannot show. And one event loop shared by the tests and the connection pool: a common stumbling block, whose setting is fixed in the foundations task. The roles, the pool size, the helper connections and the guard are in section 8.4 and above; tests run one at a time (data model section 9.6).

**Compatibility** (the owner's direction: "Verify compatibility of all selected dependencies"). Read from each project's own package record or documentation on 2026-12-13; checked again when versions are pinned.

| Dependency | Version checked | Python 3.14 | PostgreSQL 18 | Evidence |
|---|---|---|---|---|
| Python | The 3.14 series; the exact release is pinned in the foundations task | — | — | ADR-0003 |
| FastAPI | 0.168.0 | Yes | — | Requires Python 3.11 or newer; lists 3.11 to 3.15 (PyPI) |
| Pydantic | 2.14.4 | Yes | — | Lists versions up to 3.15 (PyPI) |
| Uvicorn | 0.56.0 | Yes | — | Requires 3.11 or newer; lists 3.11 to 3.15 (PyPI) |
| asyncpg | 0.32.0 | Yes | Yes | Lists 3.9 to 3.14 (PyPI); "PostgreSQL versions 9.5 to 19" (its documentation) |
| dbmate | 2.39.0 | Not applicable — a single program | **Not verified** | Its documentation names no supported versions. It relies on `pg_dump`, which must be version 18 or newer (ADR-0004) |
| PostgreSQL image | `postgres:18.7-trixie` | — | Yes | Official image list; published for Apple-silicon Macs |
| pytest | 9.2.0 | Yes | — | Lists 3.10 to 3.15 (PyPI) |
| pytest-asyncio | 1.5.0 | Yes | — | Lists 3.10 to 3.15; needs pytest 8.4 or newer (PyPI) |
| Ruff | 0.17.7 | Runs on it: yes. Checking 3.14 syntax: not verified | — | Lists 3.7 to 3.15 (PyPI) |
| mypy | 2.4.1 | Yes | — | Lists 3.10 to 3.15 (PyPI) |
| Import Linter | 2.17 | Yes | — | Requires 3.11 or newer; lists 3.11 to 3.15 (PyPI) |
| uv | 0.13.15 | Yes | — | Lists 3.8 to 3.15 (PyPI) |
| Pyright, Pyrefly (alternatives) | 1.1.414, 1.5.3 | **Not verified** | — | Their package records do not say |
| ty (alternative) | 1.4.0 | Runs on it: yes | — | Lists 3.8 to 3.15 (PyPI) |

| Front-end dependency | Version checked | Works with | Evidence (npm registry) |
|---|---|---|---|
| Node.js | 26, the long-term-support line | — | ADR-0006 |
| Vite | 8.4.2 | Node 26: yes | Requires Node `^20.19.0 \|\| >=22.12.0` |
| React, with Vite's React plug-in | 19.3.1; 6.3.1 | Vite 8: yes | The plug-in requires Vite `^8.0.0` |
| TypeScript | 7.0.2, the registry's "latest" | See the flag | — |
| Vitest | 5.1.2 | Node 26: yes. Vite 8: yes | Node `^22.12.0 \|\| ^24.0.0 \|\| >=26.0.0`; Vite `^6.4.0 \|\| ^7.0.0 \|\| ^8.0.0` |
| ESLint | 10.17.0 | Node 26: yes | Node `^20.19.0 \|\| ^22.13.0 \|\| >=24` |
| typescript-eslint | 8.75.0 | **TypeScript 7: no** | Requires TypeScript `>=4.8.4 <6.1.0` |
| Biome | 2.6.11 | Does not depend on the TypeScript package | Its package record |
| Playwright | 1.66.0 | Node 26: yes | Requires Node 20 or newer |

**Flagged.**

1. **typescript-eslint does not declare support for TypeScript 7**, the version an ordinary install now gives. Two ways through, to be settled in the foundations task: (a) lint and format with Biome, which has an accessibility rule group and a React rule set, and take TypeScript as it comes; or (b) hold TypeScript at the newest 6.0 release and use ESLint with typescript-eslint, the more widely used pair. Proposed: (a), if a trial on the first screen shows its React and accessibility rules are adequate; otherwise (b). Not verified: the newest 6.0 release number; whether React's type definitions support TypeScript 7; Biome's individual React rules.
2. **dbmate states no supported PostgreSQL versions.** It sends plain SQL and calls `pg_dump`, so the risk is low; the first act of the foundations task is to apply a migration and write a schema dump against PostgreSQL 18.
3. Nothing proposed is known to lack support for Python 3.14 or PostgreSQL 18. The "not verified" entries are gaps in the evidence, not known failures.

Sources, read 2026-12-13: the PyPI and npm registry records of each package named; uv — <https://docs.astral.sh/uv/>; Import Linter — <https://import-linter.readthedocs.io/en/stable/>; Pydantic's mypy integration — <https://pydantic.dev/docs/validation/latest/integrations/dev-tools/mypy/>; Biome's linter — <https://biomejs.dev/linter/>. Not verified, and stated from general knowledge: Poetry's and pip's features; that Uvicorn is the usual companion to FastAPI; that pytest, mypy, and ESLint with typescript-eslint are the most widely used or longest-established of their kind; the event-loop point; the accessibility-check package for Playwright.

### 8.6 Observability

Stage A needs to see what happened, not to be monitored: readable logs with one identifier per request — the `request_id` of `docs/api.md` section 3, returned on every reply and the value the founder searches for — and the business records of NFR-030, which are data in PostgreSQL and not logs. The log rules A-1 to A-5 (`docs/data-model.md` section 10.4, which hands them to this document) and L-1 to L-3 (`docs/security.md` section 10) apply to every logger in the process, the server's access and error loggers included, and to founder commands: no sensitive value, token or holder key, no request or response body, and a database error as its code, constraint name and table only — which section 8.2's engine fault type makes the only form available to log. The application's log goes to one named place, fixed in the foundations task, so the founder and a test can read it. The integrity check prints PostgreSQL's count of detected deadlocks (`pg_stat_database.deadlocks`) beside REQ-081's counts (data model section 6.11). Response times (NFR-001, NFR-003 to NFR-005) are measured by tests and by the evaluation run. No telemetry pipeline is proposed — on one laptop there is nothing to send it to (section 12, Group 5).

## 9. Non-functional requirements — where each is met

| Requirement | How the architecture meets it |
|---|---|
| NFR-001, NFR-003 — five seconds to staff and to the diner | Open screens learn of a saved change from committed data through one held-open connection, as decided in ADR-0010; live updates carry it to open screens (as decided in ADR-0010) |
| NFR-004 — assistant response time | The chat shows "working" as soon as a message is sent; the rest is the AI service's time, measured before it is optimised |
| NFR-005, NFR-006 — responsiveness and prototype load | One process and a local database, with no cache: the menu is read when asked for, which also meets REQ-005's sixty seconds |
| NFR-010, NFR-015 — browsers and accessibility basics | Diner screens designed for a 360-pixel phone width first (the owner's "mobile-first"); the dashboard for a laptop and for a tablet-sized 1024 × 768 window; accessibility checked automatically from the first screen |
| NFR-011 — the cart survives | The cart is kept by the engine in PostgreSQL, never only in the browser; the browser is tied to its cart as decided in ADR-0009 |
| NFR-012 — nothing lost or duplicated | Section 8.1 |
| NFR-020, NFR-021 — a demonstration, with no outbound messages | Section 8.3; the system context has no outbound channel |
| NFR-022 — test data kept and removable | Reset and deletion are founder commands run from the terminal as `app_migrator` (section 8.3); the rules are `docs/data-model.md` sections 6.8 and 9.5 |
| NFR-023 — bounded AI spend | The conversation adapter asks the engine for the day's recorded cost before starting a conversation |
| NFR-030 — records | Written by the engine in the same transaction as the event they describe |
| NFR-031 — test conditions on demand | Founder commands; the clock is one engine function that reads the database server's time — plus the stored offset, from the A2 widening (`docs/data-model.md` section 4.1, DM-3) — once per command, after its locks are held. No rule reads the process's or the device's time, so a chosen time governs every rule in both interfaces and reaches the pages in each tick (`docs/api.md` section 7) |
| NFR-032 — later capabilities | Section 10 |
| NFR-033 — isolated demonstration | Section 8.3; `docs/security.md` |

## 10. Later capabilities left possible (NFR-032)

Nothing is built, configured or paid for on account of any of these.

- **Availability of an individual modifier option.** Whether a selection can be ordered is decided in one place in the engine. Later, an availability value would be added to options and one more check to that place; carts, orders, both interfaces and the dashboard would not be redone. (A request to `database-architect`: options are records of their own.)
- **Ordering and tracking by SMS, WhatsApp and voice.** Each would be a new adapter that supplies its own holder key in place of the cookie's and calls the same engine commands, receiving the same outcomes (`docs/api.md` section 10). The engine identifies a cart by its own identifier and decides ownership from the holder key it is given, never from a browser cookie, and records the interface as a value on the order (BR-033); tracking is an engine query any adapter can present. The engine, the data and the dashboard would not be redone.
- **Staff authentication.** Every staff action enters through the staff adapter, and the engine already records who caused each change (NFR-030.1). Later, a check would be placed on that one adapter — and on live updates and any other entry point through which staff data is reached — and a staff identity would replace the fixed value "staff"; the engine's rules and the order history would not be redone.

## 11. The ten design topics — where each lives and when it is written

The project's four planned documents carry all ten; no new document is proposed.

| # | Owner's topic | Lives in | Written by | When |
|---|---|---|---|---|
| 1 | System architecture | This document, sections 1, 4, 6, 7 | software-architect | Pass 1 |
| 2 | Component responsibilities and boundaries | This document, sections 2, 3 | software-architect | Pass 1 |
| 3 | Data model and state machines | `docs/data-model.md`. The lifecycles themselves are already fixed by requirements §2 | database-architect | Pass 2 — after groups 1 and 2 are accepted, with Group 3 |
| 4 | API contracts | `docs/api.md` — the first slice's operations first | software-architect | Pass 2 |
| 5 | AI conversation and tool-calling design | `docs/ai-design.md`, within the boundary of section 3 | ai-architect | With Group 4 — can be reviewed while A1 and A2 are built |
| 6 | Order integrity and concurrency design | This document, section 8.1; its constraints and locks in `docs/data-model.md` | software-architect, database-architect | Pass 2, with the Group 3 decision |
| 7 | Error handling and recovery | This document, section 8.2; the error format in `docs/api.md` | software-architect | Pass 2 |
| 8 | Security and data-handling design | `docs/security.md` (approved 2026-12-13) — the security design; this document, section 8.3, for the run modes, the process-to-role map and the phone check; sensitive data and retention in `docs/data-model.md`; what reaches the AI provider in `docs/ai-design.md` | security-architect, with the other three | Pass 2; the AI part with Group 4 |
| 9 | Testing and evaluation strategy | This document, section 8.4; the evaluation in `docs/ai-design.md` | software-architect, ai-architect | Pass 2; evaluation with Group 4 |
| 10 | Local development and future deployment | This document, section 8.5 | software-architect | Pass 2 for local — drafted on 2026-12-13 with the revised ADR-0004; deployment not in Stage A |

**Order of work.** Pass 1 (done): architecture draft and the ADRs of groups 1 and 2. On 2026-12-13 the owner accepted ADR-0002, ADR-0003, ADR-0005 and ADR-0006 and returned ADR-0004 for revision. Pass 2 (in progress): the revised ADR-0004; the Group 3 ADRs; `docs/data-model.md` and `docs/api.md` for the first slice; and sections 8.1 to 8.5 completed — 8.3 and 8.5 were extended on 2026-12-13. State on 2026-12-14: ADR-0004 and ADR-0007 to ADR-0013 are accepted; `docs/data-model.md`, `docs/security.md`, `docs/api.md` and `docs/ui-design.md` (the last two for the first slice) are approved; section 8 was brought into line with them after boundary reviews by `database-architect` and `security-architect`; this document awaits the owner's approval. Pass 3: the task plans for the foundations slice and the first slice. Group 4 and `docs/ai-design.md` proceed alongside from pass 2 and are needed before A3.

## 12. Decision map

Every decision Stage A needs under the workflow's ADR triggers, in dependency order, in review groups of at most five.

**Group 1 — the shape of the system** (decided 2026-12-13)

| Decision | Drafted by | State |
|---|---|---|
| How the code is divided, and how many programs run | software-architect | ADR-0002, Accepted 2026-12-13 |

**Group 2 — the core stack** (decided 2026-12-13; each depends on Group 1)

| Decision | Drafted by | State |
|---|---|---|
| Backend language and web framework | software-architect | ADR-0003, Accepted 2026-12-13 |
| Primary database, and where it runs in Stage A | software-architect; database-architect to confirm | ADR-0004, Accepted 2026-12-13. The owner accepted PostgreSQL 18 as the database and asked for the record to be revised to run it through Docker Compose |
| How the application reads and writes the database, and how its structure changes | software-architect; database-architect to confirm | ADR-0005, Accepted 2026-12-13 |
| The screens, and whether they add a running program | software-architect | ADR-0006, Accepted 2026-12-13 (its Option A) |
| Which database role each part of the product connects as — refines ADR-0004, arrangement item 5 | Main session, from `docs/security.md` SD-1 and `docs/data-model.md` section 10.5 | ADR-0013 (three database roles), Accepted 2026-12-13 |

**Group 3 — data ownership, identity and integrity** (decided 2026-12-13; `docs/data-model.md` and `docs/api.md` were written on it). Decided in this order: ADR-0007 first; ADR-0008 together with ADR-0009; ADR-0010 together with ADR-0011; ADR-0012 after the data model.

| Decision | Drafted by | State |
|---|---|---|
| One restaurant or many: who owns which data. This is the brief's D-8, due "before the Stage A architecture is approved" | software-architect; database-architect to confirm | ADR-0007 (one restaurant or many), Accepted 2026-12-13 |
| How a browser is tied to its cart and its orders with no accounts (A-20), without closing off other channels | software-architect | ADR-0009 (tying a browser to its cart), Accepted 2026-12-13 |
| How confirm-what-was-shown, exactly-once creation and simultaneous cart changes are guaranteed | software-architect; database-architect to confirm | ADR-0008 (order submission integrity: confirmation, exactly-once, concurrency), Accepted 2026-12-13 |
| How changes reach open screens: a held-open connection or frequent asking — and how reminders and the overdue mark stay within their tolerances when the dashboard's tab is hidden, which the design must achieve (AS-7) | software-architect | ADR-0010 (live updates), Accepted 2026-12-13 |
| The style of the API, its error format and its versioning | software-architect | ADR-0011 (API style), Accepted 2026-12-13 |
| Six refinements to ADR-0005 and ADR-0008 found in writing the data model: the two founder deletions in the lock order, the revision counter, the deadlock claim, the lock strength, one refusing trigger. No decision changes | database-architect; assembled by the main session | ADR-0012 (refinements from the data model), Accepted 2026-12-13 |

**Group 4 — the assistant** (to be drafted by `ai-architect`; needed before A3, and reviewable while A1 and A2 are built — requirements §10.7, opportunity 3)

| Decision | Drafted by | State |
|---|---|---|
| AI provider and model family (candidates: OpenAI, Gemini), with data-handling terms. Any paid use needs the owner's separate authorisation | ai-architect | To be drafted |
| How the conversation is driven: the provider's native function calling in a plain loop, or a framework (the owner's "LangGraph where justified") | ai-architect | To be drafted |
| Evaluation tooling: a runner in the codebase, or an evaluation framework or service | ai-architect | To be drafted |

**Group 5 — before any external deployment** (not needed in Stage A; listed so that each of the owner's candidates has a place)

| Decision | Owner's candidate | Why Stage A does not need it |
|---|---|---|
| Staff authentication | Firebase Authentication | NFR-033 allows Stage A to have no sign-in, as an isolated demonstration, and NFR-032 forbids building for it now. Decided when external deployment is first planned |
| Hosting platform | Google Cloud | Stage A runs only on the founder's equipment (NFR-033) |
| Containerising the application for deployment | Docker | Here "Docker" means building the application itself into a container image for a host to run. In Stage A the application runs directly on the founder's machine, and the owner's direction is "Do not containerize the entire application unless a specific requirement justifies it". Docker Compose is used in Stage A for the database only (ADR-0004, accepted); that is a development tool, not this decision |
| Infrastructure as code | Terraform — **decided, ADR-0014 (2026-12-14)** | There is no infrastructure to describe; the record builds nothing and changes nothing in Stage A |
| Telemetry and monitoring | OpenTelemetry | One process on one laptop; section 8.6 |

**Candidates with no decision in Stage A.** *Rust:* no part of Stage A is limited by processor speed (ADR-0003, Option E). *Telnyx and the voice services:* Stage B and the separate voice feasibility plan (D-19); no Stage A component.

**Needing no ADR** — choices inside the chosen stack, recorded in the foundations task and in `AGENTS.md`: the dependency managers, test runners, linters, type checkers and screen-building libraries. They are evaluated in section 8.5. Continuous integration on GitHub Actions begins when the owner authorises a remote repository (workflow); until then the checks run locally.

**The owner's directions on acceptance, and where each is addressed.** Given on 2026-12-13 and recorded in full in `docs/discovery-notes.md`, section 2. Each accepted record also carries its own table. ADR-0008 (order submission integrity) is named here as the record in which a direction is taken up.

| Record | Direction | Where it is addressed |
|---|---|---|
| ADR-0002 | Idempotent order submission | ADR-0008; `docs/api.md`; section 8.1 |
| ADR-0002 | Database-enforced uniqueness | ADR-0008; `docs/data-model.md` |
| ADR-0002 | Transaction boundaries | ADR-0005, rule 3; ADR-0008; section 8.1 |
| ADR-0002 | Concurrent order modifications | ADR-0008; `docs/data-model.md`; section 8.1 — as read below |
| ADR-0002 | Duplicate requests and retries | ADR-0008; `docs/api.md` |
| ADR-0002 | Confirmation tied to the exact cart version | ADR-0008; section 8.1 (REQ-024) |
| ADR-0002 | Separation of AI interpretation from business decisions | Section 3; `docs/ai-design.md` (Group 4) |
| ADR-0002 | "Maintain enforceable architectural boundaries" | The import check of section 8.5, part of the lint check; set up in the foundations task |
| ADR-0002 | "All ordering channels must use the same authoritative business rules" | Section 2: one engine; REQ-054, EVAL-040; the integrity tests run through every adapter (section 8.4) |
| ADR-0003 | Evaluate uv, pytest, Ruff and a static type checker; verify compatibility of all selected dependencies | Section 8.5 |
| ADR-0004 | Docker Compose for the database only; the port bound to localhost; a current Docker version; isolation verified; persistent development data; a separate isolated test database; remaining material disadvantages identified | ADR-0004, revised; sections 8.3 and 8.5 |
| ADR-0004 | "Verify database identity and credentials in addition to the port before allowing destructive test operations" | `docs/data-model.md` section 9.5; section 8.5, "The destructive-operation guard" |
| ADR-0013 | Separate bootstrap, migration and runtime credentials; "The FastAPI process should receive only its required runtime credentials"; "Keep migration timeout settings separate" | ADR-0013 rules 5 and 8; sections 8.2 and 8.3 |
| ADR-0005 | Migration testing and database initialisation | Section 8.5; `docs/data-model.md`, migration guidance; the foundations task |
| ADR-0006 | Marketing websites and SEO kept outside the decision | Not decided anywhere in Stage A; a new ADR when a public page becomes a requirement |
| ADR-0006 | Diner interface mobile-first; dashboard suitable for laptops and tablets | Section 9, NFR-010 — as read below |
| iPhone testing | "Do not assume that an iPhone hotspot alone guarantees network isolation"; document how NFR-033 is enforced and verified | Section 8.3, "The phone check"; AS-2 |

*How two directions are read against the approved requirements* — both readings were accepted by the owner on 2026-12-13 ("Accept your remaining interpretations as stated"; `docs/open-questions.md`, Q-024):

- **"Concurrent order modifications."** Three situations exist in Stage A: (i) simultaneous changes to one cart — two tabs, or the chat and the cart view (REQ-016); (ii) a confirmation that races a cart change or another confirmation (REQ-024, REQ-025); (iii) the same staff action repeated, or two staff actions on one order at once (BR-040; REQ-067.4, REQ-068.5, REQ-069.5, REQ-071.6). A diner changing an order after it has been submitted is not a Stage A capability: requirements §2.2 lists "any change by the diner or the assistant after creation (D-14)" under what cannot happen. If the owner meant that, it is a change to an approved requirement.
- **"Mobile-first" and "laptops and tablets."** Within NFR-010: the 360-pixel phone width of NFR-010.1, and the tablet-sized 1024 × 768 window of NFR-010.3. No tablet device and no touch operation is tested in Stage A (brief M-7).

## 13. Assumptions and open points

Each open assumption needs the owner's confirmation; none is written into a task yet. AS-1 and AS-4 were settled by the owner on 2026-12-13 and are kept for the record. AS-7 is not an assumption but an open design obligation, kept in this list so that it is not lost. AS-9 to AS-12 were added on 2026-12-14 by the cross-document review; they are points for the owner, set out with options below the table, and are not yet logged in `docs/open-questions.md`.

**What is still open, and what it blocks** (the main session's classification of 2026-12-14, checked against `docs/open-questions.md` Q-024 and Q-025; the two additions are marked):

| | Items | When each is closed |
|---|---|---|
| **Blocks implementation of the first slice** | AS-2 — the phone-check procedure of section 8.3 | Approved 2026-12-14 |
| | AS-8 — installing Docker Desktop and accepting its terms | The owner's own action, needed before anything can run. It does not block design or task planning |
| | AS-3 — the founder's machine is a Mac | Confirmed 2026-12-14 |
| | *Added by this review:* AS-9 (which file holds the test roles' passwords) and AS-10 (the reading of ADR-0013 rule 4) | Decided 2026-12-14 |
| | *Added by this review:* AS-11 (the clock in the first slice) | Before the first slice's task plan — it decides how acceptance criteria state times |
| **Deferred — does not affect the first slice** | AS-5, AS-6 | `docs/ai-design.md`, before A3 |
| | AS-7 and Q-025 item 3 — the hidden or frozen dashboard tab | Validated during implementation, in full at A4; a set-up checklist accompanies the first slice's alert check |
| | Q-025 item 8 — wording | Before Stage C is planned |
| | Q-022, Q-023 — voice | Outside Stage A |
| | Q-002 to Q-007 — legal | No first-slice order carries a name, a phone number or free text (AS-1) |
| | F-10 — a typed card number against NFR-030.2 | Before A3 |
| | AS-12 — one word between `docs/security.md` and `docs/api.md` | A clarification, at the security architect's next pass; this document already follows `docs/api.md` |

| ID | Assumption | Affects | If it is wrong |
|---|---|---|---|
| AS-1 | **Settled 2026-12-13, with the approval of the data model: option (a)** — first-slice orders carry neither name nor phone number; REQ-020 arrives in the next slice (`docs/open-questions.md`, Q-024). Kept as written for the record. Contact details in the first slice. "No free-text field of any kind" (requirements §10.7, opportunity 1) covers the diner's name — free text of 1 to 50 characters — but not the phone number, which BR-030 makes ten digits. Three options: **(a) neither** — first-slice orders are known by order number, and REQ-020 arrives whole with allergy handling; **(b) both** — the name, a free-text field, reaches the dashboard before the allergy flag exists, against the condition as written; **(c) the phone number only** — within the condition, but REQ-020 is split and the contact step is built twice. **Recommended, and what section 5 shows: (a)** — the thinnest slice, and the contact step is built once | Section 5 | Under (a), REQ-023.2, REQ-060.1 and REQ-060.2 are met only in part until the next slice. Under (b) or (c) the first slice gains a step; (b) also needs the owner to read the condition as not covering the name |
| AS-2 | **Approved by the owner, 2026-12-14, with this document.** The checks named as foundations-task confirmations remain obligations. The iPhone check (required — NFR-010.1; A-68 decided) keeps NFR-033 by what the Mac is configured to do, not by trusting the hotspot: a phone-check mode that listens on one address and answers one client, with the Mac's other networks off, the database never published beyond loopback, and a checklist run and recorded each time. Still assumptions, to be tested in the foundations task: that the iPhone can open a site served by the Mac over the USB link or its hotspot; whether devices on the hotspot can reach one another; that no unknown device is on the hotspot forging the phone's address | Section 8.3; NFR-033, NFR-010.1 | If the phone cannot reach the Mac over either link, the check needs another route and the owner's ruling — the home network is not proposed. If the address rule cannot be relied on, isolation during the check rests on the hotspot's password, which the owner has said not to assume |
| AS-3 | **Confirmed by the owner, 2026-12-14:** a Mac running macOS. The founder's machine is a Mac | ADR-0004 (which container product, and the commands of its checks); section 8.3 (the phone check) | Different products and commands; the design is unchanged |
| AS-4 | **Settled 2026-12-13.** The owner reads Python at least as comfortably as TypeScript. The owner: "Python is my preferred backend language and aligns with my existing experience and AI engineering objectives" | ADR-0003 | No longer open |
| AS-5 | **Deferred to `docs/ai-design.md` (A3); does not affect the first slice.** A read-back's figures are produced by the engine, not written by the model | Section 3; for `ai-architect` | REQ-050.2 becomes a rate to be tested, not a property of the design |
| AS-6 | **Deferred to `docs/ai-design.md` (A3); does not affect the first slice.** Confirmation in chat also passes a fixed, non-AI test of the diner's reply — defined by `ai-architect` as rejecting the hedges, questions and changes that BR-051 rules out, not as a short list of permitted replies, so that natural confirmations are not refused (E-2) | Section 3; for `ai-architect` | I-4 in conversation rests on the model's judgement |
| AS-7 | **Open design obligation — deferred: validated during implementation, in full at A4, with Q-025 item 3; a set-up checklist accompanies the first slice's alert check.** Reminders and the overdue mark must stay within their five-second tolerances (REQ-063, REQ-072) when the dashboard's tab is hidden: neither requirement is limited to a visible tab, and a hidden tab is still "Operational" (glossary). The difficulty: Chrome checks timers in a hidden page once a second and — when the page has been hidden for more than five minutes and silent for thirty seconds, among other conditions — once a minute. Unconfirmed, to be tested and not assumed: a reminder sounding every 30 seconds may itself keep the page out of the once-a-minute state | ADR-0010 (live updates); A4 | Not applicable — the design proposed in ADR-0010 is for the hidden tab, and that record names the check that must prove it, the *hidden-tab alert check*. Only if that proves costly is a clarification of "Operational" put to the owner, as a change to an approved requirement |
| AS-8 | **Open — the owner's own action (restated 2026-12-14: "Docker installation and acceptance of its terms remain my separate responsibility"); needed before anything can run.** The business is within Docker Desktop's free terms — fewer than 250 employees and less than $10 million in annual revenue — and the owner is willing to accept Docker's Subscription Service Agreement. Accepting it is the owner's own action | ADR-0004, revised | A container runtime with no vendor agreement (Colima), or PostgreSQL installed directly; each under an hour away (ESTIMATE) |
| — | **Settled 2026-12-13:** the brief's D-8 (one restaurant or many) was decided by the owner's acceptance of ADR-0007 (its option 2) | ADR-0007 | No longer open |
| AS-9 | **Decided by the owner, 2026-12-14:** the second (tools) file, loaded through a tests-only settings object; the server never loads an administrative, migration or test credential. Which local file holds the test roles' passwords. ADR-0013 rule 5 names two files and rule 7 gives the test server "the same three roles under test names", without saying where their passwords live. Section 8.3's table says only "the tests' own settings" | Sections 8.3 and 8.4; the foundations task; ST-13, ST-15 | If they were put in the application's file, the server's settings would hold a migrator-class credential, against ADR-0013 rule 5 |
| AS-10 | **Confirmed by the owner, 2026-12-14** — a clarification of ADR-0013, no new record; section 8.3 lists every process that may use `app_runtime`. The reading of ADR-0013 used in section 8.3: the terminal commands for the menu, settings and the clock — and the read-only integrity check, which the record does not name — connect as `app_runtime` from the application's file, although the role table says `app_runtime` is used by "The FastAPI process, and nothing else" | Sections 2 and 8.3; the foundations task; every founder command | If the table is meant literally, these commands need another role or must run inside the server — either is a departure from rule 4 and needs a superseding record |
| AS-11 | **Decided by the owner, 2026-12-14:** relative-time testing in the first slice; the settable clock stays in the widening (section 8.4). The clock in the first slice. The settable clock arrives with the A2 widening (`docs/data-model.md` section 1.1, row 26; section 9.6, point 7), so a first-slice test cannot fix a literal time such as RO-1's 6:00 pm | Sections 5 and 8.4; the first slice's acceptance criteria | Acceptance criteria written with literal times could not be automated in the first slice |
| AS-12 | **Resolved 2026-12-14:** `docs/security.md` aligned as a clarification. `docs/security.md` section 17, rule 3, against `docs/api.md` section 3, on how a database timeout is answered | Section 8.2; ST-14 | A reviewer holding ST-14 to the word "fault" could expect a 500 where the API contract says 503 |

**The four points for the owner, with options.** None is decided here.

- **AS-9 — where the test roles' passwords live.** (a) In the second, tools file, read by a tests-only settings object; the application's file stays exactly one credential. (b) In a third file for tests only. (c) Fixed, committed values, on the argument that the test server holds only throw-away data on a loopback port. *Recommended: (a)* — no new file, and the server's settings never see a migrator-class password. (c) is the simplest but sits badly with `docs/security.md` section 12 ("generated, not chosen") and with ST-15, and would need the security architect's view; (b) adds a file for no gain. Changing later is an afternoon.
- **AS-10 — the reading of ADR-0013.** The role table: `app_runtime` is used by "The FastAPI process, and nothing else". Rule 4: "Menu and settings commands and the clock run as `app_runtime`." (a) Read the table as "no other *program*" — the terminal commands are the same application's code in another process — and confirm that the integrity check, which only reads, runs the same way. (b) Hold the table literally, which contradicts rule 4 and would need a new record. *Recommended: (a)*, confirmed by the owner in words that can be recorded; no change to the accepted record is then needed. It is also what makes the role's timeouts apply to those commands (ADR-0013 rule 8).
- **AS-11 — the clock in the first slice.** (a) First-slice tests state times relative to the engine's clock: "the estimated pickup is the confirmation time plus the preparation estimate", "the confirmed pickup is the acceptance time plus the minutes staff chose", with the instant taken from what the engine returns. The first slice's acceptance criteria are written that way and RO-1's literal 6:00 pm, 6:20 pm and 6:25 pm are shown from the widening on. (b) Move the clock setting — the `product_settings` table and its founder command — into the first slice, so RO-1 is asserted literally from the first order. *Recommended: (a)* — it changes no approved document, and every first-slice rule about time is a difference between two instants. (b) is a scope change to the approved data model's slice plan (ESTIMATE: one small table, one founder command, their tests — a few hours) and is the owner's to make; what it buys is RO-1 literally, one slice earlier. Under either, no test reads the wall clock as an expected value.
- **AS-12 — "fault" or "unavailable" for a timeout.** `docs/security.md` section 17, rule 3: "A timeout is answered as a fault (section 8, item 5) and logged with the command's name and the error code"; ST-14: "ends in a fault". `docs/api.md` section 3: "The database cannot be reached; a database timeout | 503 | A problem", with the code `unavailable`, where `fault` is the 500. Both are satisfied if "fault" in `docs/security.md` means "a problem of the fault shape", which is how section 8.2 reads it. (a) `security-architect` clarifies the two sentences at the next pass — a clarification, not a change of meaning. (b) Leave it, with section 8.2's reading on record. *Recommended: (a)*. Neither document is edited by this one.

Source for AS-7: Chrome for Developers, on timer throttling from Chrome 88 — <https://developer.chrome.com/blog/timer-throttling-in-chrome-88> (checked 2026-12-13). Sources for AS-2: section 8.3. Source for AS-8: ADR-0004.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft: Stage A architecture at a high level, the first end-to-end slice, the map of the ten design topics, and the decision map. Accompanies proposed ADR-0002 to ADR-0006. | — |
| 2026-12-13 | Corrections after independent verification, still Draft. The engine is stated as the only code that reads or writes the database, with conversation and cost records stored through it (sections 2, 4, 9). AS-7 restated as a design obligation and AS-1 as three options; the iPhone check recorded as required (A-68 decided) and confined to one network interface (section 8.3). The first-slice sequence diagram redrawn so that replies pass through the adapters and pushed changes through live updates; BR-020's display rule and REQ-021.5 brought into the first slice. Smaller corrections to citations and wording in sections 1, 2, 3, 10 and 12. | — |
| 2026-12-13 | The owner's decisions of 2026-12-13 recorded, still Draft: ADR-0002, ADR-0003, ADR-0005 and ADR-0006 accepted; ADR-0004 returned and revised to run PostgreSQL 18 through Docker Compose, the database only (sections 1, 7, 11, 12). Section 8.3: how NFR-033 is enforced and verified during the iPhone check — controls, a comparison of the ways the phone reaches the Mac, and a checklist; AS-2 reworded and kept open. Section 8.5: the two database servers, creating a database, testing migrations, an evaluation of the development tools and a compatibility table, with two items flagged. Section 12: the Group 3 records named, the Group 5 "Docker" entry reworded as containerising the application, and a table of the owner's directions with where each is addressed. Section 13: AS-4 settled; AS-3 widened; AS-8 added. | — |
| 2026-12-13 | Corrections after independent verification, and the Group 3 records brought in, still Draft. Statements that deferred to "Group 3" now point to ADR-0007 to ADR-0011 as proposed, without restating them (sections 2, 5, 7, 8.1, 8.2, 8.3, 8.5, 9, 12, 13); section 12 gives the order in which they are decided and corrects who drafted ADR-0007 and ADR-0008. Section 8.3: the phone-check mode set beside its simpler alternative; diner pages only on the phone link (NFR-033.3) and a `Host` check added; the database-port evidence moved from the iPhone to checks on the Mac. | — |
| 2026-12-13 | The owner's acceptance of ADR-0004 (revised) and ADR-0007 to ADR-0011 recorded, still Draft: "as proposed in" now reads "as decided in" for those records; the first-slice diagram shows the once-a-second tick of ADR-0010 instead of an in-process announcement; the five-second tolerance in a hidden tab is marked as to be validated. Sections 2 and 7 may still carry "Proposed" wording in places; they are brought into line when the document is completed in pass 2. | — |
| 2026-12-13 | Sections 8.2 and 8.3 point to the approved `docs/security.md` and to ADR-0013 (three database roles; two credential files). No other change. | — |
| 2026-12-14 | Cross-document review against the approved data model, security design, API contract and UI design, and ADR-0012 and ADR-0013, after boundary reviews by `database-architect` and `security-architect`; still Draft; section numbers and identifiers unchanged. Section 2: founder commands drawn as separate terminal processes; the engine-to-live-updates arrow reversed; the engine as a library handed its connection setting; the boundary of `docs/api.md` section 10; ownership decided by the engine inside its transaction; one request pipeline. Section 5: the second tick; the screens' addresses; no connection indicator in the first slice. Section 8.1: transaction ownership as six rules; lock strengths, the counter, the trigger and the founder deletions by reference. Section 8.2: the engine's fault type, the outermost boundary, 500 against 503, "when no outcome arrives", where the timeouts are set. Section 8.3: two run modes failing closed and what binds what; the process-to-role map; the cookie; the phone link as an allow-list decided by the accepting address. Section 8.4: the clock without a test double; what the concurrency and security tests need from the architecture; the on-device checks. Section 8.5: four set-up steps; reset and test clean-up separated; the destructive-operation guard; the import contract made exact; pinned dependencies. Section 8.6: the log rules. Sections 7, 9, 11, 12: statuses brought up to date; ADR-0012 and ADR-0013 listed. Section 13: what is open and what it blocks; AS-1 and D-8 recorded as settled; AS-9 to AS-12 added for the owner. | — |
| 2026-12-14 | **Approved**, with the owner's clarifications: AS-9 (test credentials in the tools file; the server loads no administrative, migration or test credential), AS-10 (the complete list of processes that use `app_runtime`; its grants are not widened for administrative work), AS-11 (relative-time tests; PostgreSQL clock semantics stated in section 8.4), AS-12 (security wording aligned; engine faults kept distinct from HTTP replies, section 8.2). AS-2, the phone-check procedure, approved; AS-3 confirmed. Every implementation-time verification obligation stands. | Product owner, 2026-12-14 |
| 2026-12-14 | Section 12, Group 5: the infrastructure-as-code row points to ADR-0014, accepted by the owner. No other change. | Product owner, 2026-12-14 |
