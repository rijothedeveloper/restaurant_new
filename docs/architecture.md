# Architecture — Stage A

| | |
|---|---|
| **Status** | Draft |
| **Owner** | software-architect |
| **Approved by / on** | — |
| **Last changed** | 2026-12-13 |

How Stage A of the approved [requirements](requirements.md) is to be built: the parts of the system, what each owns, how an order travels through them, and which decisions are still to be taken. It covers the whole of Stage A at a high level and the first end-to-end slice in more detail, as the owner directed on 2026-12-13 (discovery-notes §2).

**How to read it.**

- **Nothing here is a final technology decision.** Where a statement rests on a proposed decision record it says "as proposed in ADR-00NN"; if the owner decides otherwise, that part changes. Only an `Accepted` ADR decides.
- **This is the first pass.** It comes with the proposed ADRs of review groups 1 and 2 (section 12). API contracts, table designs and the AI design are written after those are accepted (section 11).
- **`ASSUMPTION`** marks something assumed in order to proceed; all are collected in section 13 for the owner.
- **Words.** As in the requirements: *diner*, *assistant*, *ordering rules*, *interface* (the brief's and the owner's "channel"). The **ordering engine** is the code that implements the ordering rules. An **adapter** connects one interface to the engine.

## 1. System context

```mermaid
flowchart TB
    diner["Diner — browser<br/>cart view and chat"]
    staff["Staff — browser<br/>dashboard"]
    founder["Founder — terminal<br/>menu, settings, test conditions, evaluation"]
    subgraph own["The founder's own equipment (NFR-033)"]
        app["The application — one process<br/>includes the simulated AI provider (REQ-085)"]
        db[("PostgreSQL<br/>one database")]
    end
    ai["Real AI service — external, paid<br/>only after the owner's separate authorisation"]
    diner --> app
    staff --> app
    founder --> app
    app --> db
    app -. "outbound only" .-> ai
```

Stage A is one application and one database on the founder's machine, as proposed in ADR-0002, ADR-0004 and ADR-0006. The only thing outside is the AI service, and until the owner authorises a paid service even that is replaced by the simulated provider (REQ-085). Deliberately absent, because no Stage A requirement admits them: a payment provider (REQ-030), any message, email or telephone channel (NFR-021), a point-of-sale system, sign-in of any kind (NFR-033), and hosting.

## 2. Components and their boundaries

```mermaid
flowchart TB
    subgraph browser["Browser"]
        ui_d["Diner site and chat panel"]
        ui_s["Staff dashboard"]
    end
    subgraph app["The application — one process"]
        web["Diner web adapter"]
        conv["Conversation adapter"]
        port{{"AI provider port"}}
        real["Real provider"]
        simp["Simulated provider"]
        sa["Staff adapter"]
        cmd["Founder commands"]
        live["Live updates"]
        eng["ORDERING ENGINE<br/>menu · validation · prices and tax · cart · hours and pickup<br/>review snapshot · order creation · statuses · clock · integrity records"]
    end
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
    eng -. "after a change is saved" .-> live
    live -.-> ui_d
    live -.-> ui_s
```

**The one dependency rule** (as proposed in ADR-0002): adapters call the engine; the engine calls no adapter; and the engine is the only code that reads or writes the database, so no adapter can read or write ordering data except by an engine command. Records that are not ordering data — a conversation's messages, its handovers and outcome, its AI usage and cost — are composed by the conversation adapter and stored through engine commands; the engine keeps them as given. (The same statement is rule 2 of ADR-0002 and rule 1 of ADR-0005.) It is checked by an import rule in the lint check, not left to habit.

| Component | Owns | Must never | Driven by |
|---|---|---|---|
| **Browser screens** | Presentation and accessibility; on the dashboard, sound, the connection indicator, and acting at the moments BR-045 sets — alert, reminders, overdue mark — counted from the submission time and the clock the engine supplies; on tracking, showing BR-049's five-minute notice when it falls due (how each stays on time is settled in Group 3 — AS-7) | Calculate a price, tax or total; decide whether something is valid, eligible or in which status; hold the only copy of a cart | REQ-002, REQ-013, REQ-034, REQ-062…REQ-066, REQ-072; BR-045 and BR-049, as to acting at the moment; NFR-010, NFR-015 |
| **Diner web adapter** | Turning browser requests into engine commands; knowing which cart belongs to this browser | Contain a business rule; reach the database | REQ-002…REQ-036, NFR-011 |
| **Conversation adapter** | The conversation itself: fixed texts, message limits, the exchange with the AI provider, carrying out what it proposes *through the engine*, handover, the unavailable behaviour, the spending ceiling, and deciding what is recorded about a conversation and its cost — records it composes and hands to the engine to store | Reach the database; change a cart or create an order except by an engine command; write or reword allergy text; state an amount it worked out itself | REQ-040…REQ-056, REQ-082, REQ-083, NFR-023, NFR-030.2 |
| **AI provider port** — real, simulated | Turning a conversation into words to say and commands proposed; reporting usage | Reach the engine or the database at all | REQ-053, REQ-085 |
| **Staff adapter** | The queue and order views; passing staff actions to the engine | Change an order's contents; decide whether a status change is allowed | REQ-060…REQ-074 |
| **Ordering engine** | Everything the brief lists as authoritative: menu, availability, option validation, line prices, tax, totals, the cart and its allergy statements, hours and pickup eligibility, the review a diner confirms, order creation, status changes and their history, the clock, the integrity records and check. Also the storing of every record the product keeps: it is the only code that reads or writes the database, and it keeps as given the conversation, handover, outcome and AI-usage records the conversation adapter hands it | Call the AI provider; import the web framework; treat one interface differently from another beyond recording it (BR-033); let any change skip validation | BR-001…BR-044, BR-046…BR-048, BR-055; of BR-045 and BR-049, only the facts their timings are counted from — the timing values, each order's submission time and the clock; REQ-013, REQ-024…REQ-026, REQ-054, REQ-081; NFR-012, NFR-030, NFR-031.2 |
| **Live updates** | Telling open browsers that a cart, an order or the queue has changed | Be the record of anything: a browser that missed a message asks the engine again and gets the truth (REQ-066) | NFR-001, NFR-003, REQ-016.1 — mechanism decided in Group 3 |
| **Founder commands** | Loading and changing the menu and settings, producing test conditions, reset, the evaluation run, the integrity check and reports — from a terminal, with no screen (A-44) | Offer any entry point from a browser | REQ-005, REQ-080, REQ-081, NFR-022, NFR-031 |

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

Every request, from any interface, takes the same path: **browser → adapter → one engine command → one database transaction → reply**; and, once the change is saved, **live updates → every open view concerned**. The adapter translates and never decides. If the engine refuses, nothing is saved and the reason travels back.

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
| Opening hours, the ordering window and the founder's settable clock (REQ-022, REQ-002.3, REQ-024.3; the rest of BR-020 — its rules for opening, closing and the cutoff; BR-021, BR-023, BR-028) | Widening, within A2 |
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
    E--)L: an order was created
    L--)T: the dashboard shows the order in the queue and sounds the alert, within 5 seconds
    Note over L,T: how this reaches the browser, and whether it carries the order or prompts the dashboard to ask for it, is decided in Group 3
    T->>S: accept, 20 minutes (at 6:05 pm)
    S->>E: accept
    E->>DB: Submitted to Accepted only if still Submitted, confirmed pickup 6:25 pm, record it
    E-->>S: accepted
    S-->>T: the order shows as accepted
    E--)L: the order's status changed
    L--)D: tracking shows accepted, "pickup confirmed for 6:25 pm", within 5 seconds
    T->>S: mark ready, then collected
    S->>E: each change, one step at a time
```

Replies travel back through the adapter that made the request; the engine calls no adapter and only announces a saved change, which live updates carries to the open screens (section 2). Had the Garlic Naan changed to $4.25 between steps 15 and 16 — after the review was shown, before the diner confirmed — step 20 would find the difference, step 21 would not happen, and the diner would be shown the change and a total of $31.83 to confirm again (REQ-024.1).

**Integrity that must be in the slice from the first order** — none of it is added afterwards:

| Rule | What the slice does | Delivered with it |
|---|---|---|
| Confirm what was shown (REQ-024; I-1, I-2) | The confirmation names the review that was presented; inside the transaction the engine rebuilds it from the current menu and compares | Tests that change a price, availability and the cart between review and confirm |
| One confirmation, one order (REQ-025; I-3) | At most one order per cart, enforced by the database; a repeat finds the existing order | Tests with repeated, simultaneous and interrupted confirmations |
| No order without confirmation (REQ-026; I-4) | Only the confirm command creates an order, and only for a stored review | Tests that never confirm; a check that nothing else can create one |
| No loss or duplication on interruption (NFR-012) | Creating the order and closing the cart are one transaction | A test that stops the product between confirmation and reply |
| Verifiable afterwards (REQ-081, NFR-030.1) | The presented review, the confirmation and every status change are stored | The integrity check as a founder command, expected count zero |

The detailed API contracts and table designs for this slice are **not** in this pass. They are written in `docs/api.md` and `docs/data-model.md` once the ADRs of groups 1 and 2 are accepted, together with the Group 3 decisions they depend on.

## 6. Stage A, milestone by milestone

| Milestone | What the architecture adds |
|---|---|
| A0 | The skeleton of the one application, the database, and the automated quality checks |
| A1 | The engine's menu, validation, pricing and cart; the diner web adapter and its screens; founder commands for the menu, prices, availability and tax rate |
| A2 | Review, confirmation and order creation; the staff adapter and dashboard; live updates; the integrity check; opening hours and the settable clock; allergy handling end to end |
| A3 | The conversation adapter; the AI provider port with the simulated provider first and a real one after authorisation; the evaluation run; cost records |
| A4 | In the browser: reminders, overdue, connection state, reconnection. In the engine: cancellation, scheduled pickup. Across both: simultaneous cart changes, the five-minute notice |
| A5 | No new component: the evaluation at full size and the rehearsal |

## 7. Technology stack, as proposed

| Concern | Proposed | Decision record | If the owner decides otherwise |
|---|---|---|---|
| Shape of the system | One application, one ordering engine, adapters | ADR-0002 | Sections 1 to 4 are redrawn |
| Backend | Python 3.14, FastAPI, Pydantic 2 | ADR-0003 | ADR-0005 and ADR-0006 are redrafted |
| Database | PostgreSQL 18, installed on the founder's machine | ADR-0004 | ADR-0005 and the concurrency design change |
| Data access and migrations | Native SQL through asyncpg; plain-SQL migrations applied by dbmate | ADR-0005 | The data-access rules of section 8.1 are restated |
| Screens | React and TypeScript, built with Vite, served by the backend | ADR-0006 | Section 2's "Browser" box and the checks change |
| Everything else | Not yet proposed | Section 12 | — |

## 8. Cross-cutting design — outlines

Each of these is one of the owner's ten design topics that belongs to this document. They are outlines now and are completed in the next pass (section 11).

### 8.1 Order integrity and concurrency

- One engine command is one database transaction: all of it is saved or none of it (NFR-012).
- A confirmation refers to a stored review. Inside the transaction the engine locks the cart, rebuilds the review from the menu, settings and clock as they now are, and compares. Any difference: no order, the new review, and what changed (REQ-024).
- At most one order per cart is a rule the database enforces, so a repeated, retried or simultaneous confirmation finds the order that exists (REQ-025).
- A status change states the status it expects to leave; if the order has already moved on, nothing changes (BR-040).
- Changes to one cart take turns; the last change to the same line wins, and every open view is told (REQ-016).
- Deferred to the Group 3 decision: how "what was shown" is identified, and the exact locking.

### 8.2 Error handling and recovery

- Three outcomes are kept distinct for the browser: **refused by the ordering rules** — expected, with a reason the diner can act on ("a spice level is required", REQ-003.1); **no longer what you were shown** — the new review (REQ-024); and **a fault** — a plain message, with nothing half-done.
- Recovery after a restart needs no special machinery: everything that matters is in PostgreSQL, and each screen asks the engine for the current cart, order or queue when it loads (NFR-011, NFR-012, REQ-066.4).
- An AI failure is confined to the conversation adapter by a time limit (REQ-053). A lost dashboard connection is shown by the browser, and on return the dashboard asks for everything outstanding and does not rely on replayed messages (REQ-065, REQ-066).
- Deferred: the error format and codes (`docs/api.md`); time limits for the AI service (`docs/ai-design.md`).

### 8.3 Security and data handling

- **Isolation in place of sign-in (NFR-033).** The application and PostgreSQL accept connections from the same machine only (the *loopback* address). There is no tunnel, no hosting and no public name. No accounts exist, and this is not the staff authentication that external deployment requires.
- **The iPhone check (NFR-010.1).** The check is required: the owner decided A-68 on 2026-12-13, and the diner site is still also checked in Safari on an iPhone. An iPhone cannot reach a loopback address, so what is open is only *how the phone reaches the site*. `ASSUMPTION` AS-2: for that check, and for trial participants using the founder's phone, the application is started deliberately in a mode that also listens on the address of one network interface — the one joined to a network on which only the founder's own devices are present, for example the iPhone's personal hotspot — and is returned to loopback afterwards. It never listens on all interfaces: a Mac that is also on Wi-Fi or Ethernet would then expose the site there, against NFR-033. To be confirmed in the foundations task, not assumed: that an iPhone can in fact open a site served by a Mac joined to that iPhone's own hotspot. Two consequences: on a shared home network other people's devices could reach it while that mode is on — NFR-033.1 tests only networks "the founder does not control", but the requirement itself says "not … reachable by anyone else"; and the phone reaches the site over plain HTTP, where browsers withhold certain features, so the diner site must not depend on them.
- **No real data (NFR-020, NFR-021).** The demonstration notice is part of every page; nothing in the system can send a message.
- **Untrusted text.** Everything a diner types is passed to the database as a parameter and shown as text, never as markup. For the model it is data, not instructions; the defences are `docs/ai-design.md`'s, and the engine boundary is the backstop — whatever the model is talked into, no request exists that changes a price or creates an unconfirmed order (REQ-046.2).
- **Secrets.** The AI service key, once authorised, lives in an environment file outside Git.
- Deferred: what is sent to the AI provider and its terms (Group 4); retention and deletion (`docs/data-model.md`, NFR-022); one restaurant or many (Group 3, brief D-8).

### 8.4 Testing and evaluation

- Most acceptance criteria are statements about the rules, so most tests address the engine directly, with a fixed clock and a real PostgreSQL: fast, repeatable, no browser, no AI. RO-1 to RO-3 to the cent come first.
- Integrity tests (EVAL-030) are written with the behaviour they protect: against the engine, including simultaneous confirmations; then through the web adapter; later through the conversation adapter on the simulated provider (REQ-085.3).
- Browser logic with requirements of its own — the dashboard's alert timing — has unit tests with a controllable clock. A small number of whole-journey browser tests cover J-1 and J-4 and run the automated accessibility check (NFR-015.4).
- The evaluation run (REQ-080) is a founder command; its design is `docs/ai-design.md`'s.
- All five of the workflow's automated checks apply to the proposed stack — unit tests, integration tests, linting, type checking (for both languages) and migration validation. None is recorded as not applicable.

### 8.5 Local development and future deployment

- Stage A is local only: one command starts the application against the local database; the screens are built into files the application serves (ADR-0006). There are two databases on the one local server — development and test — and no other environment.
- Future deployment is not designed now. Three habits keep it open at no cost: configuration through environment variables; no state in local files — everything in PostgreSQL; and no dependence on there being only one machine, beyond the live-update mechanism, whose limit will be stated in its ADR.

### 8.6 Observability

Stage A needs to see what happened, not to be monitored: readable logs with one identifier per request, and the business records of NFR-030, which are data in PostgreSQL and not logs. Response times (NFR-001, NFR-003 to NFR-005) are measured by tests and by the evaluation run. No telemetry pipeline is proposed — on one laptop there is nothing to send it to (section 12, Group 5).

## 9. Non-functional requirements — where each is met

| Requirement | How the architecture meets it |
|---|---|
| NFR-001, NFR-003 — five seconds to staff and to the diner | The engine announces a saved change inside the same process; live updates carry it to open screens (mechanism: Group 3) |
| NFR-004 — assistant response time | The chat shows "working" as soon as a message is sent; the rest is the AI service's time, measured before it is optimised |
| NFR-005, NFR-006 — responsiveness and prototype load | One process and a local database, with no cache: the menu is read when asked for, which also meets REQ-005's sixty seconds |
| NFR-010, NFR-015 — browsers and accessibility basics | Screens laid out for 360 pixels and for a 1024 × 768 dashboard window; accessibility checked automatically from the first screen |
| NFR-011 — the cart survives | The cart is kept by the engine in PostgreSQL, never only in the browser; how a browser is tied to its cart is to be proposed in Group 3 |
| NFR-012 — nothing lost or duplicated | Section 8.1 |
| NFR-020, NFR-021 — a demonstration, with no outbound messages | Section 8.3; the system context has no outbound channel |
| NFR-022 — test data kept and removable | Reset and deletion are founder commands; the rules are `docs/data-model.md`'s |
| NFR-023 — bounded AI spend | The conversation adapter asks the engine for the day's recorded cost before starting a conversation |
| NFR-030 — records | Written by the engine in the same transaction as the event they describe |
| NFR-031 — test conditions on demand | Founder commands; the clock is a single engine function, so a chosen time governs every rule in both interfaces |
| NFR-032 — later capabilities | Section 10 |
| NFR-033 — isolated demonstration | Section 8.3 |

## 10. Later capabilities left possible (NFR-032)

Nothing is built, configured or paid for on account of any of these.

- **Availability of an individual modifier option.** Whether a selection can be ordered is decided in one place in the engine. Later, an availability value would be added to options and one more check to that place; carts, orders, both interfaces and the dashboard would not be redone. (A request to `database-architect`: options are records of their own.)
- **Ordering and tracking by SMS, WhatsApp and voice.** Each would be a new adapter that ties the channel's own identity to a cart and calls the same engine commands. The engine identifies a cart by its own identifier, never by a browser cookie, and records the interface as a value on the order (BR-033); tracking is an engine query any adapter can present. The engine, the data and the dashboard would not be redone.
- **Staff authentication.** Every staff action enters through the staff adapter, and the engine already records who caused each change (NFR-030.1). Later, a check would be placed on that one adapter — and on live updates and any other entry point through which staff data is reached — and a staff identity would replace the fixed value "staff"; the engine's rules and the order history would not be redone.

## 11. The ten design topics — where each lives and when it is written

The project's four planned documents carry all ten; no new document is proposed.

| # | Owner's topic | Lives in | Written by | When |
|---|---|---|---|---|
| 1 | System architecture | This document, sections 1, 4, 6, 7 | software-architect | This pass |
| 2 | Component responsibilities and boundaries | This document, sections 2, 3 | software-architect | This pass |
| 3 | Data model and state machines | `docs/data-model.md`. The lifecycles themselves are already fixed by requirements §2 | database-architect | Pass 2 — after groups 1 and 2 are accepted, with Group 3 |
| 4 | API contracts | `docs/api.md` — the first slice's operations first | software-architect | Pass 2 |
| 5 | AI conversation and tool-calling design | `docs/ai-design.md`, within the boundary of section 3 | ai-architect | With Group 4 — can be reviewed while A1 and A2 are built |
| 6 | Order integrity and concurrency design | This document, section 8.1; its constraints and locks in `docs/data-model.md` | software-architect, database-architect | Pass 2, with the Group 3 decision |
| 7 | Error handling and recovery | This document, section 8.2; the error format in `docs/api.md` | software-architect | Pass 2 |
| 8 | Security and data-handling design | This document, section 8.3; sensitive data and retention in `docs/data-model.md`; what reaches the AI provider in `docs/ai-design.md` | all three | Pass 2; the AI part with Group 4 |
| 9 | Testing and evaluation strategy | This document, section 8.4; the evaluation in `docs/ai-design.md` | software-architect, ai-architect | Pass 2; evaluation with Group 4 |
| 10 | Local development and future deployment | This document, section 8.5 | software-architect | Pass 2 for local; deployment not in Stage A |

**Order of work.** Pass 1 (this): architecture draft and the ADRs of groups 1 and 2. Then the owner decides Group 1, then Group 2. Pass 2: the Group 3 ADRs, `docs/data-model.md` and `docs/api.md` for the first slice, and sections 8.1 to 8.5 completed. Pass 3: the task plans for the foundations slice and the first slice. Group 4 and `docs/ai-design.md` proceed alongside from pass 2 and are needed before A3.

## 12. Decision map

Every decision Stage A needs under the workflow's ADR triggers, in dependency order, in review groups of at most five.

**Group 1 — the shape of the system** (proposed in this pass)

| Decision | Drafted by | State |
|---|---|---|
| How the code is divided, and how many programs run | software-architect | ADR-0002, Proposed |

**Group 2 — the core stack** (proposed in this pass; each depends on Group 1)

| Decision | Drafted by | State |
|---|---|---|
| Backend language and web framework | software-architect | ADR-0003, Proposed |
| Primary database, and where it runs in Stage A | software-architect; database-architect to confirm | ADR-0004, Proposed |
| How the application reads and writes the database, and how its structure changes | software-architect; database-architect to confirm | ADR-0005, Proposed |
| The screens, and whether they add a running program | software-architect | ADR-0006, Proposed |

**Group 3 — data ownership, identity and integrity** (to be drafted when groups 1 and 2 are accepted; needed before `docs/data-model.md` and `docs/api.md`)

| Decision | Drafted by | State |
|---|---|---|
| One restaurant or many: who owns which data. This is the brief's D-8, due "before the Stage A architecture is approved" | database-architect, with software-architect | To be drafted |
| How a browser is tied to its cart and its orders with no accounts (A-20), without closing off other channels | software-architect | To be drafted |
| How confirm-what-was-shown, exactly-once creation and simultaneous cart changes are guaranteed | software-architect, with database-architect | To be drafted |
| How changes reach open screens: a held-open connection or frequent asking — and how reminders and the overdue mark stay within their tolerances when the dashboard's tab is hidden, which the design must achieve (AS-7) | software-architect | To be drafted |
| The style of the API, its error format and its versioning | software-architect | To be drafted; short |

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
| Packaging for deployment | Docker | The application runs directly on the founder's machine; ADR-0004 sets a container beside the direct install for the database only |
| Infrastructure as code | Terraform | There is no infrastructure to describe |
| Telemetry and monitoring | OpenTelemetry | One process on one laptop; section 8.6 |

**Candidates with no decision in Stage A.** *Rust:* no part of Stage A is limited by processor speed (ADR-0003, Option E). *Telnyx and the voice services:* Stage B and the separate voice feasibility plan (D-19); no Stage A component.

**Needing no ADR** — choices inside the chosen stack, recorded in the foundations task and in `AGENTS.md`: the dependency managers, test runners, linters, type checkers and screen-building libraries. Continuous integration on GitHub Actions begins when the owner authorises a remote repository (workflow); until then the checks run locally.

## 13. Assumptions and open points

Each assumption needs the owner's confirmation; none is written into a contract or a task yet. AS-7 is not an assumption but an open design obligation, kept in this list so that it is not lost.

| ID | Assumption | Affects | If it is wrong |
|---|---|---|---|
| AS-1 | Contact details in the first slice. "No free-text field of any kind" (requirements §10.7, opportunity 1) covers the diner's name — free text of 1 to 50 characters — but not the phone number, which BR-030 makes ten digits. Three options: **(a) neither** — first-slice orders are known by order number, and REQ-020 arrives whole with allergy handling; **(b) both** — the name, a free-text field, reaches the dashboard before the allergy flag exists, against the condition as written; **(c) the phone number only** — within the condition, but REQ-020 is split and the contact step is built twice. **Recommended, and what section 5 shows: (a)** — the thinnest slice, and the contact step is built once | Section 5 | Under (a), REQ-023.2, REQ-060.1 and REQ-060.2 are met only in part until the next slice. Under (b) or (c) the first slice gains a step; (b) also needs the owner to read the condition as not covering the name |
| AS-2 | The iPhone check (required — NFR-010.1; A-68 decided) is made on a network with only the founder's devices on it (for example the phone's own hotspot), in a mode switched on for the purpose that listens on that one network interface's address and never on all of them. Still to be confirmed in the foundations task: that an iPhone can reach a Mac joined to its own hotspot | Section 8.3; NFR-033, NFR-010.1 | Either the phone reaches the site another way, or NFR-033's "not reachable by anyone else" needs the owner's ruling for a shared home network |
| AS-3 | The founder's machine is a Mac | ADR-0004 (install method only) | A different install command; nothing else |
| AS-4 | The owner reads Python at least as comfortably as TypeScript | ADR-0003 | Option B of ADR-0003 becomes the better choice, and ADR-0005 and ADR-0006 are redrafted |
| AS-5 | A read-back's figures are produced by the engine, not written by the model | Section 3; for `ai-architect` | REQ-050.2 becomes a rate to be tested, not a property of the design |
| AS-6 | Confirmation in chat also passes a fixed, non-AI test of the diner's reply — defined by `ai-architect` as rejecting the hedges, questions and changes that BR-051 rules out, not as a short list of permitted replies, so that natural confirmations are not refused (E-2) | Section 3; for `ai-architect` | I-4 in conversation rests on the model's judgement |
| AS-7 | **Open design obligation.** Reminders and the overdue mark must stay within their five-second tolerances (REQ-063, REQ-072) when the dashboard's tab is hidden: neither requirement is limited to a visible tab, and a hidden tab is still "Operational" (glossary). The difficulty: Chrome checks timers in a hidden page once a second and — when the page has been hidden for more than five minutes and silent for thirty seconds, among other conditions — once a minute. Unconfirmed, to be tested and not assumed: a reminder sounding every 30 seconds may itself keep the page out of the once-a-minute state | Group 3 (live updates); A4 | Not applicable — Group 3 designs for the hidden tab. Only if that proves costly is a clarification of "Operational" put to the owner, as a change to an approved requirement |
| — | The brief's D-8 (one restaurant or many) is undecided. Nothing in this pass depends on it; `docs/data-model.md` does | Group 3 | — |

Source for AS-7: Chrome for Developers, on timer throttling from Chrome 88 — <https://developer.chrome.com/blog/timer-throttling-in-chrome-88> (checked 2026-12-13). Source for AS-2: MDN, "Secure contexts" — <https://developer.mozilla.org/en-US/docs/Web/Security/Secure_Contexts> (checked 2026-12-13).

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft: Stage A architecture at a high level, the first end-to-end slice, the map of the ten design topics, and the decision map. Accompanies proposed ADR-0002 to ADR-0006. | — |
| 2026-12-13 | Corrections after independent verification, still Draft. The engine is stated as the only code that reads or writes the database, with conversation and cost records stored through it (sections 2, 4, 9). AS-7 restated as a design obligation and AS-1 as three options; the iPhone check recorded as required (A-68 decided) and confined to one network interface (section 8.3). The first-slice sequence diagram redrawn so that replies pass through the adapters and pushed changes through live updates; BR-020's display rule and REQ-021.5 brought into the first slice. Smaller corrections to citations and wording in sections 1, 2, 3, 10 and 12. | — |
