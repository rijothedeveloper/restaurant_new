# Native POS — plan for Stage E

| | |
|---|---|
| **Status** | Draft |
| **Owner** | Claude (main session) |
| **Approved by / on** | — |
| **Last changed** | 2026-12-18 |

The plan the owner asked for on 2026-12-18: how the product could grow from a pickup-ordering platform into a restaurant management platform with its own point of sale, and what that means for the work in hand ([discovery-notes.md](discovery-notes.md) §2). It is written under two decisions the owner made that day: the POS is planned now as **Stage E**, after Stage C, and built only when customer evidence supports it (Q-033); and it is planned in this one document, at planning depth (Q-034). The owner's payment-processor decisions of the same day — Square and Helcim — are in section 9. The owner's review of this plan and final clarifications, also of that day, are in sections 19.5 and 19.6. Section 15 is broken into task-sized entries in [pos-implementation-backlog.md](pos-implementation-backlog.md), also a Draft.

**This plan authorises nothing.** It adds no requirement, task, code, purchase, account or supplier, and changes no approved document. Section 19 lists the changes to approved documents it *proposes*; none is in force until the owner approves it. When a sub-phase is taken up, its requirements, specifications, decision records and tasks are written in the workflow's order, and they — not this plan — say what is built.

**How to read it.** Everything is a RECOMMENDATION (R) by the main session unless labelled. **OC** = owner-confirmed. **A** = assumption, not tested. **ESTIMATE** = engineering judgement, not measured. Facts from outside the repository were looked up on 2026-12-18 and carry a tag: **[F-n]** = the page was opened and read; **[SNIPPET]** = seen in a search summary, the page itself not opened — a lead to confirm, not a fact; **[NOT VERIFIED]** = from general knowledge, not looked up. Sources are in section 20. Nothing here is legal advice.

| Term | Meaning |
|---|---|
| POS, till, register | The system staff ring sales into. A *register* is one till position: a screen, usually with a cash drawer |
| Check | The bill: what a customer owes and pays. One check can hold several orders |
| Tender | One way of paying part or all of a check: cash, a card on the terminal, an online payment |
| Drawer session | One cash drawer from the moment it is opened with a counted float to the moment it is counted and closed |
| KDS | Kitchen display system: screens in the kitchen that show what to cook |
| Semi-integrated terminal | A card reader that takes the card and talks to the payment company by itself. The POS sends it only an amount and receives only a result, so card numbers never reach the POS |
| PCI DSS | The card industry's security standard. *Scope* is how much of a system it applies to |
| Idempotency key | A unique label sent with a command so that sending the command twice has the effect of sending it once |
| Store hub | A small computer inside the restaurant that runs the product, so the restaurant can work without the internet |
| Processor, provider | The company that moves card money for the restaurant: here Square or Helcim |
| Interchange-plus | Card pricing that passes on the card networks' own cost and adds a fixed margin, instead of one flat rate |
| OAuth | The standard way a business signs in to a provider and grants another product limited access, without sharing a password |
| Webhook, notification | A message a provider sends to the product when something changes |
| Origin | One database that creates records: the cloud, or one store hub installation |
| Split-brain | Two places each believing it is the one allowed to write the same records |
| Epoch | A number that rises each time the right to write changes hands. The higher number wins |
| Fencing | Making sure a place that has lost the right to write cannot go on writing |
| Bridge | A small program in the restaurant that passes messages between the server and a device |

## 1. The plan in one page

1. **Stage E, in five sub-phases.** E1 foundation → E2 counter-service till → E3 reliability and offline → E4 full-service → E5 advanced management. They replace "Phase A" to "Phase E", which would collide with Stages A to D and milestones A0 to A5.
2. **One engine, one more adapter.** The till is a new adapter on the existing ordering engine, like the website and the chat. No rule about a menu, a price, a tax or an order is written a second time (G-2).
3. **The till is the web application.** The existing React screens, laid out for touch, run in the browser of any tablet or PC. No desktop shell, no native Android application and no helper program is needed to begin. The owner keeps Rust open as an option for such a helper, to be used only when a measurement calls for it (section 7.8).
4. **Printers fetch their own work.** Current Epson and Star receipt printers can ask a web address for print jobs and open a cash drawer as part of a job. One print queue in the application replaces drivers, USB, Bluetooth and device discovery. How fast paper and drawer must move is stated as targets, and measured before any screen is built (section 7.7).
5. **Cards go through a provider's terminal: Square first, then Helcim** (OC, 2026-12-18). Both are driven from the server behind one payment boundary, with a simulated provider built before either. The restaurant uses its own account with its processor, and can change processor without losing history. Card numbers never reach the product. Helcim's terminal API is thinner than Square's — no cancel from the till, no same-day partial refund — and the design says so (section 9.3).
6. **Orders stay unchangeable.** A *check* groups one or more orders and carries the payments. A correction is a new record — a further order, a void, a refund — never an edit. This keeps G-10 (an order is exactly what was confirmed, created once) and gives the audit trail a till needs.
7. **The first till needs the internet.** It is protected by a second internet path and a written outage procedure, and it is not a restaurant's only till until the part of E3 that its deployment needs is finished (brief M-10).
8. **Two supported deployments** (OC, 2026-12-18): *cloud-only*, and *cloud plus a store hub*. Which one a restaurant gets is decided by its requirements and by the outage procedure it accepts (section 8.3). The hub is the same application and PostgreSQL on a small computer in the restaurant; SQLite on devices would mean a second copy of the rules. While it is in charge, the hub is the only writer of in-store records. Its records reach the cloud in strict order, each once, safely through any crash. A failed hub is replaced by a deliberate, recorded handover, never by an automatic switch (sections 8.7 and 8.8). A decision record fixes the design at the start of the hub work, after a short trial.
9. **The MVP changes almost nothing now.** No table, endpoint or line of code. Two documentation changes are proposed: four more "not designed out" capabilities in NFR-032, and one constraint on the future hosting decision (section 5).
10. **Size.** E1 to E4 with both processors is roughly 1,255 to 1,965 founder hours (ESTIMATE): about fourteen months to two and a half years at 15–20 hours a week, after Stage A and after the parts of Stage C the till depends on. The owner's payment decisions account for about 150–245 of those hours, most of it the second processor. E5 is a second product and is not estimated.

## 2. The request, evaluated

### 2.1 The twelve modules, and where each already stands

| Module in the owner's vision | Where it stands in the approved brief | In this plan |
|---|---|---|
| Website ordering | Stage A (P-2…P-4); live in Stage C (M-2) | Unchanged |
| AI phone ordering | Stage B; Stage C if G-4 is met (M-12) | Unchanged |
| SMS and WhatsApp ordering | Stage D (F-1, F-3); wait for Q-002, Q-004, Q-005 | Unchanged |
| Payment processing integration | Stage C (M-3), after Q-006 | The payment boundary of section 9 serves both online and till payments, on Square or Helcim |
| Kitchen display system | Stage D (F-8); "not prevented" by M-9 | Basic in E2, stations in E4. It grows out of the staff dashboard |
| Native restaurant POS | Excluded (brief §10) | Stage E, once the brief is changed (section 19) |
| QR-code ordering | Excluded (brief §2, §10) | E4: the diner site opened from a table's code |
| Self-service kiosks | Not mentioned | E5: the diner site on a fixed screen with a card terminal |
| Restaurant analytics | Counts only (M-14) | Basic reports in E2; analytics in E5 |
| Customer relationship management | Customer accounts and re-ordering are F-9 | Lookup by phone in E2 (Should); the rest after Stage E |
| Loyalty and rewards; marketing automation | Excluded (brief §10) | Not planned. Both send messages to customers and wait for Q-002 and Q-004 |

**The three ways to use the platform** map onto stages already named: alongside an existing POS is Stages A to C; integration with a third-party POS is F-6; the native POS is Stage E. **Modules sold separately** needs only a per-restaurant list of which modules are switched on (E1); how they are priced is D-7, which is undecided.

### 2.2 Assumptions that are untested or doubtful

| Assumption in the request | Why it is doubtful | What the plan does |
|---|---|---|
| Restaurants want a till from this product | No restaurant has been asked (brief §1). Changing tills is among the most disruptive things a restaurant does | An evidence gate before E1 (section 15.2); questions for the interviews (section 19.3) |
| A native POS is the next step after the MVP | The brief's own risk 3 — a screen outside the POS — is answered more cheaply by integration (F-6) for restaurants that keep their till | F-6 and Stage E stay side by side; interviews decide the order |
| A provider's terminal is a neutral component | Each terminal ties the restaurant to that provider's account. Square sells its own restaurant POS and offers its sellers conversational and voice ordering (notes §19e); Helcim has its own POS application too | Two processors (OC) reduce the dependence on either. What would have to be better than the provider's own till stays an open question (PA-2) |
| Operations must continue offline, so the design must be offline-first | Four different failures hide in "offline" (section 8.1). A second internet path removes most of the commonest one at a small monthly cost | Offline is staged: redundancy and procedure first, software second |
| Offline card payments are a matter of design | They are the provider's feature. Square's Terminal API does not work offline [SNIPPET]; Stripe's server-driven mode does not either [SNIPPET]; Helcim documents none | Stated plainly in section 8.6: no offline card payment through the till in this design |
| A hardware-independent platform | True for screens, which only need a browser. False for printers and card readers, where each model is its own test | One reference kit (section 13); screens stay free |
| The till is "another ordering channel" | True for creating an order. A till also edits, splits, voids and takes money, which the present order model deliberately does not do | The check model of section 10 |

### 2.3 Complexity to leave out, and simpler alternatives

| In the request | Simpler alternative | Why |
|---|---|---|
| USB, Bluetooth, Wi-Fi, Ethernet, device discovery | Network printers that fetch their jobs; scanners that type like a keyboard | No drivers, no browser permissions, nothing to discover. The printer is given one address once |
| PWA, Tauri, native Android, bridge, local server — evaluated as peers | The plain web application first; a store hub only for offline; the others only if a requirement forces one | Each is a new platform to build, sign, update and test (section 7.3) |
| Event-driven workflows | Appended records in the database, read by whoever needs them | ADR-0010 already rejected announcements from inside a transaction; a message broker is a new running part with no requirement behind it |
| A payment abstraction for several providers | **Decided by the owner, 2026-12-18:** Square, then Helcim. The boundary is designed against both documented APIs and built for one at a time; later providers are adapters, not designs made now | An abstraction designed from one example fits only that example. Two real, different APIs and a simulated one keep it honest. Designing now for Finix, CardPointe and others in detail would be the speculative part |
| SQLite on each device | PostgreSQL on a store hub | The engine's statements are PostgreSQL's (ADR-0005); a second database means a second data-access layer and a second set of integrity tests |
| Conflict resolution | One place writes each kind of record (section 8.4) | Records that only one place writes cannot conflict; what remains is delivery exactly once |
| Phase E — inventory, ingredients, purchase orders, suppliers, food costing | Not part of the POS. Item counts ("12 left") belong in E2; the rest is a separate product decision | Each is used by a different person, on different days, for different reasons |
| Multi-location management | A restaurant record already is one location; a parent record above it comes when a group signs | Nothing to build until a second location exists (section 7.6) |

### 2.4 Missing from the request

- **Menu management screens.** Today the founder loads the menu and changes settings by maintenance means (M-11, A-44). A till that a restaurant runs needs staff to change prices and items themselves. It is F-9 in the brief and becomes a prerequisite.
- **Tax by item.** One tax rate per restaurant (BR-012) is not enough for a real till: items can be taxed differently. Which rules apply is a question for each restaurant's receipts and for Q-006.
- **Tips as a record of their own.** Tips are not sales. They need their own column in every report, and tip handling has legal rules (Q-006's scope).
- **A fallback written down.** What staff do in the first minute when the till does not respond.
- **Training mode.** Staff practise without creating sales.
- **Export for the accountant.** A daily file a bookkeeper can load; no accounting integration.
- **Installation and support.** Who installs a printer on a Friday, and how many founder hours it costs (G-5, G-9).
- **Two meanings of "shift".** A cash drawer session and an employee's working hours are different things. The plan covers drawer sessions. Time clocks and payroll are not planned.
- **Gift cards and store credit.** Excluded today (brief §10); left excluded.
- **Chargebacks and disputes.** Handled by the provider with the restaurant; the till only shows them.

### 2.5 The sub-phases, adjusted

| The owner's phase | Here | What moved, and why |
|---|---|---|
| A — POS Foundation | **E1** | Staff sign-in, hosting and enforced separation between restaurants are *prerequisites* from Stage C, not part of E1. A simulated payment provider and a simulated printer are added, so that E1 can be finished and tested with no hardware. The payment boundary and Square in its sandbox are here (the owner's "POS Phase 1") |
| B — Counter Service POS | **E2** | Menu editing by staff and item availability from the till are added. "KDS integration" becomes a basic kitchen screen. Multiple registers arrive here for free, because the server is the single record |
| — (the owner's "POS Phase 2", 2026-12-18) | **EH** | Helcim as the second processor, after the Square till has passed E2 |
| C — Reliability and Offline | **E3** | Split in two: monitoring, backups, updates and a second internet path first; the store hub second — a supported deployment option beside cloud-only (OC, 2026-12-18) — its design fixed by a decision record |
| D — Full-Service Restaurant POS | **E4** | Table QR ordering moves here, because it needs open checks. "Advanced employee management" is narrowed to sections, server reports and tips |
| E — Advanced Restaurant Management | **E5** | Listed, not planned. Kiosks and multi-location are the two nearest; inventory and purchasing are a separate decision |

## 3. Gap analysis

What a till needs, set against what is approved or built today. **Size**: S = days, M = weeks, L = months, of one founder at 15–20 hours a week (ESTIMATE).

| Area | The till needs | Today | Gap | Size | First needed |
|---|---|---|---|---|---|
| Kinds of order | Counter, to go, dine-in, delivery; staff-entered; taken at any hour | Pickup only; diner-entered; refused while closed (OR-14) | Order type; staff as the one who orders; opening-hours rules applied per channel | M | E1 |
| Menu | Variations, combinations, option availability, editing by staff | Items, modifier groups, options, change history; founder loads it | Combinations; option availability (already NFR-032); editing screens | M–L | Stage C, E2 |
| Prices and tax | Discounts, coupons, service charges, tips, several tax rates, free items | Line prices, one tax rate, a total above zero | The pricing core grows; rounding rules for splits | L | E1 |
| Order life | Hold, add to, void, split, merge, move between tables | Cart → stored review → one unchangeable order | Checks above orders; voids and adjustments as records | L | E1, E4 |
| Payment | Cash, card, split tenders, refunds, tips, reconciliation; two processors; accounts, credentials and onboarding; fees and platform revenue | One state, `due_at_pickup`; a deferred simulated lifecycle (requirements Appendix A) | Everything | L | E1, E2, EH |
| Cash | Drawer sessions, paid in and out, variance | Nothing | Everything | M | E2 |
| Tables | Floor plan, open checks, transfer, QR at the table | Excluded | Everything | L | E4 |
| Kitchen | Tickets, stations, item status, timers, printing, recall | One queue on the staff dashboard; ticket printing on demand is M-5 | Kitchen tickets as records; routing; print queue | M–L | E2, E4 |
| Staff | PIN, roles, overrides, activity log | No sign-in; the actor is the fixed word "staff" (NFR-032 keeps identity possible) | Accounts, roles, permissions, override records | L | Stage C, E1 |
| Devices | Pairing, health, per-location configuration | A browser cookie for diners; nothing for staff devices | Device records and credentials | M | E1 |
| Reports | Sales, tax, payment method, channel, staff, cash | Counts by channel (M-14) | Reports from ledger records | M | E2 |
| Customers | Lookup by phone, history, re-order | Name and phone copied onto each order; test data removable by the founder (NFR-022) | A customer record and its privacy rules | M | E2 (Should) |
| Many restaurants | Enforced separation; several locations | Every record owned by a restaurant; one in operation; no enforcement (ADR-0007) | Restaurant chosen per request; enforced isolation | L | Stage C |
| Hosting | An internet service, backed up and watched | The founder's Mac only (NFR-033); hosting undecided (Group 5) | Everything | L | Stage C |
| Offline | Work without the internet | Nothing; the dashboard shows "Not connected" from A4 | Section 8 | L | E3 |
| Hardware | Printers, drawers, card terminals, kitchen screens | Nothing | Section 7.4 | M–L | E1, E2 |
| Security | Device and staff authentication, card-data scope, backups, updates | A Stage A threat model; staff authentication deferred | Section 12 | L | Stage C, E1 |
| Legal | Payments, sales tax, tips, receipts | Q-006 and Q-007 open | Answers before any real payment | — | Before E2 goes live |

## 4. What is reused

| Existing piece | Where it is decided | What the till uses it for |
|---|---|---|
| One ordering engine behind thin adapters, checked by an import rule | ADR-0002; architecture §2 | The till, the kitchen screens and the print queue are adapters; no rule is copied |
| Cart → stored review → order, one order per cart | ADR-0008; data model §4.5–4.7 | A ticket being rung up is a cart; the total the cashier confirms is the review; the sale is the order |
| An opaque holder key that owns a cart | ADR-0009; data model §12 | Each ticket on a register gets its own key, so several can be held at once |
| The menu, its options and its change history | Data model §4.3–4.4 | The same menu on every channel; each order records the menu revision it was priced against |
| Whole cents; times from the engine's clock; order never inferred from time | Data model §2 | Money arithmetic; and rules that stay true when two computers' clocks disagree |
| Order statuses with an append-only history and a refusing trigger | Data model §5.2 | The pattern for every new ledger: payments, refunds, cash movements, voids |
| Every record owned by a restaurant, proven by composite keys; a second restaurant in every test database | ADR-0007; data model §8 | The base for enforced separation and for several locations |
| The once-a-second tick and re-read | ADR-0010 | Kitchen screens, a second register, a customer-facing display — all refresh the same way |
| The staff dashboard | Requirements §4.5; UI design §6 | It becomes the unified order list and the first kitchen screen |
| JSON over HTTP with typed outcomes and structured errors | ADR-0011; api.md §1–3 | The till's API group |
| The request pipeline: host check, size limit, request identifier | Architecture §2; security §8 | In front of every new entry point |
| Database roles: a runtime role that cannot alter history | ADR-0013; security §4 | Ledger tables the application can add to and never change |
| `DatabaseFault`, the transaction helper, timeouts | TASK-002; architecture §8.2 | Every money command runs in one transaction with a known outcome |
| dbmate migrations, the committed schema file, migration validation | ADR-0005; TASK-002 | Every schema change of Stage E |
| The real-PostgreSQL test harness and concurrency tests | Data model §6.12, §9.6 | Double payment, racing tenders, two registers on one check |
| The simulated AI provider behind a port | REQ-085; architecture §3 | The same shape for a simulated payment provider and a simulated printer |
| Test conditions produced on demand, including a settable clock; the integrity check run over every order | NFR-031; REQ-081 | Closing a day in a test; a provider outage on demand; a financial integrity check ("every closed check is paid exactly") |
| React, TypeScript and Vite served by the application | ADR-0006 | The register and kitchen screens |
| GitHub Actions with a disposable PostgreSQL | TASK-001, TASK-002 | Unchanged |

## 5. Changes recommended during the current MVP

**The test applied.** A change belongs in the MVP only if waiting makes it much more expensive, or if a decision about to be taken would close something off. Two facts set the bar high. Stage A's data is disposable (ADR-0007), so a later schema change costs code and tests, not a data migration. And the owner's rule of 2026-12-12 stands: "Do not add new infrastructure or production capabilities merely to accommodate hypothetical future requirements" (NFR-032).

**Result: nothing is built, stored or configured for the till now.** Two documentation changes and one working practice are recommended.

| # | Change | What it is | Cost now | Why now |
|---|---|---|---|---|
| PC-2 | Four more capabilities under NFR-032 | NFR-032 lists three later capabilities that the design must leave possible while building nothing for them. Add: (4) payment recorded apart from the order, in several parts and by several methods; (5) orders that are not for pickup and are entered by staff, including while online ordering is closed; (6) a bill that groups several orders; (7) a record created where the server cannot be reached, delivered later exactly once | One requirement change and a few sentences in two design documents. No code | The first slice, and the AI design, are still to be planned. This gives reviewers an approved rule to hold them against. Without it, a design that closes one of these off would not be a finding |
| PC-4 | One constraint for the hosting decision (Group 5) | The application and PostgreSQL stay able to run together on one ordinary Linux machine. No proprietary cloud service sits in the path of a request | One sentence in the hosting decision record when it is written | A store hub is only possible if the product can run outside the cloud. It also serves the owner's wish to avoid lock-in |
| — | A working practice | When the main session plans each remaining Stage A slice, it checks the plan against section 6 | None | Catches a closing-off decision before it is a task |

Exact wording is in section 19. **No decision record is proposed now**: nothing in an accepted record has to change for the MVP to stay compatible with the till. Section 19.2 lists the records Stage E will need and when.

## 6. Changes that can safely wait

Each row says how the change is made later and what is not redone, in the manner of NFR-032.

| Change | First needed | How it is added later | Not redone |
|---|---|---|---|
| Checks, payments and provider accounts | E1, or Stage C if it takes online payment | New tables; each existing order gets a check of its own; `payment_state` becomes a value worked out from the payments | Orders, lines, history, the confirm mechanism |
| Order type | E1 | A column on orders with `pickup` as the value of every existing row; `pickup_kind` applies only to pickup | Carts, reviews, pickup rules |
| Staff-entered orders at any hour | E1 | The opening-hours check takes the channel as an input | The rule for diners |
| Several tax rates | E1, perhaps Stage C | A tax category on items; tax lines per order beside the present total | Line prices; the review |
| Discounts, service charges, tips | E1 | Adjustment lines on a check; the subtotal rule `> 0` is relaxed for a fully discounted order | Menu prices; the order's copied lines |
| Staff and device identity | Stage C, E1 | Tables for staff and devices; `actor` gains an identity beside the word "staff" (already NFR-032) | Status history written so far |
| Command labels for exact-once delivery | E1 (money), E3 (hub) | An idempotency key on money-moving and hub-delivered commands only. The cart commands keep today's rule: no key, read again after an unknown outcome (api.md §5) | The Stage A contract |
| Identifiers created away from the server | E3 | A second, client-supplied reference with a uniqueness rule. Row identifiers stay the database's own numbers | Every primary and foreign key |
| Order numbers | E3 | A separate series or prefix per place that issues them | Existing numbers |
| Enforced separation between restaurants | Stage C | A decision record, probably PostgreSQL row security, on queries that already carry their restaurant (ADR-0007, "Revisit when") | The scoping columns and tests |
| A group above several locations | When a group signs | A parent record and a reference from `restaurants` | Everything owned by a restaurant |
| Appended records for hub delivery and reports | E3 | An outbox table written in the same transaction as the change | The tick of ADR-0010 |
| Installable application, offline pages | Not planned | Only if a later decision chooses device-side offline | — |
| Customer records | E2 | A table keyed by restaurant and a keyed fingerprint of the phone number (data model §12 already requires a keyed one) | Orders, which keep their own copied name and phone |

## 7. Target architecture

### 7.1 The shape

Nothing in ADR-0002 changes: one application, one database, one engine, thin adapters. Stage E adds adapters and two outside boundaries (*ports*: the engine's side of a connection to something outside, with a real and a simulated implementation behind it).

```mermaid
flowchart LR
  subgraph devices["People and devices"]
    D[Diner browser]
    R[Register browser]
    K[Kitchen screen]
    P[Receipt and kitchen printers]
    T[Card terminal]
  end
  subgraph app["Application: one deployable"]
    DA[Diner adapter]
    CA[Conversation adapter]
    SA[Staff adapter]
    RA[Register adapter - new]
    KA[Kitchen adapter - new]
    PA[Print-queue adapter - new]
    WA[Provider-notification adapter - new]
    LU[Live updates]
    E[Ordering engine]
    PP[Payment port - new]
    AP[AI port]
  end
  DB[(PostgreSQL)]
  PV[Payment provider: Square or Helcim]
  D --> DA --> E
  D --> CA --> E
  R --> RA --> E
  R --> SA
  SA --> E
  K --> KA --> E
  P -- asks for jobs --> PA --> E
  PV -- notifies --> WA --> E
  E --> DB
  E --> PP --> PV
  PV <--> T
  CA --> AP
  LU --> E
  R -. tick .-> LU
  K -. tick .-> LU
```

### 7.2 What is added

| Addition | What it is | Why it fits |
|---|---|---|
| Register adapter | The till's API: tickets, checks, tenders, drawer sessions | Same engine commands and typed outcomes as the diner adapter (ADR-0011) |
| Kitchen adapter | Reads kitchen tickets; marks items started, ready, bumped | The staff dashboard's queue, seen by station |
| Print-queue adapter | The address printers ask for work, and report results to | A printer is a client like a browser. It needs no driver and no code on a device |
| Provider-notification adapter | Receives each payment provider's signed notifications | One entry point per provider, checked by signature, feeding the same payment commands. A message only says "look at this payment"; the amount is always read from the provider |
| Payment port, with a Square adapter, a Helcim adapter and a simulated one | Connect an account, pair a terminal, start a card payment, ask its state, cancel it where the provider can, refund it, list a day's payments (section 9.4) | The engine holds the money rules; the provider is replaceable per restaurant; a simulated provider makes every case testable |
| Timed jobs | Settle payments whose outcome is unknown; compare our records with the provider's each day; renew Square's 30-day access; send refunds that were waiting for a Helcim batch to close | Run as founder commands on a timer of the operating system. No worker platform is added |

**What is deliberately absent.** No message broker, no cache, no second service, no second database product, no code installed on tills. A timed job inside the application's own process, or a queue, would need a new decision record (ADR-0006 says "nothing else").

### 7.3 The client: five options compared

| Option | What it adds | Good for | Cost to a solo developer | Verdict |
|---|---|---|---|---|
| **Web application in a browser** (what exists) | Nothing | Every tablet, PC and all-in-one terminal; instant updates; one codebase | Lowest. Cannot open USB or Bluetooth devices freely | **Use for E1–E4** |
| The same, *installable* (a PWA: a site that installs like an app and can keep pages for use offline) | A service worker and a manifest | Full-screen kiosk feel; starting when the network is briefly down | Low to add. Its offline storage can be cleared by the browser, and it tempts a second copy of the rules on the device | Add the full-screen part when wanted. Do not build offline on it |
| Tauri desktop shell | A Rust-based native wrapper, an installer per operating system, code signing, an update channel | Direct USB and serial devices on Windows, macOS, Linux | High: a new language and toolchain, and installations to support | Not now. Only if a required device cannot be reached any other way |
| Native Android application | A second front end in Kotlin, or a wrapped web view; store distribution | Android all-in-one terminals with built-in printers | High: a second UI codebase (ADR-0006 chose one) | Not now. Reconsider if the reference kit becomes an Android terminal |
| Local hardware bridge | A small program on one machine in the restaurant that relays to USB or serial devices | Legacy printers and scales | Medium: an installed program to update and support per site | Not built. Kept open by the owner, in Rust if it is ever needed (OC, 2026-12-18). Evaluated only by the rule of section 7.7 |
| Local restaurant server (store hub) | The application and PostgreSQL on a small computer on site | Working without the internet | High in operations: updates, backups, certificates, hardware faults | **A supported deployment option** (OC, 2026-12-18), chosen for each restaurant (section 8.3). Built in E3 |

**Why the browser is enough.** The three devices a counter needs are reachable without device code: printers fetch their jobs over the network; the card terminal is driven from the server; a barcode scanner types like a keyboard. The simpler rejected alternative — the browser calling a printer directly on the local network — works, but Chrome now asks each user for permission before a public page may reach a local device [SNIPPET, S-9], which is one more thing to go wrong on a Friday.

**When this would be outgrown.** A restaurant that must use a scale, a legacy serial printer, or a customer display wired to the till; or a decision for device-side offline. Each would be a decision record.

### 7.4 Hardware integration

| Device | How the product talks to it | Confirmed |
|---|---|---|
| Receipt printer | The printer asks an address for jobs every few seconds and reports the result. Epson calls this Server Direct Print; Star calls it CloudPRNT | Epson: the printer "periodically" asks a web server and prints the reply; TM-m30III and TM-T88VII are among the supporting models [SNIPPET, S-5]. Star: default asking interval 5 seconds on mC-Print3 and TSP100IV, changeable; a change of printer status makes it ask at once [F-28] |
| Cash drawer | Wired to the receipt printer; opened by a command inside a print job | Star: the server "can control peripherals connected to the printer (e.g. cash drawer…)" [SNIPPET, S-6]. Epson: standard drawer port [NOT VERIFIED for Server Direct Print] |
| Kitchen printer | The same mechanism, on an impact printer that survives heat | Star SP700 series supports CloudPRNT [SNIPPET, S-6] |
| Card terminal | Server to provider to terminal (section 9). A terminal belongs to one provider and one merchant account (section 13.4) | Section 9.3 |
| Barcode scanner | USB, typing like a keyboard | Standard behaviour [NOT VERIFIED per model] |
| Kitchen screen | A browser page on any screen | Nothing to integrate |
| Customer-facing display | The card terminal's own screen shows the amount; a second browser page if an itemised display is wanted | — |

**The print queue.** A print job is a record: which printer, what to print, its kind (drawer, receipt, kitchen ticket), its state (waiting, handed over, printed, failed, unknown) and how many attempts. Staff see a failed job on the till and can reprint or redirect it to another printer. A printer that stops asking for jobs is shown as offline after a set time. **Two limits to state plainly:** a delay of up to one asking interval before paper moves; and a printer that prints but fails to say so. Section 7.7 sets the targets, the rule for each physical action, and the order of remedies when a target is missed. One of those remedies is the printer's own local network interface from the till's browser, with the permission prompt accepted once.

### 7.5 Many registers

Two tills in one restaurant are two browsers on one server record. Nothing synchronises between them: each reads the same check and refreshes on the tick (ADR-0010). Two people acting on one check at once is handled as two diners acting on one cart are today — a lock on the check and a change count (ADR-0008), with the loser told to look again.

### 7.6 Many restaurants, many locations, and modules

- **A location is a `restaurants` row.** Its menu, tax, hours, devices and staff assignments hang from it, as everything already does (ADR-0007).
- **Enforced separation is a Stage C prerequisite**, not a Stage E design: the restaurant is chosen from the signed-in staff member or the paired device, never from the request, and the database refuses a row of another restaurant. ADR-0007 already names this as needing its own decision record before two real restaurants share a system.
- **A group above locations** — one owner, three sites, one menu — is a parent record added when a group exists. Sharing a menu between sites is the hard part and is left to E5.
- **Modules** are a per-restaurant list of switched-on capabilities, read by the adapters. An adapter for a module that is off refuses politely. Nothing about pricing is implied (D-7).

### 7.7 Hardware performance: targets, lost acknowledgements, and when a bridge is considered

Added after the owner's review of 2026-12-18 (section 19.5).

**Targets.** Provisional, for the owner to set. Measured on the reference kit, on the restaurant's own network, with fixed devices on a cable. Each time runs from the moment the server commits the command to the physical event. 200 actions of each kind are timed from the device's own reports during a simulated service, and 20 of each by slow-motion video, to prove the automatic figure honest.

| Action | Target, 95% of the time (p) | Hard limit, 99% of the time (p) | And always |
|---|---|---|---|
| Cash drawer opens after a cash tender or a permitted no-sale | **1 second** — the owner's provisional threshold. Production goal: **500 milliseconds** | 3 seconds | No drawer opens without a recorded reason |
| Customer receipt starts printing after the check closes | 3 seconds | 6 seconds | At most one unmarked receipt for a check |
| Kitchen ticket starts printing after the order is sent | 5 seconds | 10 seconds | No ticket lost: each is printed, or shown as failed on the till within 30 seconds |
| Kitchen screen shows a new or changed item | 2 seconds | 5 seconds | After a reconnection the screen is complete within 5 seconds, and says so while it is not |
| A bump on one kitchen screen shows on the others and on the till | 2 seconds | 5 seconds | — |
| A printer or screen that has stopped is shown as offline | 30 seconds | 60 seconds | — |

**The drawer goal, and what it implies** (OC, 2026-12-18). The production goal is 500 milliseconds. The provisional acceptance threshold is one second for 95% of openings. Both are subject to testing on physical hardware. A printer that asks for work at fixed intervals makes this hard: Star's interval is set in seconds [F-28], so if one second is the shortest (PA-20), the wait before the printer even asks averages half a second — before the request, the reply and the drawer itself. The trial still measures that simplest path first, and records by how much it misses. Meeting the goal is likely to need a path where the server does not wait to be asked: remedies 2 to 4 below. In a cloud-only restaurant remedy 2 does not exist, because there is no hub. The trial also records the time from the cashier's press to the server's commit, so the delay a cashier feels is known.

**What is already known.** Star printers ask for work every 5 seconds by default; the interval is a setting, and a change of printer status makes the printer ask at once [F-28]. **Epson:** the owner states that Epson's Server Direct Print manual documents communication retries when the printer reports print results (2026-12-18). The manual was not read for this plan. The exact behaviour of the chosen model and firmware — how many retries, how far apart, what the printer does when all of them fail, and whether a job can then print twice — is verified in the hardware trial (E1-12, PA-20). The same is done for a Star printer, whose retries are quoted below.

**A printer can print and then fail to say so.** After a job, a Star printer sends a confirmation and repeats it three to five times if it gets no answer. Star's own guide says a server "may not always receive" it. The server can also infer completion: the printer's regular report says whether printing is in progress and carries the job's token until the job is done. A paper-out or an open cover is reported with no confirmation at all [F-28]. So **exactly once on paper cannot be promised by any design.** The plan chooses, for each physical action, which mistake is cheaper.

```mermaid
stateDiagram-v2
  [*] --> Waiting
  Waiting --> HandedOver: the printer fetched the job
  HandedOver --> Printed: confirmed, or inferred from printer reports
  HandedOver --> Failed: the printer reported an error
  HandedOver --> Unknown: no word within the wait
  Unknown --> Printed: a later report shows it finished
  Unknown --> Failed: a later report shows an error
  Printed --> [*]
  Failed --> [*]
```

- **A job is handed to a printer once.** Its identifier is the token the printer reports back, and a short form of it is printed on the paper.
- **The drawer and the receipt are separate jobs.** The drawer job is tiny and goes first. A reprint never opens a drawer.
- **An unknown outcome is first settled from the printer's later reports,** and only then by the rule below.

| Physical action | When the outcome stays unknown | Why this way round |
|---|---|---|
| Kitchen ticket | A copy is sent by itself after 20 seconds (p): a new job, to the same printer or its stand-in, with the same ticket number and the words "COPY — check for a duplicate". The ticket is also on the kitchen screen | A missing ticket is a meal not cooked. A marked copy costs a glance |
| Customer receipt | Not repeated. The till says "Receipt may not have printed" and offers Reprint, which prints "REPRINT" | An extra unmarked receipt can be misused. A missing one is one press away |
| Cash drawer | Never repeated. The till says "Drawer did not confirm" and offers "Open drawer", which is a recorded action by a named person | A drawer that opens later by itself, unattended, is an opening for theft |
| Card terminal | Never repeated (section 9.5) | A second charge |

**If a target fails: the order in which remedies are tried.** Each step is measured before the next is considered.

1. **Tune.** The shortest asking interval; a cable; current printer software; the separate drawer job. Costs nothing.
2. **With a hub, send directly.** The hub's application sends the job straight to the printer over the local network. The same code, the same language, no waiting for the printer to ask. Whether each model accepts this is [NOT VERIFIED].
3. **The printer's own push mode.** Star's MQTT mode makes the printer ask the moment it is told [F-28]. It needs a message broker — a new component, a decision record, and Star printers only.
4. **The browser fallback** of section 7.4.
5. **A hardware bridge:** a small program on a machine in the restaurant that holds a connection to the server and passes bytes to devices.

**A bridge is evaluated only when** steps 1 to 4 have been measured and an acceptance threshold or a hard limit still fails, **or** a restaurant requires a device with no network interface — a scale, a USB-only printer, a wired customer display. It then needs a decision record, with the measurements in it.

**What a bridge would be, if ever built.** It carries bytes. It holds no menu, price, tax, order or rule, and has no database. The print queue stays on the server; the bridge reports each job by its identifier. Where a hub exists, the bridge is first a part of the hub's own application.

### 7.8 One system: the rule for anything new, and where Rust could fit

**Decided by the owner, 2026-12-18:** the Python, PostgreSQL and React architecture is retained. The till stays in the browser, with network printers. The store hub runs the same application and PostgreSQL, and is a supported deployment option beside cloud-only. Rust is kept as a future option, "when justified by actual requirements or measured performance limitations".

**What exists, and what Stage E adds.**

| | Today | Stage E as planned |
|---|---|---|
| Languages | Python, TypeScript, SQL | No more |
| Databases | PostgreSQL | No more |
| Deployed programs | One application | The same application, also installed on a hub where a restaurant has one. Timed jobs, by decision record |
| Brokers, caches, queues | None | None |

**The rules.**

1. **One implementation of every business rule.** Prices, tax, totals, order states, payment rules and permissions live in the engine and in PostgreSQL's constraints. Screens show what the engine returns. Adapters translate. A bridge carries bytes. Checked by the existing import rule (ADR-0002), and by a test that the till never computes a total itself.
2. **The hub is the same build.** One set of code and one set of migrations, installed in two places and told by configuration which it is. The test suite runs in both modes on every change. There is no hub-only copy of any rule.
3. **Nothing new without a number.** A new language, database or separately deployed program needs all of: an approved requirement or a measured failure of a stated target; the simpler remedy tried and written down; a decision record that gives the cost of keeping it and the way to remove it; the owner's acceptance.
4. **A new part never decides.** Whatever is added in another language holds no business rule and no copy of the data it could disagree about.

**Where Rust could fit, and what would have to be true first.**

| Possible use | The first answer, with nothing new | What would justify Rust |
|---|---|---|
| Hardware bridge; device communication | Printers that fetch their work; a hub that sends directly (section 7.7) | An acceptance threshold still failed after steps 1 to 4, or a required device with no network interface |
| Service supervision on a hub | The operating system's own service manager, with health checks | A drill of section 8.8 that it cannot be made to pass |
| Automatic updates of hubs | Operating-system packages or images, with a health check and a return to the previous version (E3-10) | E3-10's acceptance failing after a serious attempt with those tools |
| Performance-critical parts | Measure first; then the query, the index, the database | A measured hot path that fails a numeric requirement after that, and small enough to sit behind an unchanged interface |

**The trade-off, plainly.** Rust produces one small program with no runtime to install, which suits an unattended box in a restaurant. For one developer it is also a second language, a second build, a second way to release, and review work the current reviewers are not set up for. The rule above lets it in when a measurement asks for it, and not before.

## 8. Working without the internet

### 8.1 Four different failures

| Failure | What still works with a cloud-only till | Typical remedy |
|---|---|---|
| The restaurant's internet line fails | Nothing on the till | A second internet path |
| The restaurant's own network fails (router, Wi-Fi) | Nothing, in any design that has more than one device | Wired connections for the fixed devices; a spare router |
| The product's cloud service fails | Nothing on the till | Monitoring, backups, a restore that has been practised; a store hub |
| The payment provider fails | Everything except cards | Cash; a clear message |

The owner's request treats these as one. They have different likelihoods and different cures, and only the first and third are helped by offline software at all.

### 8.2 The options

| | Option | How it works | Keeps one engine | Cost |
|---|---|---|---|---|
| O1 | Online only, made resilient | A router with a cellular backup line; wired tills; a written outage procedure; orders on paper and cash in the drawer during an outage, entered afterwards | Yes | About $130–$800 once and $10–$35 a month [SNIPPET, S-13]; almost no software |
| O2 | Device journal | Each till keeps the menu and a queue of unsent sales in the browser's storage or SQLite, prices and taxes them on the device, and sends them later | **No.** The rules run a second time on the device, in another language, against another database | Medium to build, permanently high to keep correct: every rule change is made twice and tested twice |
| O3 | Store hub | The same application and PostgreSQL run on a small computer in the restaurant. Tills, kitchen screens and printers talk to it over the local network. It exchanges records with the cloud when it can | Yes: it is the same code | High in operations: a computer per restaurant to update, back up, secure and replace |
| O4 | A general synchronisation library | A library replicates a local database and merges conflicting changes automatically | No | Money cannot be merged automatically; and it is a large new dependency |

### 8.3 Recommendation

1. **E2 runs on O1.** The till needs the internet, is protected by a second path, tolerates short blips (section 8.5), and is installed *alongside* an existing way to sell, which the brief already requires (M-10).
2. **E3 makes two deployments supported** (OC, 2026-12-18): cloud-only (O1), and cloud plus a store hub (O3) on the same application and PostgreSQL. The hub work starts with a trial of at most 30 hours that runs the product on a small computer and pulls the network cable. The trial does not choose. It tests the hardest rules of sections 8.7 and 8.8 before the rest is built, and a decision record then fixes the design. O1's second internet path is installed in both deployments: a hub does not protect against its own failure, or the router's.
3. **O2 and O4 are not recommended.** O2 breaks the one rule the whole architecture is built on. If a later requirement forces device-side offline — a food truck with one tablet and no place for a hub — it should be limited to *capturing* a sale for later pricing by the engine, never pricing on the device.

**Two supported deployments, chosen for each restaurant.**

| | Cloud-only | Cloud plus a store hub |
|---|---|---|
| What is installed | Tills, printers, a second internet path | The same, and a hub with its spare |
| When the internet is down | The written outage procedure: paper and cash, entered afterwards | The restaurant keeps working. Cards still need the internet (section 8.6) |
| Who writes in-store records | The cloud (*cloud mode*) | The hub (*hub mode*); the cloud after a recorded takeover (section 8.8) |
| What it needs from E3 | E3-01 to E3-04 | All of E3 |
| Extra cost | The second path | The hub, its upkeep, and the founder's support for a box on site |

**What decides it:** the restaurant's requirements, and the outage procedure it accepts.

| Question for the restaurant | Points to cloud-only | Points to a hub |
|---|---|---|
| Is this its only till? | No: another way to sell stays in place | Yes |
| How long will it sell on paper and cash? | For as long as its outages usually last | Not at all, or not through a whole service |
| How often does its internet fail, and is a second path possible there? | Rarely, and a second path covers it | Often or for long; or no usable second path |
| How much of its sales is cash? | Little: cards stop without the internet either way | Much: a hub keeps those sales going |
| Must the kitchen keep its screens and printers? | It can cook from paper | Yes |
| Will it keep a box on site, on the founder's support terms (D-11)? | — | Yes |

The choice, and the outage procedure the restaurant accepted, are recorded for each restaurant. A restaurant can move from one deployment to the other by the planned handover of section 8.8. One build runs both (section 7.8).

**Why SQLite is not the answer here.** SQLite is a fine database. The obstacle is that the engine's data access is native PostgreSQL statements (ADR-0005), and its integrity rests on PostgreSQL's locks, constraints and triggers (data model §6). Running the engine on SQLite means writing and proving all of that a second time. A hub running PostgreSQL reuses it unchanged. That is the "strong technical justification" the owner asked for before changing the stack — and it points to *not* changing it.

**What O3 costs, honestly.** A hub is a server the founder operates in someone else's building: two mirrored, encrypted disks, an independent encrypted backup, automatic updates that cannot fail half-way, records that leave the building as they are made, a way to reach it for support without opening the restaurant's network, a certificate so browsers on the local network trust it, and a spare. Hardware is about $190 [SNIPPET, S-14], and perhaps $120–$220 more for the second disk, the backup storage and a small battery backup [NOT VERIFIED]. The larger cost is the operations, and proving the rules of sections 8.7 and 8.8.

### 8.4 The hub: who writes what

Conflicts are avoided, not resolved. Every kind of record has exactly one place that is allowed to write it. The table is for a restaurant in *hub mode*. In *cloud mode* — a restaurant with no hub, or one whose hub has been taken out of service — the cloud writes everything. Which mode a restaurant is in is itself a record (section 8.8).

| Record | Written by | Travels |
|---|---|---|
| Menu, prices, tax, hours, staff, devices, settings | Cloud | Down to the hub, as whole versions. The hub applies a version only if it is newer |
| Online orders (website, chat, voice) | Cloud | Down to the hub, to be shown and cooked |
| In-store checks, orders, tenders, cash movements, drawer sessions, kitchen status | Hub | Up to the cloud, as numbered records (section 8.7) |
| Status of an online order (accepted, ready) | Hub | Up to the cloud |
| Card payment attempts and their results; refund results | Cloud. It holds the provider credentials and is the only place that talks to a provider. The hub makes each attempt's label; the cloud never starts a second payment for a label it has seen | Down to the hub, which records the tender on the check |

```mermaid
sequenceDiagram
  participant Till
  participant Hub as Store hub (engine + PostgreSQL)
  participant Cloud as Cloud (engine + PostgreSQL)
  Till->>Hub: Tender cash on check 1042
  Hub->>Hub: One transaction - check closed, tender, drawer movement, outbox record n
  Hub-->>Till: Paid (local)
  Note over Hub,Cloud: Internet down — records wait in the outbox, in order
  Hub->>Cloud: Records n, n+1 … (each with its origin and sequence)
  Cloud->>Cloud: Apply in order, each record in one transaction with the position
  Cloud-->>Hub: Position is n+1 (every record up to it applied)
  Cloud->>Hub: Menu version 57 and online order A-311
```

- **Exactly once.** Each record carries a durable identifier, its origin and a number from that origin with no holes. The receiver applies records strictly in order and acknowledges only unbroken progress. Sending twice is harmless. The full rules are in section 8.7.
- **Clocks.** A hub's clock can be wrong. Order within one origin comes from the sequence, never from a time, as the data model already requires. Business days are opened and closed explicitly, not at a clock's midnight.
- **Order numbers.** Each origin issues its own series, so two places never issue the same number.
- **What is lost offline.** Online orders cannot reach the restaurant; the website should say so (pause ordering automatically when the hub has not been heard from). Card payments (section 8.6).
- **When the hub itself fails.** Nothing switches by itself. Section 8.8.

### 8.5 Failure scenarios

| Scenario | E2 (online, resilient) | With a hub (E3) |
|---|---|---|
| Internet line drops for a few seconds | The till shows "Reconnecting"; the ticket on screen is kept; the command is retried safely (it carries a label) or its result is read again | Not noticed |
| Internet line down for an hour | The cellular path takes over. If both fail: outage procedure — paper tickets, cash, entered afterwards | The store works. Online ordering pauses. Cards per section 8.6 |
| The restaurant's router fails | Till down. Outage procedure | Till down. Outage procedure. **No design in this plan survives this** |
| A till loses power in the middle of a sale | The sale is on the server up to the last accepted command; the till reopens the ticket | The same, from the hub |
| A printer runs out of paper or goes offline | The job stays "waiting", then "failed"; the till offers another printer or a retry | The same |
| The provider does not answer after a card was presented | The payment is "unknown". The till will not charge again; it asks the provider until it knows (section 9.5) | The same, when the internet returns |
| The same command arrives twice | The second is recognised by its label and returns the first result | The same; and between hub and cloud by identifier and number (section 8.7) |
| Two tills act on one check | One wins; the other is shown the new state | The same |
| The cloud service is down | Till down. Outage procedure | The store works |
| The hub fails | — | Nothing switches by itself. The outage procedure at once; then a recorded takeover in the cloud if the internet is up, or a spare hub installed as a new origin (section 8.8) |
| Hub and cloud are both told to write | — | Prevented by one writer per mode and a rising epoch. A skipped step is caught and listed, never merged (section 8.8, drill D3) |
| A hub comes back from an old copy of itself | — | The stream halts and nothing is applied (SY-10, drill D4) |
| The hub's disks are lost while offline | — | Unsent records are recovered from the independent backup (drill D7). If that is lost too, cash sales since the last acknowledgement are re-entered from paper under a gap declaration (drill D6). Card payments are not affected (section 8.8) |
| A printer prints, and its confirmation is lost | The job is "unknown". It is settled from the printer's later reports, then by the rule for that action (section 7.7) | The same |

### 8.6 Offline is not the same as offline card payments

- **A card payment needs the provider.** The till in this design never sees a card, so it cannot store one to charge later. Only the provider's own device can do that.
- **Square.** A forum answer reviewed by Square staff says the Terminal API does not support offline mode; Square's own till application on the same hardware does, storing payments on the device for upload within a set window [SNIPPET, S-1, S-2]. So offline card payments exist on Square hardware but **not for a third-party till driving the terminal**.
- **Helcim.** Its hardware API sends each request through Helcim's servers to the terminal, and answers "device not listening" when the terminal cannot be reached [F-14]. No offline mode for a third-party till is documented [SNIPPET, S-22].
- **Stripe.** Its smart readers support offline mode, but Stripe's documentation says the server-driven integration and the JavaScript SDK do not; the mobile SDK does [SNIPPET, S-4]. Offline cards on Stripe would therefore need a native application — the path section 7.3 avoids.
- **So, in this design, while the internet is down:** cash; or a card taken on the restaurant's separate standalone terminal and recorded in the till as an "external card" tender with a reference typed by staff; or no card. A provider's offline payments also carry the risk that a stored card is later declined, and that loss is the restaurant's.
- **With a store hub, cards still need the cloud.** Provider credentials stay in the cloud and never travel to a hub (section 9.6), so a card payment always goes till → cloud → provider. A hub keeps the restaurant working; it does not take cards offline.
- **To confirm** before E2 is specified: each provider's answer in writing, since the offline findings above are search summaries (PA-4).

### 8.7 Synchronisation between hub and cloud: the rules

Added after the owner's review of 2026-12-18 (section 19.5). An **origin** is one database that creates records: the cloud, or one hub installation. Records travel in two streams — hub to cloud, and cloud to hub — and each stream follows the same rules.

| # | Rule | Why |
|---|---|---|
| SY-1 | **Written with the change.** A record goes into the origin's outbox in the same database transaction as the change it describes | Both exist or neither does. There is no moment when a sale is saved and its record is not |
| SY-2 | **A durable identifier.** Each record gets a unique identifier once, at the origin, in that transaction. It never changes when the record is sent again. The receiver's database refuses a second record with the same identifier, and a second record with the same origin and number. Orders, tenders and drawer movements also keep the identifiers their origin gave them, and those are unique at the receiver too | Deduplication is a rule of the database, not a promise of the code. A defect in the delivery code still cannot create a second tender |
| SY-3 | **Numbers with no holes, from a transactional counter per origin.** A standard PostgreSQL sequence cannot guarantee numbering without holes: a number taken by a transaction that rolls back is never given out again, and numbers can commit out of order. Sequences are therefore not used for record numbers. Each origin keeps its counter in an ordinary table row — one for a hub; in the cloud, one for each restaurant's stream, because a hub receives only its own restaurant's records. A transaction that writes a record raises the counter as its last step, inside the same transaction, and so holds that row until it commits. If it rolls back, the counter rolls back with it | A missing number then always means a record not yet received — never a number that was never issued. Cost: one stream's writes queue behind each other for a few milliseconds, which is nothing at a restaurant's volume. Measured in E3 |
| SY-4 | **The receiver's position is the truth.** The sender asks "what is the last number you have applied from me?" and sends from the next one, in order, in batches. The sender keeps no marker of its own that matters | A sender that crashes forgets nothing |
| SY-5 | **Applied strictly in order.** The receiver applies record n+1 only after record n. For each record, one transaction does three things: stores it under its identifier, applies its effect, and moves the position to n+1 | The effect and the position can never disagree |
| SY-6 | **Only unbroken progress is acknowledged.** The acknowledgement is the receiver's committed position: the highest number such that every number up to it is applied. A record that arrives ahead of its turn is not applied, not kept and not acknowledged. The receiver answers with its position and the sender resumes from there | Out-of-order delivery and a missing number are handled by one simple behaviour. Holding early records aside would be more code for a link where sending again is cheap |
| SY-7 | **A repeat changes nothing.** A record at or below the position is acknowledged again without effect — after its identifier is compared with the one stored for that number | Sending twice is harmless. A different identifier under a number already applied is a fork (SY-10) |
| SY-8 | **Records are facts, not requests.** A record from the hub says what happened in the restaurant: a sale was rung, cash was taken. The cloud stores it. It does not decide again whether the sale was allowed | A sale that happened cannot be refused afterwards. A disagreement — the item was meanwhile marked unavailable — goes to a list for a person |
| SY-9 | **A record that cannot be applied stops its stream, loudly.** The position stays; later records wait; the founder is alerted within five minutes (p). The restaurant keeps working. The fix is a correction and a resume, or a recorded founder command that *sets the record aside*: it is kept, unapplied, on a list, and the position moves on. A money record set aside stays on the integrity report until it is settled by hand | Never skipped silently, never deleted, and never able to stop the restaurant |
| SY-10 | **History cannot be replaced unnoticed.** At every connection each side states, for each stream, the number and identifier of the last record the other acknowledged. If the receiver is ahead of the sender, or the identifiers differ, the sender has lost or replaced its history. The stream halts and nothing is applied | Catches a hub brought back from an old copy before it can mix two histories. Recovery is section 8.8 |
| SY-11 | **Readers are updated before writers.** Each side states the record versions it understands. Neither sends a version the other has not stated | No side ever guesses at a record it does not understand |
| SY-12 | **References across streams are by identifier.** A cloud record may name a check the cloud has not yet received from the hub — a card payment taken seconds after the check was opened. The link is proven by the integrity check once the stream catches up, not by a database rule at the moment of writing | The two streams are independent and neither waits for the other |
| SY-13 | **Nothing unsent is ever discarded.** Records stay in the outbox after acknowledgement, as the audit trail. A hub is sized for 90 days (p) of records and alerts at half | An outage of any length loses nothing |
| SY-14 | **Clocks are for display.** Order within an origin is the number. Between origins there is no order, and none is needed, because every kind of record has one writer (section 8.4) | A hub's clock can be wrong |

**What a crash does, at each point.**

| The failure | State afterwards | Result |
|---|---|---|
| The origin stops before its transaction commits | Neither the change nor the record exists | Staff saw no confirmation, and repeat the action |
| The origin stops after commit, before sending | The record is in the outbox | Sent when it restarts |
| The link drops in the middle of a batch | The receiver holds the part it committed | The sender resumes from the receiver's position |
| The receiver stops while applying a record | That transaction is undone; the position did not move | The record is sent again and applied once |
| The receiver commits, and its acknowledgement is lost | The position moved | The record is sent again and ignored (SY-7) |
| The sender stops after an acknowledgement | Nothing is lost | It asks for the position again |

**How lag is watched.** When connected, a hub's records reach the cloud within five seconds (p) for 95% of records. An alert is raised when a stream has not moved for 60 seconds (p) while connected, when it is stopped by SY-9 or SY-10, and when a day's records take more than five minutes (p) to catch up after an outage.

**The simpler alternative, and why not.** Acknowledging each record as it arrives, in any order, with a list of the numbers received, is the common design. It needs the receiver to track holes and the sender to track which records were confirmed, and both tracks must survive crashes. One position per stream is less to get wrong.

### 8.8 Hub failure and recovery

**What must not happen.** *Split-brain* is two places accepting in-store writes for one restaurant at once: the hub, thought dead but alive, and the cloud, told to take over. The result is two versions of an open check and two drawer sessions. Money records cannot be merged by a rule.

**Honest limit.** No software can make split-brain impossible while the two sides cannot talk to each other. The design does three things: the common failure involves no handover at all; the rare one needs a deliberate step by a person; and a skipped step is detected and contained, not merged.

```mermaid
stateDiagram-v2
  [*] --> CloudMode: restaurant without a hub
  CloudMode --> HubMode: planned handover at day close, epoch rises
  HubMode --> CloudMode: planned handover at day close, epoch rises
  HubMode --> CloudMode: emergency takeover, hub switched off, epoch rises
```

| # | Rule |
|---|---|
| HB-1 | **One writer for each kind of record, set by the mode — never by what a device can reach.** A restaurant is in *hub mode* or *cloud mode* (section 8.4). In hub mode tills, kitchen screens and printers talk only to the hub, also when the internet is working. An internet outage therefore changes nothing about who writes. There is no automatic failover in either direction |
| HB-2 | **The mode is a record with a number that only rises: the *epoch*.** It is held in the cloud, signed by it, and copied to the hub and to every paired device, so no device can invent one. Changing it is one recorded command by the founder, or by a manager with that permission. No device and no timer changes it |
| HB-3 | **Fencing: four barriers.** *Fencing* means making sure a place that has lost the right to write cannot go on doing so. **(a) Devices.** A till remembers the highest epoch it has seen and where that epoch says to write. It refuses a server that shows a lower one, and its header says "Hub" or "Cloud". **(b) The old writer.** A hub that sees a higher epoch — from the cloud, or from any device that connects to it — stops accepting writes at once, and stays stopped until it is installed afresh. It still answers reads and still delivers its outbox. **(c) The cloud.** Every in-store record carries the epoch it was written under. Records from an earlier epoch that arrive late are kept and marked *late* (HB-6). They are never dropped and never merged silently. **(d) By hand.** Before work is taken from a hub that cannot be reached, a person on site switches the hub off, and the command asks them to confirm it |
| HB-4 | **Planned handovers happen at a quiet moment:** the business day closed, no open check, no open drawer session, and the hub's records fully acknowledged. The command refuses otherwise |
| HB-5 | **A replacement hub is a new origin.** It has a new identity, numbers from 1 and a higher epoch, and is installed from the cloud. A hub is never restarted from a copy of itself, and never continues an old hub's numbering. Its backup is used only to recover unsent records |
| HB-6 | **Late records are settled by rule where that is safe, and by a person where it is not** (table below) |

**Why no time-limited permission.** A common tool is a *lease*: the hub may write only while it keeps renewing permission from the cloud, so a silent hub stops by itself. It is not used, because the hub exists to work when it cannot reach the cloud. The price is barrier (d).

**Failover: the hub fails during service.**

| Situation | What staff do | Target (p) |
|---|---|---|
| The interruption is short, or the internet is also down | The printed outage procedure: paper tickets, cash, entered afterwards | Starts at once |
| The hub is dead and the internet works | Emergency takeover. (1) Switch the hub off, or confirm it is dead. (2) The founder or a manager runs "take over in the cloud": the epoch rises. (3) Each till opens the cloud address and shows "Cloud". (4) Printers are pointed at the cloud by the runbook; until then the kitchen works from its screen | Selling again within 15 minutes |
| A spare hub is on site, and the internet works | The spare is installed from the cloud as a new origin, under a higher epoch, and takes the failed hub's network address, so tills and printers need no change | Within one hour |

**What the dead hub had not yet sent.**

- **If it was connected when it failed,** the cloud has everything up to the last few seconds (section 8.7).
- **If it was offline,** everything since the line dropped is on its disk only. So: two mirrored disks in every hub (R), an encrypted disk whose key the founder also holds, and a *recovery mode* in which the old disk — in the repaired hub or in another machine — delivers its remaining records and does nothing else. The records keep their identifiers and numbers, so none is applied twice (SY-2). They arrive as late records and are settled under HB-6.
- **Card payments are never among the missing.** They pass through the cloud and the provider, which both hold them. A card sale whose hub record was lost appears in reconciliation as an approved payment with no closed check, and is settled under HB-6.
- **If both disks are destroyed,** the unsent records are recovered from the independent backup described below, less at most its last minute (p).
- **If the backup is gone too,** what is lost is cash sales, voids, discounts and kitchen state since the last acknowledgement. The exposure is known: the cloud holds the number and time of the last record it received. A manager enters a *gap declaration* — the period, the cash counted, and the sales re-entered from paper copies, marked "recovered by hand". The day's report is flagged incomplete.

**Three protections for a hub's records, each for a different failure** (the third added at the owner's request, 2026-12-18).

| Protection | Protects against | Does not protect against |
|---|---|---|
| Delivery to the cloud as records are made | Anything, while the hub is connected | An outage: that is when records pile up on the hub |
| Two mirrored disks | One disk failing | A fault that reaches both disks: a failed update, corruption, deletion, a power surge, theft of the box |
| **An independent, encrypted backup** on separate storage, outside the hub's own disks, refreshed at least every minute (p) while records are unsent | The hub or both of its disks being lost; corruption copied to both mirrors | Fire or theft that takes the hub and the backup together while offline. That case is the gap declaration |

- **A mirror is not a backup.** A mirror copies a mistake to both disks at once. The backup is a separate copy, a minute or less behind.
- **Encrypted, with a key of its own.** The founder holds the key, apart from the hub. A stolen backup is unreadable.
- **What a restore means for a hub.** The backup is never used to start a hub again as the same origin; SY-10 would refuse that, and rightly. A restore reads the unsent records from the backup in recovery mode and delivers them to the cloud as late records. The replacement hub is installed from the cloud as a new origin (HB-5).
- **The cloud's own database** has the host's automatic backups with point-in-time recovery, and an independent encrypted copy held outside the hosting account, with a key the host does not hold (section 12).
- **Restores are tested, not assumed.** Before any pilot, after every change to the backup or the hub image, and every three months (p): a timed restore of the cloud database into an empty system, from the independent copy as well as the host's (E3-02); and a recovery of a hub's unsent records from its backup alone (drill D7). Each test is written up, with its time and what was lost.

**Late records (HB-6).**

| The late record | What happens |
|---|---|
| A sale rung and finished on the old hub, on a check nothing has touched since | Applied automatically, marked "recovered" |
| Concerns a check or drawer session that the new writer also changed — the same table re-rung in cloud mode | Not applied. Both versions are shown to a manager, who keeps one, or keeps both as separate sales. The choice is a recorded override |
| A cash movement on a drawer session since closed | Added as a new adjustment. The variance is worked out again and shown beside the original close, which is not changed |
| Kitchen states | Kept for the record; ignored for cooking |

A closed day is never rewritten. Recovered records appear as a dated addition to that day's report.

**Failback: returning to hub mode.** Planned only (HB-4).

1. The day is closed in cloud mode.
2. The new hub is installed from the image and registered as a new origin.
3. It loads the menu, staff, devices and the last 35 days (p) of checks, so that refunds and reprints work offline. Its position equals the cloud's.
4. A test sale in training mode prints, opens the drawer and shows on the kitchen screen.
5. "Hand over to the hub" is run: the epoch rises.
6. Each till opens the hub's address and shows "Hub". A till still on the old epoch is refused.
7. The first real sale is watched. The runbook entry is signed.

If step 4 or 6 fails, the restaurant stays in cloud mode: nothing changed before step 5.

**One consequence to tell a restaurant.** In hub mode, a manager away from the building can read everything and change the menu, staff and settings. They cannot void, refund or adjust a check until the hub is reachable, because the hub is the only writer of those records.

**Drills.** Each is an acceptance test (E3-12), on the kit and again in the first building.

| # | Drill | Passes when |
|---|---|---|
| D1 | Hub power pulled in the middle of a sale, internet working | Selling in cloud mode within 15 minutes (p). No record lost beyond the stated lag. None doubled |
| D2 | Hub power pulled after two hours of sales with no internet; its disk moved to the spare | Every record recovered, each once |
| D3 | Split-brain attempt: the mode is changed while the hub still runs and one till still uses it | That till is refused as soon as the hub or the till learns the new epoch. Anything written in between arrives as late and appears on the manager's list. Nothing is merged silently |
| D4 | A hub is brought back from yesterday's copy and connected | The stream halts (SY-10). Nothing is applied. The founder is alerted |
| D5 | Planned failback at day close | Complete in under 30 minutes (p) |
| D6 | The hub's disks and its backup are destroyed while offline | The gap declaration produces a day report flagged incomplete, with the exposure stated |
| D7 | The hub's disks are destroyed while offline; the independent backup survives | Every record up to the last backup is recovered from the backup alone, each once. The loss is no more than the stated interval and is covered by a gap declaration. The restore is timed |

## 9. Payments

### 9.1 The owner's decisions of 2026-12-18, and what follows from them

**Decided (OC):** two primary processors — **Square**, for restaurants already using it, and **Helcim**, for restaurants that want interchange-plus pricing (the card networks' cost passed through, plus a fixed margin). One provider-independent boundary with a separate adapter for each. The processor is set per restaurant or location. Refunds go through the provider that took the payment. No raw card data is stored. Sequence: the MVP uninterrupted; then the boundary with Square; then Helcim; embedded payments later.

| The owner's sequence | In this plan |
|---|---|
| Current MVP, uninterrupted | Stages A to C. Nothing changes (section 5) |
| POS Phase 1 — abstraction layer and Square | **E1** (boundary, simulated provider, Square in its sandbox) and **E2** (Square on a real terminal) |
| POS Phase 2 — Helcim | **EH** (section 15.5), after E2 |
| Future — embedded payments (Finix or similar) | Listed in section 9.11. Not planned, not estimated |

Both providers' official documentation was opened and read for this section. Tags **[F-n]** point to those pages in section 20.

**What reading the documentation changes.**

1. **Two processors is a sound choice for the design.** Two real and quite different APIs keep the boundary honest in a way one real and one simulated provider could not. The cost is about 125–200 founder hours for Helcim itself and 25–45 to make the foundation serve more than one processor (ESTIMATE, section 16), a second terminal model to test, and every drill done twice.
2. **The two are not equal in what they let a third-party till do.** Helcim's hardware API is much thinner than Square's (section 9.3). Four things in the owner's list are not available on it as documented: cancelling a payment from the till; an idempotency key on the request that starts a payment; a partial refund on the day of sale; and the fee for each payment. Tips on the terminal are unconfirmed. Each is designed around below, and none prevents the integration.
3. **"Revenue sharing" means two different things.** With Square the product can add its own fee to each payment — an amount the product sets [F-4]. With Helcim the product receives a share of *Helcim's* profit, on terms Helcim sets, if Helcim approves it as a revenue partner [F-21, F-22]. Whether to take either is a pricing decision (D-7) and is not made here.
4. **Online and in-person are different stages.** Online payment is Stage C's (M-3; requirements Appendix A). In-person is Stage E's. One provider account serves both, through the same boundary (section 9.9).
5. **Embedded payments is a different business.** The product would stand in the money flow: it would board merchants, answer for their chargebacks and carry regulatory duties. The design leaves it possible and builds nothing for it (section 9.11).

### 9.2 Principles

1. **The product never receives a card number.** In person, the terminal takes the card and speaks to the provider; "sensitive card information stays on the device" (Helcim [F-12]); Square's terminal "ensures PCI compliance" [F-1]. Online, the card is typed into the provider's own fields — Square's Web Payments SDK returns a single-use token [F-9]; HelcimPay.js runs in an iFrame, for which Helcim asks the merchant only for the shortest PCI questionnaire, SAQ-A [F-23]. The product stores a brand and the last four digits for receipts, and nothing else about a card.
2. **The product's own compliance position is still not established.** Neither provider's pages say what a third-party till that drives their terminals must itself validate. This goes to each provider's support and into Q-006 before any real payment (PA-3).
3. **The restaurant is the merchant.** It holds its own Square or Helcim account; money goes from the customer to the restaurant. The product does not hold or pass on money. This is implied by the owner's decision and is still D-1 in the brief (PC-6).
4. **Money rules live in the engine.** What is owed, what is paid, whether a refund is allowed — decided from our own records, in whole cents, in one transaction. A provider is asked to move money. It is never asked what a check owes.
5. **Everything outside the adapters is provider-blind.** Orders, checks, the till, kitchen screens and reports read tenders and refunds. They never read a provider's name to decide what to do, only a tender's own recorded facts. Loyalty is in the owner's list; the brief excludes it (§10) and this plan does not add it. If it is ever built, the same rule applies.
6. **What a provider cannot do is declared, not faked.** Each adapter states its capabilities (section 9.4). The till shows or hides an action accordingly.
7. **A simulated provider comes first** (the pattern of REQ-085): approve, decline, cancel, time out, answer late, answer twice, answer with a different amount. Every rule is tested against it before a real terminal exists.

### 9.3 What each provider's API allows

Read on 2026-12-18. "Not documented" means not found in the pages read, not that it is impossible.

| | Square | Helcim |
|---|---|---|
| In-person API | Terminal API, with the Devices, Payments and Refunds APIs. "Any device on any operating system" [F-1, F-3] | Payment Hardware API, with the Payment API [F-11, F-12] |
| Terminals it drives | Square Terminal [F-3] | Smart Terminal GEN1 and GEN2; Card Reader GEN3 [F-12] |
| Countries | US, Canada, UK, Australia, Ireland, Spain, France, Japan [SNIPPET, S-19] | US and Canada; the merchant's own currency only [F-14, F-24] |
| How the product gets access | The seller signs in to Square and grants named permissions (OAuth). Access tokens last 30 days; a refresh token renews them and can be revoked [F-8] | A long-lived API token for the merchant's account, sent with every request. It reaches the product by Helcim's webhook when a referred merchant is approved, or is created by the merchant by hand [F-11, F-21] |
| Pairing a terminal | The product asks the Devices API for a code; the seller types it into the terminal. Codes made in Square's dashboard do not work [F-2, S-19] | The terminal is switched to "pairing mode" and shows a four-character code, which the product stores. A "ping" makes the terminal show a message, to prove the link. The code survives sleep and power-off [F-13] |
| Starting a payment | A checkout request with the amount, the device and options (tip screen, receipt screen) [F-1, F-2] | A purchase request with the amount as a decimal number, the device code, and optionally an invoice number [F-14] |
| What the answer means | A checkout object with a state: pending, in progress, completed, cancelled [F-2] | "202 Accepted … does not indicate that the requested action was completed" [F-14] |
| A second request to a busy terminal | Not documented | "does not use a queue … the second request will be discarded" [F-14] |
| Repeat-safe start | Idempotency keys: the same key and content returns the first result [F-5] | **None documented** on the purchase request. Keys exist only on the Payment API, and are forgotten after five minutes [F-14, F-18] |
| Cancelling from the till | Yes, while pending or in progress. If the customer has already paid, it completes [F-2] | **No.** Only the customer or staff on the terminal; the product is told by a "terminalCancel" notification [F-14, F-16] |
| Learning the result | A notification carrying the whole checkout, or by asking for it. "A COMPLETED checkout might not have collected the exact total you requested" — the payment record must be read [F-2] | A notification carrying only an identifier and a type; the product must then fetch the transaction [F-16] |
| Finding a payment whose result never arrived | Ask for the checkout by its identifier; search by terminal, time and state. Checkouts are deleted after 30 days; the payment record is permanent [F-1, F-2] | List transactions filtered by invoice number [F-26] — so every attempt must carry its own unique invoice number |
| Notifications | One subscription for the product. Signed. Retried for up to 24 hours. May arrive twice or out of order; each carries an event identifier [F-6] | Switched on **by hand in each merchant's Helcim account**, with a delivery address and a per-merchant secret. Signed. Retried for about a day [F-16] |
| Tips | A tip screen on the terminal, set per checkout [F-1] | No tip field on the request [F-14]. Whether the terminal's own tip screen appears in pairing mode is not documented [SNIPPET, S-21] |
| Amount changed by the terminal | By a tip [F-2] | By "Fee Saver", Helcim's surcharge, if the merchant has it on [F-13, F-17] |
| Split tender | Not inside one checkout; the till sends several [F-1] | Several purchases. A check that declines the same card, name and amount within five minutes is documented for the API and HelcimPay.js; hardware is not mentioned [F-18] |
| Refund, credit card | Refunds API: full or partial, up to 20 per payment, within a year; the refund is pending, then completed, failed or rejected [F-7] | Payment API: full or partial, **only once the day's batch has closed**. Before that, only a "reverse" of the full amount [F-19] |
| Refund, Canadian debit (Interac) | On the terminal, card present [F-1] | On the terminal, card present, after the batch has closed [F-15] |
| Fee for each payment | A total fee on the payment record; no breakdown [F-4] | Not documented in the transaction record |
| Money for the product | An application fee on each payment, up to 90% of it; needs an extra permission; paid into the developer's own Square account; tax reporting applies [F-2, F-4] | A share of Helcim's net revenue, paid by Helcim, counted only on requests that carry the partner's token; "will not have the functionality to retroactively reconcile" [F-21, F-22] |
| Approval needed | None found to use the APIs. A keyword scan of the developer terms found no clause against a competing till; the terms were not read in full [F-10] | To earn revenue: yes — Helcim approves partners "in its sole discretion", and a partner "may be a Non-Revenue Partner". To integrate at all: a developer test account, asked for by email [F-17, F-22] |
| Testing | A sandbox with fixed test terminals for set outcomes; no physical terminal in the sandbox [F-1] | No simulated terminal: a real device on a test account, bought or lent for three months. Declines are produced by the cents of the amount [F-17] |
| Request limits | Not read | Per merchant: 5 at once, 100 a minute, 3,000 an hour [F-20] |
| Working without the internet | No, for a third-party till [SNIPPET, S-1] | Not documented [SNIPPET, S-22] |

### 9.4 The boundary

One port, in the engine's own terms. An adapter per provider implements it; the simulated provider is a third. Amounts cross it in whole cents; an adapter converts (Helcim takes decimals).

| Group | Operation | Notes |
|---|---|---|
| Account | Begin connecting; finish connecting; renew credentials; disconnect | Square: OAuth. Helcim: referral and webhook, or a pasted token |
| Terminals | List; pair; check that one is reachable | Square: device code. Helcim: stored code and ping |
| In person | Start a card payment on a terminal; ask its state; cancel it | Cancel only where the adapter declares it can |
| Online | Prepare a payment for the provider's own card fields; confirm it | Stage C. Section 9.9 |
| Refunds | Refund all or part of a payment; ask a refund's state | Always against the account that took the payment |
| Notifications | Check a message's signature; turn it into "look at payment X" | The message is never believed for an amount: the adapter then asks the provider |
| Reconciliation | List the provider's payments and refunds for a day; fees where reported | Section 9.8 |

**Capabilities an adapter declares.** Cancel from the till · tip collected on the terminal · the terminal may change the amount · partial refund before settlement · refund needs the card present · fee reported per payment · platform fee per payment · a simulated terminal exists. The engine and the till read these; they never ask "is this Square?".

**The alternative considered.** A "lowest common denominator" boundary — only what both providers can do — would be simpler and would throw away Square's cancel and tip screen for every restaurant. A boundary that exposed each provider's own objects would leak provider logic into the till. Declared capabilities sit between the two: one more small table to maintain, and each new provider is a new adapter plus a row of answers.

**When it would be outgrown.** A provider whose terminal must be driven from the device itself, not from a server — Stripe's offline mode, for example (section 8.6). That would be a client decision first (section 7.3), and only then an adapter.

### 9.5 A card payment, step by step

```mermaid
stateDiagram-v2
  [*] --> Requested: staff choose Card
  Requested --> InProgress: provider accepted the request
  Requested --> Failed: provider refused the request
  InProgress --> Approved: provider reports completed
  InProgress --> Declined: provider reports declined
  InProgress --> Cancelled: staff or customer cancelled
  InProgress --> Unknown: no answer within the wait
  Unknown --> Approved: provider asked, completed
  Unknown --> Declined: provider asked, not completed
  Unknown --> Cancelled: provider asked, cancelled
  Approved --> [*]
  Declined --> [*]
  Cancelled --> [*]
  Failed --> [*]
```

1. Staff choose Card. The engine records a payment *attempt* with its own unique label, in a committed transaction, **before** anything is sent.
2. **One attempt per terminal at a time**, enforced by the database. A terminal that is busy cannot be sent a second request by any till. This matters most for Helcim, which silently discards one.
3. The adapter sends the request carrying the label: as Square's idempotency key and reference; as Helcim's invoice number.
4. The terminal shows the amount; the customer pays or cancels.
5. The result arrives two ways — the provider's notification, and the till asking — whichever is first. Both lead to one command that reads the payment from the provider and applies it once.
6. **The amount approved is read, never assumed.** A tip or a surcharge can make it differ from the amount requested. The tender stores what was requested, what was approved, the tip and any surcharge as separate figures.
7. **Unknown is a state of its own.** While an attempt is unknown, the check cannot be closed, the terminal takes no new request, and the till says so in plain words. A timed job keeps asking the provider. A person may settle it by hand only with an override, which is recorded.
8. On approval the tender is recorded, and if the check is now fully paid it closes — all in one transaction.

**How "unknown" is settled, per provider.**

| | Square | Helcim |
|---|---|---|
| Safe to send the same request again | Yes — the idempotency key returns the first result [F-5] | **No.** There is no key. The request is never repeated; the product looks instead |
| How the product looks | Asks for the checkout by its identifier [F-2] | Lists transactions with the attempt's invoice number [F-26] |
| "Not paid" is certain when | The checkout is cancelled, or cancelling it succeeds | A cancel notification arrives, or a declined transaction is found. If nothing is found, it is **not** certain: the customer may still be at the terminal |
| So the till | Offers Cancel | Says "finish or cancel on the terminal", keeps looking, and after a set wait lets a manager settle it by hand |

Open for Helcim's support before EH is specified (PA-13): what a cancel notification carries that ties it to a request; how long the terminal waits; whether a request's state can be asked directly.

This is the rule the product already follows for carts — after an unknown outcome, find out; never repeat blindly (api.md §5) — applied to money.

### 9.6 Accounts, onboarding, credentials, and changing processor

- **A provider account** is one restaurant's connection to one provider: which provider, the merchant and location identifiers, the encrypted credentials, the notification secret, and a state.

```mermaid
stateDiagram-v2
  [*] --> Connecting
  Connecting --> AwaitingApproval: provider must approve the merchant
  Connecting --> Active: access granted
  AwaitingApproval --> Active: approved
  AwaitingApproval --> Refused: declined
  Active --> RefundsOnly: restaurant switched processor
  Active --> Suspended: access revoked or failing
  Suspended --> Active: reconnected
  RefundsOnly --> Archived: refund window passed
  Refused --> [*]
  Archived --> [*]
```

- **Square onboarding.** An existing Square seller signs in to Square and grants the product the permissions it needs — payments read and write, device codes, and the fee permission only if a fee is ever charged [F-2, F-8]. The product never sees the seller's password. A timed job renews the 30-day token well before it lapses; a failure raises an alert and moves the account to Suspended.
- **Helcim onboarding.** Two routes. *Referred:* the restaurant registers with Helcim through the product's partner link, which carries the product's own identifier for that restaurant; Helcim reviews the business and, on approval, sends the product that merchant's API token by signed webhook [F-21]. *Already a Helcim merchant:* the restaurant creates an API token in its Helcim account and enters it once. In both, a manager must also switch on webhooks in the Helcim account and enter the delivery address the product shows, and the product stores the secret Helcim shows [F-16]. **There is no sandbox for referrals: a test registration creates a real Helcim account** [F-21].
- **Credentials.** Encrypted with a key held outside the database; never logged, never in an error, never in a record sent to a hub, never shown again after entry. Least privilege: only the permissions above for Square; for Helcim, a token limited to taking and refunding payments if Helcim allows it — the token Helcim generates for a referred merchant has "read / write permissions and admin processing privileges" [F-21], which is more than the product needs (PA-15).
- **One address for each merchant's notifications.** Square sends all sellers' notifications to one address and names the merchant inside. Helcim sends each merchant's to the address that merchant entered, so the product gives each restaurant its own unguessable address, and checks every message against that restaurant's secret.
- **Set per restaurant.** A restaurant has one account marked "takes in-person payments" and one marked "takes online payments". They may be the same.
- **Changing processor loses nothing.** Tenders, refunds and attempts are the product's own records, each naming the account it was taken on. Switching means: connect the new account; pair the new terminals; move the "takes payments" mark at the start of a business day. The old account becomes **refunds only** — its credentials are kept so that a refund still goes "through the original payment provider" — and is archived once its refund window has passed (a year on Square [F-7]). Reports read the product's records and are unaffected. What does not move: saved cards, and the old provider's own reports.

### 9.7 Tenders, tips, splits, refunds, cash, reconciliation

| Topic | Design at planning depth |
|---|---|
| Cash | A tender recorded at once, with the amount handed over and the change. A movement is written to the open drawer session in the same transaction. No session open → no cash tender. Not sent to any provider |
| Card and contactless | One attempt on one terminal (section 9.5). Tap, chip and phone wallets are the terminal's business; the tender records which was used when the provider reports it |
| External card | A card taken on a terminal the product does not drive, recorded with a reference typed by staff. For outages and for a restaurant between processors |
| Split tenders | A check has many tenders; it closes when they sum exactly to what is owed. One checkout or purchase per share [F-1]. Splitting evenly gives the odd cent to the first share, by rule. Two equal shares on one card within five minutes may be declined on Helcim [F-18] — to be tested on hardware (PA-18) |
| Split checks | By item or by seat: lines move to a new check before payment. An order's lines never change; only which check bills them |
| Tips | Stored as their own amount on the tender; never part of sales or tax. Where the adapter declares "tip on the terminal" (Square), the customer adds it there and the product reads it back. Otherwise the tip is entered on the till first and included in the amount sent |
| Surcharges | Not planned. A terminal that adds one (Helcim's Fee Saver) changes the amount; the first Helcim version asks for it to be off. Card surcharging is restricted by law in some places — Q-006 |
| Refunds | A new record pointing at the original tender, for an amount up to what remains un-refunded; a named person and a reason; above a set amount, an override. Always sent to the account that took the payment. States: requested → waiting → completed or failed. A failed card refund is shown, and can be given in cash instead [F-7] |
| Refund timing | Square: at once [F-7]. Helcim: a full refund on the day is a reverse; a **partial** refund on the day waits for the batch to close, and the product sends it then by itself, telling staff "will be refunded tonight" [F-19]. The product never forces a batch to settle |
| Voids | Before payment: a void record on a line or a check, with person and reason. After payment: a refund, never a void |
| Cancelling | Before the customer has paid: from the till where the adapter can; otherwise on the terminal. After: a refund |
| Disputes | Shown from the provider; handled by the restaurant with the provider |
| Testing | Section 14 |

### 9.8 Reconciliation, fees, effective rate and platform revenue

Three kinds of figure, kept apart from each other and from sales.

| Figure | What it is | Where it comes from |
|---|---|---|
| **Reconciliation differences** | Our tenders and refunds against the provider's, by reference and amount, each day and per account. Three lists: ours without theirs, theirs without ours, amounts that differ. Expected length of each: 0 | Helcim lists transactions by date [F-26]; Square searches checkouts by time [F-2] |
| **Processing fee** | What the provider charged the restaurant | Square: a total per payment, which may arrive after the payment [F-4]. Helcim: not per payment in the pages read; with interchange-plus the true cost is known only after settlement, so it is taken from the statement, by period (PA-14) |
| **Effective rate** | Fees ÷ card sales over a period, per account — the one number that lets a restaurant compare processors | Worked out from the two rows above; shown as "not reported" where fees are missing, never guessed |
| **Platform revenue** | What the product earned from payments. *Potential* until the owner decides to take it (D-7) | Square: the fee the product set on each payment, recorded on the tender [F-4]. Helcim: a monthly figure from Helcim's statement; the product records only whether each request carried its partner token and was accepted — Helcim returns a header saying so [F-21] |

A fee is never subtracted from sales or from a check. Reports show sales, then tips, then fees and revenue in their own section.

### 9.9 Online payments (Stage C)

The same account and the same boundary. The card is typed into the provider's own fields in the diner's browser.

| | Square | Helcim |
|---|---|---|
| How | The Web Payments SDK renders the card form and returns a single-use token; the server charges it through the Payments API with an idempotency key [F-5, F-9] | The server opens a checkout session and receives two tokens, valid for 60 minutes; the browser shows the HelcimPay.js iFrame; the server then validates the answer [F-24, S-24] |
| Wallets | Not read | Google Pay only is documented [F-24] |
| Conditions | A secure (HTTPS) page and a content security policy [F-9] | The site must be allowed in the merchant's Helcim account; local addresses are not supported by default [F-24, S-24] |

Two consequences for Stage C, recorded now and decided there: an online payment page cannot be exercised from the isolated Stage A set-up without each provider's test arrangements; and the rule that the assistant never takes a card number (brief §10) is unaffected, because the assistant hands over to the same provider fields.

### 9.10 Requirements at planning depth

The owner's list of 2026-12-18, turned into testable statements. Local identifiers; they become `REQ-###` when a sub-phase is taken up.

| ID | Statement | Acceptance (planning depth) |
|---|---|---|
| PY-1 | One boundary; an adapter per provider | No code outside an adapter names a provider — checked by the import rule (ADR-0002). The full test suite passes against the simulated provider with no adapter loaded |
| PY-2 | Processor set per restaurant or location | Two restaurants in one test run, one on each provider: each one's payments reach only its own account |
| PY-3 | Cash, card, contactless, tips, split payments | Each tender type recorded with its own amounts; a check closes only when paid exactly |
| PY-4 | Cancellation | Where the adapter can cancel, a cancelled attempt never charges. Where it cannot, the till says so and offers no Cancel button |
| PY-5 | Partial and full refunds through the original provider | A refund reaches the account that took the payment, even after the restaurant has switched. Refunds never exceed the tender, under two at once |
| PY-6 | No duplicate payment | For each provider: the reply is dropped after the provider accepts; the notification arrives twice; two tills pay one check. In every case the customer is charged once and the check is paid once |
| PY-7 | Notifications verified | A message with a wrong signature, an old timestamp or a repeated identifier changes nothing |
| PY-8 | Provider-independent history | A report for a period that spans a change of processor shows every tender and refund once, with one set of totals |
| PY-9 | Fees, effective rate and platform revenue kept separate | None appears in sales, tax or tips. A missing fee shows "not reported" |
| PY-10 | Secure onboarding and credentials | No credential appears in any log, error, export or hub record — tested by planting a marked value. A revoked or expired credential suspends the account and alerts the founder |
| PY-11 | Changing processor | The drill of section 18.3 passes: no record lost, old refunds still work, reports unchanged |
| PY-12 | Terminal replacement | A failed terminal is replaced and taking payments in under ten minutes (p), by following the runbook; its history stays |
| PY-13 | No raw card data | No field, log or message holds a card number, expiry or security code — checked by a scan of the schema and of a day's logs |
| PY-14 | Daily reconciliation | Section 9.8's three lists are empty on a clean day, per account; a planted difference is reported |

### 9.11 Later providers, and embedded payments

| Provider | Fit with the boundary | What would be new |
|---|---|---|
| Stripe Terminal | Its server-driven mode has the same shape: start on a reader, cancel, notifications, idempotency keys [SNIPPET, S-4] | An adapter. Offline card payments would need its mobile SDK, which is a client decision (section 7.3) |
| CardPointe | Not researched | — |
| Finix and other embedded providers | The payment operations fit. The **account** side differs: the product would create and board the merchant, not connect to an account the merchant already holds [SNIPPET, S-23] | Underwriting and identity checks, payout handling, chargeback liability, and legal duties that go with standing in the money flow |

The provider-account state machine of section 9.6 already has "awaiting approval", and an account does not assume who created it. That is the whole of what is done for embedded payments now. **White-label processing and a share of processing revenue are business decisions with legal weight** (D-7, Q-006): nothing here should be read as a plan to become a payment facilitator.

### 9.12 Costs to the restaurant

| | Square | Helcim |
|---|---|---|
| Terminal | $299 [SNIPPET, S-10] | Smart Terminal $349, or 12 payments of $32; Card Reader $199 [F-25] |
| Monthly fee | $0 on the free plan [SNIPPET, S-10] | $0 [SNIPPET, S-20] |
| In-person rate | 2.6% + 15¢, flat, on the free plan [SNIPPET, S-10] | Interchange plus a margin that falls with volume — reported as 0.40% + 8¢ at the lowest tier; Helcim's own pages quote an average near 1.8% + 8¢ [SNIPPET, S-20] |
| Chargeback | Not read | $15, refunded if the merchant wins [F-25] |

These are the restaurant's costs, not the product's. They are the reason for offering both: a restaurant already on Square keeps its account; a restaurant that wants a lower rate has somewhere to go.

## 10. Data: proposed entities

Planning depth only. Names are working names. `database-architect` writes the real model per sub-phase, and every table follows the approved conventions: owned by a restaurant, composite keys, whole cents, appended history protected by a refusing trigger (data model §2, §5.2, §8).

### 10.1 The central idea: the check

```mermaid
erDiagram
  RESTAURANT ||--o{ REGISTER : has
  RESTAURANT ||--o{ DEVICE : pairs
  RESTAURANT ||--o{ STAFF_ASSIGNMENT : employs
  STAFF_MEMBER ||--o{ STAFF_ASSIGNMENT : works_at
  RESTAURANT ||--o{ DINING_TABLE : has
  RESTAURANT ||--o{ CHECK : owns
  DINING_TABLE |o--o{ CHECK : seats
  CHECK ||--|{ ORDER : groups
  ORDER ||--|{ ORDER_LINE : contains
  CHECK ||--o{ CHECK_ADJUSTMENT : carries
  CHECK ||--o{ TENDER : paid_by
  TENDER |o--o| PAYMENT_ATTEMPT : results_from
  TENDER ||--o{ REFUND : reversed_by
  REGISTER ||--o{ DRAWER_SESSION : opens
  DRAWER_SESSION ||--o{ CASH_MOVEMENT : records
  TENDER |o--o| CASH_MOVEMENT : moves
  ORDER ||--o{ KITCHEN_TICKET : sends
  KITCHEN_TICKET ||--|{ KITCHEN_TICKET_ITEM : lists
  KITCHEN_STATION ||--o{ KITCHEN_TICKET : receives
  PRINTER ||--o{ PRINT_JOB : prints
  STAFF_MEMBER ||--o{ OVERRIDE : approves
  RESTAURANT ||--o{ PROVIDER_ACCOUNT : connects
  PROVIDER_ACCOUNT ||--o{ CARD_TERMINAL : drives
  PROVIDER_ACCOUNT ||--o{ TENDER : took
  CARD_TERMINAL ||--o{ PAYMENT_ATTEMPT : runs
  TENDER ||--o{ PROCESSING_FEE : cost
```

- **An order stays what it is today**: created once from a confirmed cart, never changed. At a table, each round sent to the kitchen is one order.
- **A check** is what is owed. It groups one or more orders, carries adjustments and tenders, and has its own life: open → closed (paid exactly) or voided. A pickup order from the website gets a check of its own with one order in it.
- **"Modifying an order"** becomes: before it is sent, change the cart (as now); after it is sent, add a further order to the check, or void a line with a record. The kitchen is told of both.
- **Why not make orders editable instead?** It is simpler to imagine and worse to live with. Every guarantee the product has — an order is exactly what was confirmed, created once (G-10); its history cannot be altered (ADR-0013) — would need an exception. A till's audit trail wants the opposite: nothing disappears. The cost of the check model is one more table to join in every report.
- **When it would be outgrown:** it is the model large tills use; the pressure will come from reports being slow, which is solved by summaries, not by a different model.

### 10.2 Entities by sub-phase

| Entity | Holds | Notes | Phase |
|---|---|---|---|
| Staff member; staff assignment | A person; their role and PIN at one restaurant | PINs stored only as a slow, salted hash; a short PIN identifies a person *on an already-trusted device*, not from the internet | Stage C / E1 |
| Role; permission | What a role may do | A fixed list of permissions in code; roles as data | E1 |
| Device; register | A paired screen or printer; a till position | A device holds a long random credential issued at pairing; revocable | E1 |
| Check | Owner restaurant, type, table, opened by, state, totals as stored facts | Totals are stored when it closes and re-derivable from its parts; a check proves the two agree | E1 |
| Check adjustment | A discount, service charge, free item, or void, with person and reason | Appended; never edited | E1 |
| Provider account | One restaurant's connection to one processor: which one, merchant and location identifiers, encrypted credentials, notification secret, state, which kinds of payment it takes | States of section 9.6. Credentials in a separate, tightly restricted table. Never deleted while a tender refers to it | E1 |
| Card terminal | A provider's device: its account, the provider's identifier or code for it, the register it serves, state | Retired, never deleted. At most one unfinished attempt each | E1 |
| Tender | Method; amount requested and approved; tip; surcharge; change given; the provider account and the provider's reference; card brand and last four digits | Appended. No other card detail, ever | E1 |
| Payment attempt | One try at a card payment on one terminal, and each change of its state | Unique label per attempt, sent to the provider as its key or invoice number; states of section 9.5 | E1 |
| Provider notification | Each message received: provider, its identifier, when received, when acted on | The identifier is unique per provider, so a repeat is ignored | E1 |
| Refund | Which tender, amount, person, reason, state, provider reference | Sum of refunds ≤ tender, enforced under a lock. Sent to the tender's own provider account. May wait for settlement (section 9.7) | E2 |
| Processing fee; platform revenue | What the provider charged, per tender where reported or per period; what the product earned, per tender or per period | Never part of sales. "Not reported" is a recorded fact, not a zero | E2 |
| Drawer session; cash movement | Opening float, closing count, variance; each movement in or out | One open session per register | E2 |
| Tax category; order tax line | Which rate an item carries; tax per rate per order | Replaces the single rate when needed | E1 |
| Kitchen station; kitchen ticket; ticket item | Where an item is cooked; what was sent; item progress | Routing by item category | E2 basic, E4 full |
| Printer; print job | A printer and its address token; a job, its kind (drawer, receipt, kitchen ticket), its state and its attempts | Section 7.7. A job is handed over once | E1 |
| Override | Who approved what, for whom, when, why | Appended | E1 |
| Business day | The trading day a sale belongs to | Opened and closed explicitly | E2 |
| Customer | Name, keyed fingerprint of phone, consent facts | Privacy rules first (section 12) | E2 (Should) |
| Dining table; seat; floor section | Layout and status | — | E4 |
| Origin | One database that creates records: the cloud, or one hub installation, with its identity and state (active, retired) | A replacement hub is a new origin (HB-5) | E3 |
| Outbox record; origin counter | A record of a change, with its durable identifier and its number; the counter that issues the numbers, a table row and not a database sequence | Written in the change's own transaction, numbered without holes (SY-1, SY-3). Never deleted | E3 |
| Applied record; stream position | Each record received, by identifier and by origin and number; the last unbroken number applied | Unique on both. The position moves only with the record's effect (SY-5) | E3 |
| Write mode | Hub mode or cloud mode for a restaurant, with its epoch, who changed it and why | The epoch only rises (HB-2). Every in-store record names the epoch it was written under | E3 |
| Late record; set-aside record; gap declaration | A record from an earlier epoch; a record that could not be applied; a manager's statement of a lost period | Never deleted. Each stays on the integrity report until settled | E3 |
| Module switch | Which modules a restaurant has on | — | E1 |

### 10.3 Financial integrity rules

Each becomes a database constraint or a tested engine rule, and one check command reports every breach (the pattern of REQ-081). Expected count of each: 0.

1. A closed check's tenders, less refunds, equal what it owes — exactly.
2. What a check owes equals its orders' lines, plus tax, plus service charges, less discounts — exactly, in cents.
3. No tender, refund, adjustment or cash movement is ever changed or deleted.
4. A payment attempt reaches one final state, once.
5. Refunds against a tender never exceed it.
6. A drawer session's expected cash equals its float plus its movements; the variance is what was counted minus that.
7. Every override names two people: who asked and who approved.
8. Every record names its restaurant, and no record refers to another restaurant's.
9. Every card tender names one provider account, and every refund of it names the same account.
10. A terminal has at most one unfinished payment attempt.
11. A restaurant has at most one account taking in-person payments and one taking online payments at a time.
12. A tender's approved amount equals its share of the check plus its tip plus its surcharge.
13. Within one origin, record numbers have no holes.
14. Every in-store record names the epoch it was written under, and none is applied as normal from a writer that did not hold that epoch.
15. Every drawer opening has a recorded reason and a named person.
16. No late or set-aside record is left unsettled without appearing on this report.

## 11. APIs and record contracts

Outline only; `software-architect` writes the contracts per sub-phase in [api.md](api.md)'s conventions (JSON over HTTP, typed outcomes, structured errors — ADR-0011).

### 11.1 API groups

| Group | For | Examples of commands | Authentication |
|---|---|---|---|
| `/api/register/…` | The till | Open a ticket; add, change, remove a line; hold; send; open, split, merge, void a check; add a tender; start, cancel, ask a card payment; refund; open, count, close a drawer session; paid in, paid out; no-sale | Paired device **and** signed-in staff member |
| `/api/kitchen/…` | Kitchen screens | List tickets for a station; start, ready, bump, recall an item or ticket | Paired device |
| `/api/print/…` | Printers | Ask for the next job; report a result | A secret token in the printer's address, one per printer |
| `/api/provider/…` | Payment providers | Receive a notification. One address for Square; one unguessable address per restaurant for Helcim (section 9.6) | The provider's signature on each message, a recent timestamp, and an identifier not seen before |
| `/api/manage/…` | Managers | Menu, staff, devices, tables, reports, day close; connect or disconnect a processor account; pair, test and retire a card terminal; choose which account takes payments | Signed-in staff member with the permission |
| `/api/hub/…` | A store hub (E3) | State positions and the epoch; deliver numbered records in order; fetch reference data (section 8.7) | Mutual credentials issued at installation |
| `/api/stream/…` | All screens | The existing tick, with channels for register and kitchen | As the screen's own group |

**Two rules that differ from the diner API, and why.**

- **Money commands carry an idempotency key.** The diner API has none, on purpose: a cart command that may or may not have happened is harmless to look up (api.md §5). A tender is not — "did the customer pay?" must have one answer when a till retries after a dropped connection. The key is stored with the result, and a repeat returns that result.
- **Every command names the actor.** The engine already records who caused each change (NFR-030); the register adapter supplies a real staff identity and device in place of the fixed word "staff".

### 11.2 Record contracts ("events")

The owner asked for event contracts. The recommendation is to define them as **records appended in the same transaction as the change they describe** — not as messages on a broker. They serve three readers: hub delivery (E3), reports, and any later integration (F-6).

Envelope, the same for every type: a durable unique identifier; the restaurant; the origin (the cloud, or one hub installation); a number within that origin, with no holes; the epoch it was written under; the type; a schema version; the time by the origin's clock, for display only; the actor (staff member and device); the payload. Delivery follows the rules of section 8.7.

| Type | Payload carries | First needed |
|---|---|---|
| `check.opened`, `check.closed`, `check.voided` | Check reference, type, table, totals | E3 |
| `order.created` | The order as stored: lines, options, prices, tax, menu revision | E3 |
| `order.status_changed` | Order reference, from, to, reason | E3 |
| `adjustment.recorded` | Kind, amount, reason, approver | E3 |
| `tender.recorded`, `refund.recorded` | Method, amounts, the provider account's reference and the provider's own reference. Never a credential | E3 |
| `payment.attempt_changed` | Attempt label, state, provider reference | E3 |
| `drawer.opened`, `drawer.movement`, `drawer.closed` | Session, amounts, counts, variance | E3 |
| `kitchen.item_changed` | Ticket, item, state | E3 |
| `menu.version_published` | A whole menu version (cloud → hub) | E3 |

Rules: a type's payload only ever gains optional fields within a version; a receiver ignores fields it does not know; a breaking change is a new version, and both are accepted for a stated period. None of this is built before a reader exists.

## 12. Security and reliability

`security-architect` owns the real design in [security.md](security.md); these are the controls Stage E must add, with the reason for each.

| Area | Control | Why |
|---|---|---|
| Device authentication | A device is paired once by a manager, using a short code shown on the device, and then holds a long random credential that can be revoked | A PIN alone must never work from an unknown device on the internet |
| Staff authentication | Managers: full sign-in with a password and a second factor. Counter staff: a PIN on a paired device, with lock-out after repeated failures and an automatic lock after inactivity | Speed at the counter without making a four-digit PIN an internet password |
| Authorisation | Every command checks a named permission in the engine, not in the screen. Default deny | A hidden button is not a control |
| Overrides | A manager's PIN on the same till approves one named action. The record holds both people, the action and the reason | The owner's "manager overrides" with an audit trail |
| Audit trail | Voids, refunds, discounts, no-sales, price changes, drawer counts, overrides and sign-ins are appended records the application's database role cannot change (the pattern of ADR-0013) | Most till fraud is voids, refunds and no-sales by insiders |
| Restaurant separation | Enforced in the database before a second real restaurant (section 7.6); the second-restaurant fixture already in every test run proves it | One restaurant must never see another's sales |
| Card data | Never received, stored, logged or typed (section 9.2). No field anywhere accepts a card number | Keeps PCI scope as small as it can be; confirm under Q-006 |
| Provider credentials | Square: the seller's own sign-in, the fewest permissions, tokens renewed by a timed job. Helcim: a long-lived API token. Both encrypted with a key kept outside the database, readable only by the payment adapters, never logged, never sent to a hub, never shown after entry; a restaurant can revoke at the provider at any time (section 9.6) | They can move money. A Helcim token does not expire by itself, so a leak stays useful until someone revokes it |
| Provider notifications | Signature checked against that provider's — and for Helcim that restaurant's — secret; old timestamps refused; repeated identifiers ignored; the amount never taken from the message | Anyone can post to a public address |
| Encryption | HTTPS everywhere (the owner's rule for production). Database and backups encrypted at rest by the host. A hub's disk encrypted | — |
| Backups | Automatic, daily at least, with point-in-time recovery where the host offers it. **An independent, encrypted copy** is kept outside the hosting account, with a key the host does not hold. **A restore is practised before any pilot and on a schedule**, timed and written up (section 8.8) | A backup that has never been restored is a hope. A backup held only by the host is lost with the account |
| Hub storage | Two mirrored, encrypted disks, **and an independent encrypted backup of unsent records on separate storage**. The founder holds both keys, apart from the hub. A hub is never restarted from a copy of itself: a restore recovers its unsent records into the cloud, and the replacement is a new origin (section 8.8) | Mirroring covers one failed disk. It does not cover a fault that reaches both |
| Updates | The cloud updates with schema changes that the old and the new version can both run against. A hub updates itself only outside service hours, keeps the previous version, and returns to it if a health check fails | A till that updates itself at 7 pm on a Friday is a lost service |
| Monitoring | Is the service up; is each restaurant's till, printer and terminal heard from; payments stuck in "unknown"; failed print jobs; failed backups. Alerts to the founder | G-5: the restaurant runs without continuous founder help, which needs the founder to know first |
| Customer data | A customer record needs a stated purpose, retention and deletion; marketing use waits for Q-002 and Q-004 | The brief's standing rule on consent |
| Recovery | Each device is replaceable in minutes: a till is a browser and a pairing code; a printer is one address; a terminal is re-paired with the provider. A hub is the exception: its unsent records are protected as section 8.8 describes | No state lives on a till, a printer or a terminal |

## 13. Hardware

### 13.1 What to standardise, and what to leave free

| Device | Recommendation | Reason |
|---|---|---|
| Screens (till, kitchen, manager) | **Leave free.** Any tablet, PC or all-in-one terminal with a current browser | The till is a web page. This is where "hardware-independent" is true and costs nothing |
| Receipt printer | **Standardise on one model** that fetches its own jobs, on a network cable | Every printer model is its own test of paper width, cutter, drawer port and status reporting |
| Kitchen printer | One impact model that fetches its own jobs; or a kitchen screen instead | Thermal paper blackens near heat |
| Cash drawer | Any standard printer-driven drawer | It is opened by the printer |
| Card terminal | The terminal of the restaurant's processor: Square Terminal, or a Helcim Smart Terminal. The $199 Helcim Card Reader only after the checks of section 13.5 | Sections 13.4 and 13.5 |
| Scanner | Any USB scanner that types like a keyboard | Only if the restaurant sells packaged goods |

**Connections.** Network cable for everything that does not move (printers, fixed tills, hub). Wi-Fi for tablets carried around and for the card terminal if it must move. USB only between scanner and till, and drawer and printer. **Bluetooth is avoided**: pairings drop, and a browser cannot rely on them.

### 13.2 Prices found

Retail listings seen in search summaries on 2026-12-18. They move; none is a quotation.

| Item | Price | Tag |
|---|---|---|
| Square Terminal | $299 | [SNIPPET, S-10] |
| Helcim Smart Terminal | $349, or 12 monthly payments of $32 | [F-25] |
| Helcim Card Reader (3rd generation) | $199 | [F-25] |
| Stripe BBPOS WisePOS E reader | $249 (reseller listing); no official US price found for the S700 | [SNIPPET, S-15] |
| Star mC-Print3 receipt printer | $388–$424 | [SNIPPET, S-7] |
| Star TSP143IV receipt printer (listing names CloudPRNT) | $365 | [SNIPPET, S-7] |
| Epson TM-m30III receipt printer | $435–$482 list price | [SNIPPET, S-7] |
| Epson TM-T88VII receipt printer | $606 list price, configuration unclear | [SNIPPET, S-7] |
| Star SP742 kitchen impact printer, CloudPRNT model | $430–$505 | [SNIPPET, S-8] |
| Epson TM-U220B kitchen impact printer | about $430. Whether it can fetch its own jobs was not confirmed | [SNIPPET, S-8] |
| Cash drawer, 16-inch, printer-driven (APG Vasario) | $139–$257 | [SNIPPET, S-16] |
| Android tablet (Samsung Galaxy Tab A11+) | $250 list price | [SNIPPET, S-17] |
| iPad, 11-inch | $349 in one source, $449 in another | [SNIPPET, S-17] — conflicting |
| All-in-one 15.6-inch touch terminal | $520–$1,230 | [SNIPPET, S-18] |
| Mini PC (Intel N150, 16 GB), for a hub | about $190 | [SNIPPET, S-14] |
| Router with cellular backup | $129–$800 | [SNIPPET, S-13] |
| Cellular backup plan | $10–$35 a month | [SNIPPET, S-13] |
| Tablet stand; battery backup (UPS); USB scanner | $30–$100; $80–$200; $30–$80 | [NOT VERIFIED] |

### 13.3 Kits (ESTIMATE, summed from the table)

| Kit | Contents | One-time | Monthly |
|---|---|---|---|
| **A — Counter, minimal** | One tablet, receipt printer, cash drawer, card terminal | $1,050–$1,450 | Card fees only |
| **B — Counter with kitchen** | Kit A plus a kitchen printer, or a second tablet as a kitchen screen | $1,300–$1,950 | Card fees only |
| **C — Resilient** (required before a sole-till pilot) | Kit B plus a router with cellular backup and a battery backup | $1,500–$2,950 | $10–$35 |
| **D — Full service** (E4) | One fixed till, two carried tablets, two card terminals, one receipt printer, two kitchen printers, drawer | $2,700–$3,650, plus Kit C's resilience items | $10–$35 |
| Hub (cloud-plus-hub deployments only) | One mini PC with two mirrored disks, separate backup storage and a small battery backup, and a spare | about $190 each [SNIPPET, S-14], plus perhaps $120–$220 for the second disk, the backup storage and the battery [NOT VERIFIED] | — |
| **Founder's development kit** | One receipt printer, one drawer, one Square Terminal; a kitchen printer when E2 starts; a Helcim Smart Terminal for EH, bought or lent by Helcim for three months [F-17] | $800–$1,000; $1,250–$1,500 with the kitchen printer; $349 more if the Helcim terminal is bought; $199 more if a Helcim Card Reader is bought for the checks of section 13.5 | — |

Who buys a restaurant's kit — the restaurant, or the product as part of a price — is a pricing decision (D-7). **Every purchase, and opening any provider account, is a paid commitment or an acceptance of terms and needs the owner's authorisation at the time** (workflow, production and real-world actions). Nothing here authorises one.

Kit prices above use the $299 Square Terminal; with a Helcim Smart Terminal add $50 for each terminal; with a Helcim Card Reader, if it passes the checks of section 13.5, take off $100. **For comparison,** each provider's own till runs on the same terminal with no other hardware. A restaurant will make that comparison (PA-2).

### 13.4 Card terminals: compatibility and replacement

| Question | Square | Helcim |
|---|---|---|
| Which devices the product can drive | Square Terminal [F-3] | Smart Terminal GEN1, GEN2; Card Reader GEN3 [F-12] |
| Tied to | One Square seller account and location | One Helcim merchant account |
| Works with the other processor | No | No |
| Software needed on it | The latest terminal software for some checkout options [F-2] | Pairing mode switched on, on the device; settings are changed in standalone mode [F-13] |
| Its own printer | A paired Square Terminal cannot use an external printer [F-1]. The product's receipts come from the network printer, so this does not matter | Follows the device's own receipt settings [F-13]; set to off so that one receipt prints |
| Replacing a failed one | Sign the new terminal in with a new code from the product; assign it to the register [F-2] | Switch the new device to pairing mode; enter its four-character code; send a ping; assign it to the register [F-13] |
| When the restaurant changes processor | Every card terminal is replaced | Every card terminal is replaced |

**What never needs replacing when a processor changes:** tills, tablets, receipt and kitchen printers, cash drawers, kitchen screens, the network. Only the card terminal belongs to the processor. That is a direct result of keeping the terminal behind the boundary, and worth saying to a restaurant.

**Rules.** A terminal record is retired, never deleted, so old tenders still say where they were taken. A register may have a spare terminal paired in advance. The runbook for replacing a terminal is an E2 deliverable (PY-12).

### 13.5 Helcim Card Reader (3rd generation): a possible lower-cost terminal

Added after the owner's review of 2026-12-18. The reader costs $199 against $349 for the Smart Terminal [F-25]. Helcim lists it as compatible with the Payment Hardware API [F-12]. **It is not the reference Helcim device until the checks below pass.**

**What Helcim's own pages say** [F-27].

| | Card Reader (3rd generation) |
|---|---|
| Screen and cards | 4-inch colour touchscreen. Tap, chip and PIN, phone wallets |
| Connection | Wi-Fi; one page also says mobile data. No cable to the till. "It needs to be online to talk to your account" |
| Power | Battery, charged by USB-C; "designed to last through a full business day" |
| Sleep | "To save battery, the reader will go to sleep after a period of inactivity. It must be in a 'Wake' state to receive a payment" |
| Modes | Standalone is the default. Pairing mode is chosen on the device. "3rd-party POS integrations" are listed under paired mode only |
| Controller | "Designed to pair with one device at a time" |
| Tips | In Helcim's own app the customer is asked for a tip on the reader "if you have tipping enabled". Not stated for a payment started by API |
| Cancelling | "The customer can tap Cancel on the reader's touchscreen at any time before the card is processed." None from the till [F-14] |
| Printer | None. Receipts by email, by text, or from Helcim's app. Not needed: the product prints its own |

**The concern.** It is a battery device built to be carried, and it sleeps. On a counter it has to stay awake, stay in pairing mode and stay on the network through a whole service. A request to a sleeping device is refused as "device not listening" [F-14].

**Checks before it is standardised** (EH-12). Run on a real reader with a Helcim test account.

| # | Check | Passes when |
|---|---|---|
| RD-1 | API compatibility | It pairs, answers a ping, and passes the same adapter test suite as the Smart Terminal with no reader-specific code — or the differences are listed |
| RD-2 | Tipping | PA-12 is answered for the reader. A tip is either taken on the reader and reported apart from the sale, or entered on the till first; the receipt is right either way |
| RD-3 | Cancellation | A cancel on the reader reaches the product, tied to its attempt, within 5 seconds (p). No attempt stays unknown after a cancel. The runbook says what staff do when the customer has walked away |
| RD-4 | Connectivity | 200 payments on the restaurant's Wi-Fi: 99% reach the reader within 3 seconds (p). Wi-Fi dropped in the middle of a payment: no second charge, and the attempt settles. Behaviour on mobile data recorded |
| RD-5 | Sleep and wake | Whether sleep can be switched off on power. If not: a request to a sleeping reader gives a clear message on the till, and the reader is ready within 3 seconds (p) of a touch |
| RD-6 | Recovery | After a power loss, a restart, a software update or an empty battery, it returns to pairing mode by itself — or the runbook restores it in under two minutes. Its device code is unchanged. A payment in flight settles without a second charge |
| RD-7 | A full service | Eight hours (p) on its charger on a counter, 300 payments (p), no request missed |

**The rule.** All seven pass: the reader is offered as the lower-cost Helcim terminal, $150 below the Smart Terminal. Some fail: it is offered with the limits stated, or not at all. Until then every Helcim figure in this plan assumes the Smart Terminal.

## 14. Testing strategy

| Layer | What it proves | How |
|---|---|---|
| Pricing rules | Totals, tax, discounts, splits are exact | A table of worked examples agreed with the owner, and generated cases: any split sums to its total; a refund never exceeds its tender |
| Engine on real PostgreSQL | Rules and constraints hold together | The existing harness (data model §9.6), extended |
| Concurrency | Two tills, one check: no double payment, no lost tender, no over-refund | The existing obligations style (data model §6.12): racing commands, repeated many times |
| Repeated and lost commands | A retry is harmless | Tests that drop the connection after the transaction commits, then retry |
| Payment boundary | Every state of section 9.5, for every adapter | One test suite. Run against the simulated provider on every change; against Square's sandbox, which has test terminals; and against Helcim on a real device with a test account, as a documented manual check, because Helcim has no simulated terminal [F-17] |
| Each adapter's declared capabilities | The till never offers what the provider cannot do | For each capability, a test with it on and with it off |
| Credentials | None leaks | A marked value planted as a credential, then searched for in logs, errors, exports and hub records |
| Print queue | Handed over once; an unknown outcome settled by the rule for its kind; no drawer opens twice | A simulated printer that asks, stalls, fails, prints without confirming, confirms twice, and reports late (section 7.7) |
| Authorisation | Every command against every role; another restaurant's data | A generated matrix; the second-restaurant fixture |
| Financial integrity | The rules of section 10.3 | The check command run after every test run and before every acceptance; each rule also proven against a deliberately broken fixture |
| Migrations | Schema changes apply to empty and to previous versions | Existing validation (TASK-002) |
| Screens | The main journeys | A small number of end-to-end tests; touch targets and layouts checked at the reference sizes |
| Real hardware | Printer, drawer, terminal, scanner | Documented manual checks on the development kit, as the Mac and iPhone checks are today. Not in GitHub Actions |
| Hardware performance | The targets of section 7.7 | 200 timed actions of each kind from the devices' own reports, 20 of each checked by video; 1,000 jobs with replies dropped, power cut, paper out and cable pulled |
| Failure drills | Every row of section 8.5 and every drill of section 8.8 | Performed on the kit, written up, repeated before each pilot |
| A simulated service | Stability over hours | 500 checks over four hours on the kit (provisional), then the integrity check |
| Recovery | A backup restores | A timed restore of the cloud database into an empty system, from the independent copy as well as the host's. A hub's unsent records recovered from its backup alone (drill D7). Before any pilot, and every three months (p) |
| Hub: synchronisation | The rules of section 8.7 | A harness between hub and cloud that drops, repeats, reorders, delays and cuts batches, and stops either side at every point of the crash table. After each of 10,000 generated runs (p): the same records, each once; equal positions; no hole in any numbering; integrity check zero |
| Hub: ownership and recovery | The rules of section 8.8 | Drills D1 to D7. Tests that a device refuses a lower epoch, that a hub stops on a higher one, and that a late record is listed and never merged |
| Both modes | One set of rules | The whole suite run in cloud mode and in hub mode on every change (section 7.8) |

Rules carried over unchanged: tests use fictional data and the provider's test mode; a real-money test is a live payment and needs the owner's authorisation for that test; no check is weakened to pass.

## 15. Sub-phases, backlog and acceptance criteria

Items have local identifiers (`E2-03`). They are not requirements or tasks: when a sub-phase is taken up, they become `REQ-###` and `TASK-###` through the workflow, and the criteria are made exact. Priorities: **M**ust, **S**hould, **C**ould. Values marked (p) are provisional.

### 15.1 Prerequisites — Stage C work the till stands on

Not Stage E work, and not estimated here. Listed so that the dependency is visible.

| # | Prerequisite | Where it lives today |
|---|---|---|
| PR-1 | The product hosted on the internet over HTTPS, with backups and basic monitoring | Architecture §12, Group 5 (undecided) |
| PR-2 | Staff sign-in | NFR-033's gate; NFR-032 (3) |
| PR-3 | Separation between restaurants enforced | ADR-0007, "Revisit when" |
| PR-4 | A real restaurant's menu, tax and hours loaded, and the tax checked against one of its receipts | M-1; the brief's go-live gates |
| PR-5 | Menu and settings edited by staff | M-11, F-9 — needed by E2 |
| PR-6 | Legal answers for payments, pilot terms and customer data | Q-006, Q-007 |
| PR-7 | The decision on online payment in Stage C | D-1, M-3. If Stage C takes online payment, the check and tender model (E1-01, E1-06) is built then, and E1 shrinks |

### 15.2 The gate before E1

Stage E starts when the owner decides it does, on customer evidence, as the brief requires of Stages C and D. Proposed signals (R; the numbers are the owner's to set):

1. Stage C's first restaurant has taken real orders for at least four weeks.
2. At least five restaurants have been asked the till questions of section 19.3, and at least two would run this till beside their own for a trial.
3. At least one restaurant is on rung 2 of the ladder (a signed pilot agreement) for a pilot that includes the till.
4. The points PA-3 and PA-4 are answered by Square — and by Helcim before EH — and the in-person part of Q-006 has an answer or a date.

If the signals are not met, the alternatives stay open: integration with the restaurant's existing till (F-6), or no till.

### 15.3 E1 — Foundation

**Goal:** everything a till needs underneath, proven with a simulated provider and a simulated printer. No screen a cashier would use; nothing installed in a restaurant.

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| E1-01 | Checks and tenders; every existing order gets a check | M | Each pickup order has exactly one check holding it. Website and chat ordering behave exactly as before: their existing tests pass unchanged |
| E1-02 | Order types, and orders entered by staff | M | A signed-in staff member creates a counter order while online ordering is closed. A diner still cannot (OR-14 unchanged). The order records its type and who entered it |
| E1-03 | Pricing: tax categories, discounts, service charges, tips | M | Every row of the agreed worked-example table gives the exact cents. $10.00 split three ways gives $3.34, $3.33, $3.33. Generated cases: shares always sum to the total; a total is never negative |
| E1-04 | Staff, roles, permissions, PIN on a paired device | M | A command without its permission is refused by the engine even when sent straight to the API. Five wrong PINs lock that person on that device for five minutes (p). A PIN is refused from an unpaired device |
| E1-05 | Device pairing; registers | M | A pairing code works once and for ten minutes (p). A revoked device's next request is refused |
| E1-06 | Payment boundary, simulated provider, payment attempts, declared capabilities | M | The simulator produces every transition of section 9.5, and an approved amount that differs from the one requested. While an attempt is unknown, the check cannot be closed and the terminal takes no second request. A notification delivered twice changes nothing. Two tills paying one check never overpay it. No code outside an adapter names a provider (PY-1) |
| E1-07 | Repeat-safe money commands | M | Same label and same content returns the first result. Same label with different content is refused. Proven by dropping the connection after the commit |
| E1-08 | Audit trail and manager overrides | M | The application's database role cannot change or delete an audit record (tested as TASK-002 tests privileges). Every void, refund, discount and no-sale holds a person and a reason. An override holds two people |
| E1-09 | Print queue and simulated printer | M | A job is handed to a printer once. With its confirmation dropped, the job is settled from the printer's later reports. If it stays unknown, the rule of section 7.7 for its kind applies: a kitchen ticket is sent again once, marked as a copy; a receipt and a drawer are not. A drawer never opens twice for one tender. A reprint is a new job marked as a reprint, and never opens a drawer |
| E1-10 | Module switches | M | With the till module off, the till API refuses with a typed outcome and website ordering is unaffected |
| E1-11 | Financial integrity check | M | Reports each rule of section 10.3. Zero on the test data. Each rule detects its own deliberately broken fixture |
| E1-12 | Hardware trial on the development kit | M | Receipt, kitchen ticket and drawer measured against the targets of section 7.7, including the owner's drawer goal of 500 milliseconds and threshold of one second for 95% of openings: 200 timed actions of each kind, 20 of each checked by video. For the printer chosen, the exact retry behaviour when it reports a print result is verified on that model and firmware and written down. 1,000 jobs with faults injected: no kitchen ticket lost, no unmarked duplicate, no drawer opened without a reason. If a target fails, the remedies of section 7.7 are tried in order and each result recorded. The print path is decided and written down. *Needs the kit's purchase authorised* |
| E1-13 | Square adapter, in Square's sandbox | M | The suite that passes against the simulator passes against the sandbox's test terminals, for the outcomes the sandbox can produce. A seller connects by Square's own sign-in; the token is renewed by the timed job |
| E1-14 | Provider accounts and credentials | M | Two restaurants in one test run, each on its own account: neither's payments reach the other's (PY-2). A planted marked credential appears in no log, error or export (PY-10). An expired or revoked credential suspends the account and raises an alert |

**Exit:** every Must accepted; integrity check zero; decision records of section 19.2 for this sub-phase accepted. This and E2 together are the owner's "POS Phase 1".

### 15.4 E2 — Counter-service till

**Goal:** a cashier takes an order, takes cash or card, the kitchen receives it, and the day closes with numbers that agree.

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| E2-01 | Register screen for touch | M | A trained person rings the standard five-item test order, with options, in under 30 seconds (p). Usable from 1024×768 upward. The running total always equals the engine's |
| E2-02 | Held tickets | M | Hold, list, recall. A held ticket survives closing the browser. Two held tickets never mix lines |
| E2-03 | Cash: tender, change, drawer | M | Change shown equals cash handed over minus what is owed. The drawer opens only for a cash tender, a cash refund, or a permitted and recorded no-sale |
| E2-04 | Card on a real Square Terminal | M | Every case of E1-06 repeated on the terminal. Network pulled during a payment: no second charge; the attempt resolves after reconnection. A tip added on the terminal is read back and stored apart from the sale |
| E2-05 | Split tender | M | Cash plus card on one check; three cards on one check; the check closes only when paid exactly |
| E2-06 | Receipts | M | Printed on closing; reprint on request, marked as a copy. Shows the restaurant's legal details, tax by rate, tender and tip (content confirmed under Q-006) |
| E2-07 | Drawer sessions | M | One open session per register. Opening needs a counted float; closing needs a count entered before the expected figure is shown. Variance equals counted minus expected. Paid in and paid out need a reason |
| E2-08 | Voids and refunds | M | A void before payment and a refund after it each need their permission, a reason, and above $20 (p) an override. A refund never exceeds what remains of its tender, even when two are attempted at once |
| E2-09 | Kitchen, basic | M | Sending an order prints a kitchen ticket and shows it on the kitchen screen, within the targets of section 7.7. Bump and recall work. A failed or unknown print is visible on the till. After a reconnection a kitchen screen is complete within 5 seconds (p), and says so while it is not |
| E2-10 | One order list for every channel | M | Website, chat and till orders appear in one list with their channel and payment state (M-3). Accepting, readying and collecting work for each |
| E2-11 | Day close and reports | M | Sales, tax by rate, tenders by method, channel, staff member, discounts, voids, refunds, tips, cash variance. Every total equals the integrity check's own sums. A closed day's report never changes. Export as a file |
| E2-12 | Item availability from the till | M | Marking an item unavailable removes it from the website and chat within one tick (BR-008) |
| E2-13 | Several registers | M | Two tills in one restaurant; the concurrency tests of section 14 pass |
| E2-14 | Daily reconciliation with the provider | M | The three difference lists of section 9.8 are empty on a clean day, per account. A planted difference is reported (PY-14) |
| E2-15 | Outage behaviour and written procedure | M | A dropped connection shows "Reconnecting" and keeps the ticket. The one-page procedure is practised once on the kit |
| E2-16 | Installation runbook | M | A kit is set up from boxes to first sale in under two hours (p) by following it |
| E2-17 | Training mode | S | Training sales appear in no report and say so on the receipt |
| E2-18 | Customer lookup by phone | S | Finds earlier orders for that restaurant only. Privacy rules written first |
| E2-19 | Receipt by email or text | C | Waits for Q-002 and Q-004, and is a customer communication needing the owner's authorisation |
| E2-20 | Fees, effective rate and platform revenue | M | The fee Square reports for each payment is stored when it arrives. The effective rate for a period equals fees ÷ card sales. None of the three figures appears in sales, tax or tips (PY-9) |
| E2-21 | Terminal replacement runbook | M | A failed terminal is replaced and taking payments in under ten minutes (p); its history stays (PY-12) |

**Exit:** every Must accepted; all section 8.5 drills for E2 performed; section 18's first list met before any restaurant uses it.

### 15.5 EH — Helcim, the second processor

**Goal:** a restaurant on Helcim uses the same till. The owner's "POS Phase 2". It follows E2, and can run beside E3.

**Start the paperwork early.** Helcim's approvals are not instant: a developer test account is asked for by email, a device is bought or lent, and revenue-partner status is decided by Helcim [F-17, F-22]. Each is an account, a purchase or an agreement, and each needs the owner's authorisation.

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| EH-01 | Helcim's answers, a test account and a terminal in hand | M | PA-12 to PA-15 and PA-18 answered by Helcim in writing and recorded. Nothing below is specified before this |
| EH-02 | Helcim adapter: account, pairing, ping | M | A device code that does not exist, or belongs to another business, is refused with a plain message. A ping shows on the terminal |
| EH-03 | Card payment on a Helcim terminal | M | Every decline amount Helcim documents is recorded as a decline with its reason. "202 Accepted" alone never closes a check. A second request to a busy terminal cannot be sent. Network pulled: no request is repeated, and the attempt settles from the invoice-number lookup. A cancel on the terminal is recorded |
| EH-04 | Notifications per merchant | M | PY-7 for Helcim. A message for one restaurant sent to another restaurant's address changes nothing |
| EH-05 | Refunds | M | A full refund on the day reverses the payment. A partial refund on the day waits, is sent once after the batch closes — once even if the job runs twice — and staff are told when. A retry more than five minutes later looks first and never refunds twice |
| EH-06 | Tips and changed amounts | M | As PA-12 is answered: a tip entered on the till is included and stored apart from the sale; or the terminal's tip is read back. With the surcharge feature on, pairing is refused with an explanation |
| EH-07 | Onboarding | M | An existing Helcim merchant connects with a token entered once. The token is stored encrypted; the planted-value test passes. The steps a manager performs in the Helcim account are in the runbook |
| EH-08 | Reconciliation and fees | M | The three lists per account. Fees show "not reported" until a statement figure is entered for the period |
| EH-09 | Changing processor | M | The drill of section 18.3 passes in both directions |
| EH-10 | Referral onboarding and revenue attribution | S | Needs D-7 decided and Helcim's approval as a partner. Every purchase request carries the partner token; Helcim's acceptance header is recorded; a request not accepted is reported the same day. **No test registration is made without the owner's authorisation: it creates a real Helcim account** [F-21] |
| EH-11 | Online payment with HelcimPay.js | S | Only if Stage C has online payment. The suite for online payment passes for Helcim |
| EH-12 | Helcim Card Reader (3rd generation) verified | S | Checks RD-1 to RD-7 of section 13.5 performed on a real reader and written up. The reader is offered only if all seven pass, or with its limits stated |

**Exit:** every Must accepted; the E2 drills of section 8.5 repeated on a Helcim terminal; section 18.1 met for Helcim before a restaurant uses it.

### 15.6 E3 — Reliability and offline

**Goal:** the till can be a restaurant's only till.

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| E3-01 | Monitoring and alerts | M | The founder is alerted within five minutes (p) when: the service is down; a restaurant's till, printer or terminal has not been heard from during its opening hours; a payment is unknown for over ten minutes; a print job failed; a backup failed |
| E3-02 | Recovery targets, and a restore drill | M | The owner sets how much may be lost and how long a restore may take (R: five minutes; two hours). A timed restore meets both, from the host's backup and again from the independent encrypted copy. The drill is repeated every three months (p) |
| E3-03 | Safe updates | M | An update is applied during a simulated service with no failed command. The previous version is restored in under ten minutes (p) |
| E3-04 | Second internet path in the reference installation | M | The main line is unplugged during a sale: the sale completes, or is retried safely, within 60 seconds (p) |
| E3-05 | Hub trial and decision record | M | A trial of at most 30 hours runs the product on a small computer with the cable pulled. It tries the two hardest rules first: numbering without holes under load (SY-3), and a handover with one till left behind (drill D3). A decision record then fixes the hub's design. The owner keeps the hub as a supported deployment option (2026-12-18) |
| E3-06 | Hub: installation image and local trust | M | A hub is installed from nothing in under one hour (p). Tills reach it over a connection the browser trusts |
| E3-07 | Hub: reference data from the cloud | M | A menu change in the cloud reaches the hub within one minute (p) when connected. An older version never replaces a newer one |
| E3-08 | Hub: synchronisation by the rules of section 8.7 | M | The harness of section 14 passes. After dropped, repeated, reordered and cut batches, and a stop at every point of the crash table, cloud and hub hold the same records, each once, with equal positions and no hole in any numbering. A transaction that rolls back leaves no hole. A record ahead of its turn is never acknowledged. A record that cannot be applied stops its stream and alerts within five minutes (p), and the till keeps working |
| E3-09 | Hub: order numbers per origin | M | Numbers issued offline never collide with numbers issued in the cloud |
| E3-10 | Hub: updates and replacement | M | An update outside service hours that fails its health check returns to the previous version by itself. A failed hub is replaced from the cloud, as a new origin (HB-5), in under one hour (p) |
| E3-11 | Website pauses when the store is unreachable | M | When the hub has not been heard from for three minutes (p), the website stops taking orders and says so; it resumes by itself |
| E3-12 | Offline drills | M | Every row of section 8.5 and drills D1 to D7 of section 8.8 performed on the kit and written up |
| E3-13 | Write mode, epoch and fencing | M | A till refuses a server that shows a lower epoch. A hub that sees a higher epoch, from the cloud or from a device, accepts no further write. A planned handover is refused while a check or a drawer session is open, or while records are unacknowledged. Every change of mode names who made it |
| E3-14 | Failover and failback | M | Drill D1: selling in cloud mode within 15 minutes (p). Drill D5: back in hub mode at day close within 30 minutes (p). The runbook is followed by someone who did not write it |
| E3-15 | Hub replacement and unsent records | M | Drill D2: a dead hub's disk delivers its remaining records in recovery mode, each applied once. Drill D4: a hub from an old copy is refused. Drill D7: with both disks gone, the unsent records are recovered from the independent backup alone. Drill D6: a gap declaration produces a day report flagged incomplete. A late record that touches a changed check is listed for a manager and never merged |
| E3-16 | Synchronisation health | M | Lag, a stopped stream, a set-aside record and a late record each raise their alert and appear on the integrity report. Setting a record aside names a person and a reason |

**Two deployments, two exits** (OC, 2026-12-18). E3-01 to E3-04 complete the *cloud-only* deployment. E3-05 to E3-16 complete the *cloud-plus-hub* deployment, and are Must for it. Both are supported; which one a restaurant gets is decided by section 8.3.

**Exit:** section 18's second list met, for the deployment being installed.

### 15.7 E4 — Full-service

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| E4-01 | Floor plan and table status | M | Tables show free, seated, ordered, paid. A table holds at most one open check unless split |
| E4-02 | Open checks, rounds and seats | M | Each round sent is its own order on the table's check; earlier rounds are untouched. A line can carry a seat |
| E4-03 | Transfer, merge, split | M | A check moves between tables and between servers. Two checks merge. A check splits by item, by seat, or evenly; the parts always sum to the whole |
| E4-04 | Courses: hold and fire | S | A held course reaches the kitchen only when fired |
| E4-05 | Kitchen stations, item status, timers | M | An item goes to its station by category. Each item moves waiting → started → ready. A ticket older than its target time is marked |
| E4-06 | Tips and service charges | M | A tip is entered at payment. An automatic service charge applies to parties at or above a set size. Tips appear in their own report column, never in sales. Changing a tip after payment depends on the provider — to be confirmed |
| E4-07 | Server and section reports | M | Sales, tips, voids and discounts by server. A server sees their own checks; a manager sees all |
| E4-08 | Ordering from a table's QR code | S | The diner site opened from a table's code adds an order to that table's check, and staff see who sent it. Needs the brief's exclusion lifted (PC-1) |
| E4-09 | Layout for carried devices | S | Every server task works on a phone-sized screen |

### 15.8 E5 — Advanced management (listed, not planned)

Self-service kiosk · groups of locations and shared menus · inventory counts, then ingredients, purchasing, suppliers and food costing · analytics beyond reports · customer accounts, loyalty and marketing (after Q-002, Q-004). Each is a product decision of its own, with its own evidence.

## 16. Estimates

Founder hours with AI assistance, in the manner of requirements §10.4, which puts Stage A at 205–325 hours. They cover specification, directing the implementation, reviews and rework. **ESTIMATE throughout.**

| Sub-phase | Hours | Weeks at 15–20 h | Made up of |
|---|---|---|---|
| **E1** Foundation | **205–320** | 10–21 | Checks and tenders 40–60 · pricing 30–50 · staff, roles, devices 35–55 · payment boundary and simulator 40–60 · provider accounts, credentials, Square in its sandbox 15–25 · print queue, lost confirmations and the timed hardware trial 25–40 · audit, overrides, integrity check 20–30 |
| **E2** Counter service | **275–430** | 14–29 | Register screens 70–110 · cash and drawer sessions 30–45 · real Square Terminal and reconciliation 45–70 · fees, effective rate, terminal replacement 10–20 · voids and refunds 20–30 · kitchen and real printing 40–65 · reports and day close 35–50 · runbooks, outage procedure, training mode 25–40 |
| **EH** Helcim | **125–200** | 6–13 | Account, pairing, ping 15–25 · payment and settling unknown outcomes on hardware 30–50 · notifications per merchant 10–15 · refunds, including those that wait for settlement 15–25 · tips and changed amounts 5–10 · onboarding by token 10–15 · reconciliation and fees 10–15 · changing-processor drill 10–20 · hardware drills and runbooks 20–25 |
| **E3** Reliability and offline | **350–565** | 18–38 | Monitoring, restore, safe updates, second line 60–90 · trial and decision record 20–30 · hub 270–445, made up of: image, local trust and updates 60–100 · menu down, order numbers, website pause 30–50 · synchronisation and its test harness 70–110 · write mode and fencing 30–50 · failover, failback, replacement, the independent backup and late records 55–90 · drills and runbooks 25–45. The cloud-only deployment alone: 80–120 |
| **E4** Full service | **300–450** | 15–30 | Tables 40–60 · open checks, rounds, seats 60–90 · split, merge, transfer 50–75 · courses and stations 70–105 · tips, service charges, server reports 40–60 · table QR 40–60 |
| **E1–E4 and EH** | **1,255–1,965** | 63–131 | Without EH: 1,130–1,765 |
| E5 | Not estimated | — | A separate product |

**What the figures leave out:** the Stage C prerequisites of section 15.1; legal advice; selling, installing and supporting at a restaurant; waiting for hardware; and anything a first installation teaches.

**How far to trust them.** Stage A's own estimate has not yet been tested against a finished slice. When it has, these should be scaled by the same factor. Work on real hardware and the hub are the least certain; a doubling there would not be surprising. Without AI assistance, at Stage A's ratio, the whole would be about 2,400–3,700 hours. The hub is the least certain part of the plan: making its rules exact makes it more work to prove, not less. EH is the estimate most likely to move: it rests on five answers Helcim has not yet given (PA-12 to PA-15, PA-18), and it leaves out referral onboarding (EH-10), online payment (EH-11) and the Card Reader checks (EH-12, about 10–20 hours).

**In calendar terms:** E1 and E2 together are five and a half to twelve months of part-time work *after* their prerequisites. A sole-till pilot on a hub needs E1 to E3: roughly ten to twenty months from the day E1 starts. A cloud-only one needs E1, E2 and the first four items of E3: roughly six and a half to thirteen and a half months. Each, plus the thirty days of section 18.2. A restaurant on Helcim adds EH: one and a half to three months, plus the wait for Helcim's test account and terminal.

**Money, beyond hours:** the development kit, $800–$1,500 once, and $349 more if the Helcim terminal is bought and not lent; a development hub, about $310–$410 with its second disk, backup storage and battery [NOT VERIFIED]; card fees on any real-card test; hosting (a Stage C decision); a restaurant's kit (section 13.3). A Square developer account, a Helcim test account and any partner agreement are accounts and terms. All need the owner's authorisation when they arise.

## 17. Risks and mitigations

| # | Risk | Mitigation |
|---|---|---|
| 1 | **Building a till nobody asked for.** No restaurant has been asked; Square gives its sellers a till for nothing, and Helcim has its own | The gate of section 15.2; the till questions of section 19.3; F-6 kept as the cheaper answer to the same problem |
| 2 | **Size.** Fourteen months to two and a half years part-time, on top of a Stage A the brief already calls large for one person (brief risk 5) | Sub-phases that each end in something usable and can each be the last; E5 left out; estimates re-scaled after Stage A's first slice |
| 3 | **Distraction from the MVP** | This plan changes no code, schema or task. Two documentation changes only (section 5) |
| 4 | **Wrong money** — a total, a tax, a split | Rules in one engine; worked examples checked against a real restaurant's receipts; the integrity check; daily reconciliation |
| 5 | **A customer charged twice, or not at all** | The unknown state; one attempt per terminal; the provider's idempotency key where it has one (Square) and look-never-repeat where it has none (Helcim); the timed settling job |
| 6 | **Failing during service as the only till** | Alongside first (M-10); sole till only after E3; monitoring; a practised outage procedure; agreed support hours (D-11) |
| 7 | **Dependence on a payment provider**, each of which also sells a till | Two processors behind one boundary (OC); a restaurant can change processor and keep its history (section 9.6). Each provider's written confirmation that a third-party till may drive its terminal is still to be obtained (PA-3) |
| 8 | **Printer delay or drawer delay** from the fetch model. The owner's drawer goal of 500 milliseconds is unlikely to be met by a printer that asks at fixed intervals | Measured in E1-12 before any screen is built; remedies tried in a fixed order; a bridge only if an acceptance threshold still fails after them (section 7.7) |
| 9 | **Hardware variety** | One reference kit; screens free; other models only when a paying restaurant needs one |
| 10 | **Hubs in restaurants** become the founder's second job | A hub is a supported option, not the default (OC, 2026-12-18): it is installed only where the restaurant's requirements call for one (section 8.3). It is built in E3, after a trial of its hardest rules, and is the same build, never a second product (section 7.8) |
| 11 | **Law**: payments, sales tax, tips, receipts, surcharges, the product's own PCI position | Q-006 answered before any real payment; nothing here is legal advice |
| 12 | **Theft by insiders** | Appended audit records; permissions in the engine; overrides; blind drawer counts; reports of voids, refunds and no-sales by person |
| 13 | **Lost data** | Backups kept elsewhere; a restore practised and timed; no state on any device |
| 14 | **Browsers and tablets change under us** — sleep, updates, local-network prompts | No dependence on local-network calls or browser storage; the reference kit re-tested after browser updates |
| 15 | **Some facts in this plan are search summaries**, and vendors change terms | Each is tagged. The payment facts were read from the providers' own pages on 2026-12-18; they are re-read when a sub-phase is specified, and the ones that decide a design (PA-3, PA-4, PA-12 to PA-15) are confirmed in writing first |
| 16 | **Tax rules differ by place and item** | The till applies a restaurant's own categories and rates, checked against its receipts; it is not a tax-advice engine |
| 17 | **Two processors, one developer.** Two terminals to test, two sets of drills, two APIs that change | One test suite for all adapters; the simulated provider for everyday work; EH only after the Square till has passed E2. R: start Helcim's paperwork during E2 and build EH when a restaurant that wants it is known (PA-19) |
| 18 | **Helcim's hardware API is thin**: no cancel from the till, no key on the request, no same-day partial refund, a result that arrives only by notification or by looking | Declared capabilities; one attempt per terminal; look, never repeat; refunds that wait are sent by the product. A restaurant on Helcim gets a slightly plainer till, and is told so before it chooses |
| 19 | **Approval is not ours to give.** Helcim decides whether the product is a partner and whether it earns anything; Helcim also decides whether to accept each restaurant | The integration works without partner status, with a token the merchant creates. No price or forecast counts on payment revenue until an agreement is signed (D-7) |
| 20 | **Revenue that is not tagged is lost.** Helcim does not correct missed attribution afterwards | Helcim's acceptance header is recorded on every request; a request not accepted is reported the same day (EH-10) |
| 21 | **Taking a fee from payments brings duties**: tax reporting on Square's fee, disclosure to the restaurant, possibly more | Off unless the owner decides it (D-7), after Q-006 |
| 22 | **A leaked Helcim token** does not expire and may carry more rights than needed | Encryption with a key outside the database; the narrowest token Helcim allows (PA-15); a practised revoke-and-replace procedure |
| 23 | **Set-up done by hand in the provider's account** — webhooks on, pairing mode on, surcharge off, one receipt not two | The founder sets up (M-11); a connection check that proves each setting with a ping and a test payment before the restaurant opens; a runbook |
| 24 | **Provider APIs change.** Square's is versioned by date; a Helcim changelog entry reports a tip field removed from some endpoints [SNIPPET, S-21] | The version is pinned; changelogs are read at each sub-phase; the adapter suite is re-run on a real terminal before each release |
| 25 | **Hub and cloud both write** (split-brain) | One writer per mode; no automatic failover; a rising epoch checked by devices, hub and cloud; the hub switched off by hand before a takeover; late records listed, never merged (section 8.8, drill D3) |
| 26 | **A hub dies with unsent sales on it** | Continuous delivery while connected; two mirrored disks; an independent encrypted backup with tested restores; a recovery mode; a gap declaration when all of those are gone. Card payments are never among the missing (section 8.8) |
| 27 | **A printer prints and does not say so** | Jobs handed over once; unknown outcomes settled from the printer's reports, then by a rule for each action; a drawer and a receipt are never repeated by themselves (section 7.7) |
| 28 | **A second language arrives by small steps** — a bridge, then a supervisor, then an updater | Nothing new without a failed measurement and a decision record; nothing new ever holds a business rule (section 7.8) |
| 29 | **A battery card reader on a fixed counter** sleeps, or drops out of pairing mode during service | The reader is not the reference device until checks RD-1 to RD-7 pass (section 13.5) |

## 18. Readiness for a first installation

Two levels, because the brief's own rule is that the product is never the only way to order (M-10). Provisional numbers are the owner's to set.

### 18.1 A pilot *beside* the restaurant's existing till — after E2

1. Stage C's go-live gates are met: HTTPS hosting, staff sign-in, enforced separation, Q-006 and Q-007 answered, the tax calculation checked against the restaurant's own receipt.
2. Every Must of E1 and E2 is accepted, with its reviews passed, including the focused reviews for payments, authentication and migrations.
3. The integrity check reports zero over the simulated service of section 14, and over ten days (p) of the founder ringing test sales daily.
4. Every E2 drill of section 8.5 has been performed on the reference kit and written up. The hardware targets of section 7.7 are met on the kit to be installed.
5. Reconciliation with the restaurant's own processor is empty for five consecutive days (p) in test mode, on that processor's terminal. Passing on Square says nothing about Helcim, and the reverse.
6. A restore has been performed within the agreed time, from the independent encrypted copy as well as the host's.
7. Alerts reach the founder; each was triggered once on purpose.
8. The outage procedure is printed at the till, and staff have practised it. The existing till stays switched on.
9. Staff ring the standard orders unaided after one training session.
10. The restaurant can stop in one service: its data can be exported, and nothing depends on the kit staying.
11. The owner has authorised, each by name: the deployment, live payments, the hardware purchase, the pilot agreement, and anything sent to customers.
12. Support hours for service evenings are agreed (D-11).

### 18.2 The restaurant's *only* till — after E3

All of 18.1, and:

1. Thirty consecutive service days (p) beside the existing till with: integrity check zero; reconciliation empty or every difference explained; no payment left unknown for more than 24 hours.
2. The second internet path is installed, and failover has been tested in that building.
3. The deployment chosen for this restaurant is recorded, with the outage procedure the restaurant has accepted in writing (section 8.3). **Cloud-only:** staff have run a whole service on the outage procedure and entered it afterwards. **Cloud plus a hub:** every drill of section 8.8 passed in that building; the hub has two mirrored disks and an independent encrypted backup, and a recovery from that backup has been tested; a spare hub is on hand; someone on site has practised switching the old one off.
4. Measured availability during the restaurant's opening hours over those thirty days is at or above the level the owner sets (R: 99.9%, about 20 minutes in a month of 12-hour days).
5. A paper fallback — a receipt book and a cash float — is kept on site and staff know where.
6. Spare paper, and a second device that can become the till in five minutes.
7. The owner decides, on those results, that M-10 may be relaxed for this restaurant. That is a change to the brief.

### 18.3 Changing a restaurant's processor — the drill

Run in test mode, in both directions, before any restaurant is offered a change (PY-11).

1. A week (p) of test sales on processor A, including split tenders, tips and a refund.
2. Processor B is connected and its terminal paired while A still takes payments.
3. At the start of a business day the "takes payments" mark moves to B. A becomes refunds-only: a new payment on A is refused.
4. A sale taken on A is refunded, in part, after the change. The refund goes to A and succeeds.
5. Reports for the whole period show every tender and refund once. Totals equal the sum of the two periods. The integrity check is zero. Reconciliation is empty for each account.
6. Nothing in the kit changed except the card terminal. The old terminal's record is retired, not deleted.

**One limit to tell the restaurant.** A Canadian debit (Interac) refund needs the card on the original processor's terminal [F-1, F-15]. Once that terminal has gone, such a refund is given in cash and recorded as cash.

## 19. Proposed changes, decisions and open points

### 19.1 Changes to approved documents — none is in force until approved

| # | Document | Proposed change |
|---|---|---|
| **PC-1** | [product-brief.md](product-brief.md) | Add Stage E. **§2**: "Delivery, QR-code ordering and dine-in table management remain excluded (OC)" becomes "…remain excluded from Stages A to D (OC). A native point of sale, with dine-in tables and ordering from a table's QR code, is planned as Stage E and is not committed (OC, 2026-12-18)." **§6**: title "in five stages"; a table row "**E — Native POS** · The product's own till: counter service, then reliability, then full service · Customer evidence, at the gate in pos-plan.md §15.2 · Yes; each real-world action authorised by the owner"; a new **§6e** naming sub-phases E1–E5 and pointing to this plan, stating that Stage E follows Stage C, absorbs F-7 and F-8, and stands beside F-6 as the alternative answer to risk 3. **§10**: the rows "QR-code ordering; dine-in table management" and "Replacing the restaurant's POS, or its sales and tax reporting" gain "Excluded from Stages A to D; planned for Stage E". **§14**: a new risk — this plan's risks 1 and 2. **§16**: a new decision, D-20, "Whether and when Stage E starts", not decided. Stages A to D, their priorities and M-10 are unchanged |
| **PC-2** | [requirements.md](requirements.md), NFR-032 | Add to the list of later capabilities that are not designed out and for which nothing is built: "(4) payment recorded separately from the order, in more than one part and by more than one method; (5) orders that are not for pickup, and orders entered by staff, including while online ordering is closed; (6) a bill that groups more than one order; (7) a record created where the server could not be reached, delivered later exactly once." Its acceptance text changes "three later capabilities" to "seven" |
| **PC-3** | [architecture.md](architecture.md) §10; [data-model.md](data-model.md) §12 | One bullet for each of (4)–(7), saying how it is added later and what is not redone, taken from section 6 of this plan. Written by the two architects' roles when PC-2 is approved |
| **PC-4** | [architecture.md](architecture.md) §12, Group 5 | One line: "Whatever hosting is chosen, the application and PostgreSQL remain able to run together on one ordinary Linux machine, and no proprietary service of the host sits in the path of a request." Becomes a criterion in the hosting decision record |
| **PC-5** | [customer-discovery-kit.md](customer-discovery-kit.md) §2 | Add the till questions of section 19.3 to the interview guide |

| **PC-6** | [product-brief.md](product-brief.md) §16, D-1 | A note under D-1: "Processors (OC, 2026-12-18): Square, for restaurants already using it, and Helcim, for restaurants that want interchange-plus pricing — online and in person. Whether the restaurant is always the merchant, on its own account, is still to be confirmed (R: yes)." D-7 gains: "A platform fee on payments (Square) and a share of the processor's profit (Helcim) are possible; neither is decided." |

PC-2 and PC-3 are the only changes that touch Stage A's baseline, and they add no work to it: they give reviewers a rule to check a design against. The payment decisions do not add to them: Stage A has no payment provider, so it has nothing to design out.

### 19.2 Decision records Stage E will need — none proposed now

A decision record fixes a design before it is built on. The workflow allows one only after the capability's requirements are approved, and Stage E's are not. So the owner's request to update decision records is met here by naming them. Accepted records (ADR-0002 to ADR-0014) are unchanged, and none conflicts with the payment decisions.

| Decision | Needed before |
|---|---|
| Hosting, with PC-4 as a criterion | Stage C |
| Staff and device authentication | Stage C; extended at E1 |
| Enforced separation between restaurants | Stage C |
| The check, tender and payment-attempt model; idempotency keys on money commands (an addition beside ADR-0008, which stays as it is for carts) | E1 — or Stage C if it takes online payment |
| The payment boundary: its operations, declared capabilities, and Square as the first provider | E1 |
| How provider credentials are stored, encrypted and renewed (with the security design) | E1 |
| Helcim as the second provider, with the answers to PA-12 to PA-15 | EH |
| Timed jobs (a departure from ADR-0006's "nothing else" if they run inside the application) | E1 |
| Taking money from payments — a platform fee or a profit share. A business decision first (D-7), then a record | Before EH-10, or before any fee on Square |
| Embedded payments, where the product boards the merchant | Only if the owner takes that direction (section 9.11) |
| The printing path | E1, after the hardware trial |
| The store hub: synchronisation, write mode, fencing and recovery (sections 8.7 and 8.8). The owner keeps the hub as a supported deployment option; the record fixes its design, including the transactional counter (SY-3) and the independent backup | E3, after the trial |
| Any client beyond the browser (desktop shell, native Android) | Only if a requirement forces it |
| A hardware bridge, a message broker, or a second language such as Rust | Only by the rule of section 7.8, with the measurement that calls for it |

### 19.3 Questions to put to restaurants

1. Which till do you use? What does it cost each month, and what do you pay per card payment?
2. Are you in a contract? When does it end? Who owns the hardware?
3. What do you dislike about it? What would make you change?
4. Which would help more: online and phone orders arriving in your present till, or a new till that includes them?
5. How often does your internet fail during service? What do you do then?
6. What share of sales is cash? Dine-in? Counter?
7. Would you run a second till beside yours for a month to try it?

### 19.4 Open points

| # | Open point | Who answers |
|---|---|---|
| PA-1 | Whether Stage E starts, and on what signals (section 15.2) | Owner, on evidence |
| PA-2 | What this till must do better than the provider's own till for a restaurant to choose it | Restaurants; then the owner |
| PA-3 | Each provider's confirmation, in writing, that a third-party till may drive its terminal, and what the product itself must validate under PCI DSS. Square's developer terms were scanned by keyword only, and showed no clause against it [F-10] | Square's and Helcim's developer support; Q-006 |
| PA-4 | Offline card payments for a third-party till: neither provider documents any. Confirm with each | Square's and Helcim's support, before E2 and EH are specified |
| PA-5 | Whether printers that fetch their jobs meet the targets of section 7.7 | E1-12 |
| PA-6 | Tax by item, tips, receipt contents, surcharges for the first restaurant's location | Q-006 |
| PA-7 | Whether the restaurant is always the merchant, on its own Square or Helcim account (R: yes; implied by the decisions of 2026-12-18, not stated) | Owner — D-1, PC-6 |
| PA-8 | How modules and hardware are priced, and whether the product takes a fee on Square payments or a profit share from Helcim | Owner — D-7; Q-006 for the duties that follow |
| PA-9 | Whether Stage C takes online payment, which would bring the check model forward | Owner — D-1, M-3 |
| PA-10 | Stage E or F-6 first | Owner, on the answers to 19.3 |
| PA-11 | Founder support hours when a restaurant depends on the till | Owner — D-11 |
| PA-12 | Helcim: can a tip be taken on the terminal in pairing mode, and is it reported apart from the sale? | Helcim's developer support |
| PA-13 | Helcim: what a cancel notification carries; how long the terminal waits; whether a request's state can be asked; whether the purchase request accepts an idempotency key | Helcim's developer support |
| PA-14 | Helcim: is the fee for each payment available by API, or only on statements? | Helcim's developer support |
| PA-15 | Helcim: can an API token be limited to taking and refunding payments, including the one issued for a referred merchant? | Helcim's developer support |
| PA-16 | Whether to apply to Helcim's partner programme, and on what terms. An application and an agreement, so the owner's to authorise | Owner; then Helcim |
| PA-17 | Whether a Square application that takes a fee needs any review by Square beyond the extra permission | Square's developer support |
| PA-18 | Helcim: does the duplicate check decline two equal payments on one card at a terminal within five minutes? | A test on the device at EH-01 |
| PA-19 | When EH is built: straight after E2, or when a restaurant that wants Helcim is known (R: paperwork during E2; build when a restaurant is known) | Owner |
| PA-20 | The shortest asking interval each printer accepts; the exact retry behaviour of the chosen printer model and firmware when it reports a print result — the owner states that Epson's Server Direct Print manual documents such retries; whether each model accepts jobs sent directly on the local network | The printers' manuals; then E1-12, on the chosen model and firmware |
| PA-21 | The Helcim Card Reader driven by API: tips, cancelling, sleep, mobile data and recovery | Helcim's developer support; then checks RD-1 to RD-7 |
| PA-22 | How tills find and trust a hub on the local network, and how printers are pointed from hub to cloud in an emergency | The E3 trial; the security design |
| PA-23 | The targets of section 7.7 and the times of section 8.8. The drawer's goal (500 milliseconds) and threshold (one second for 95%) are the owner's, of 2026-12-18, subject to hardware testing. The rest are provisional | Owner; E1-12 |
| PA-24 | Where a hub's independent backup is kept: a removable encrypted drive, or a second small device on the local network | The E3 trial |

### 19.5 The owner's review of this plan (2026-12-18)

Recorded here, word for word, because the owner asked that only this document be updated.

> I have reviewed the Native POS Stage E plan.
>
> Retain the existing Python, PostgreSQL and React architecture. Continue with the browser-based POS and network printer approach. Retain the proposed store hub architecture using the same application and PostgreSQL database for offline operations.
>
> Keep Rust as a future architectural option for hardware bridges, device communication, service supervision, automatic updates and performance-critical components when justified by actual requirements or measured performance limitations.
>
> Please review and improve the following areas in the Stage E plan:
>
> 1. Offline synchronization — Address out-of-order delivery and missing sequence numbers. Use durable event identifiers and database-enforced deduplication. Acknowledge only contiguous successfully applied sequences. Ensure crash-safe, transactional synchronization.
> 2. Store hub failure and recovery — Prevent split-brain scenarios between the cloud and local hub. Define write ownership, fencing, failover and failback procedures. Address unsynchronized transactions during hub replacement.
> 3. Hardware performance — Define measurable acceptance criteria for receipt printing, kitchen ticket delivery, KDS updates and cash drawer opening. Address lost printer acknowledgments and duplicate physical actions during retries. Evaluate a lightweight Rust hardware bridge only if the network-based approach fails required acceptance criteria.
> 4. Payment hardware — Include the Helcim Card Reader Gen 3 at $199 as a potential lower-cost alternative to the $349 Smart Terminal. Verify API compatibility, tipping, payment cancellation, connectivity and recovery behavior before standardizing it.
> 5. Maintainability — Preserve a single implementation of business rules. Avoid introducing additional programming languages, databases or independently deployed services without measurable benefits.
>
> Update the Stage E planning document only. Do not change approved architecture documents or begin implementation. Do not interrupt the current MVP.

**Owner-confirmed by this message:** the Python, PostgreSQL and React architecture; the till in the browser with network printers; the store hub on the same application and PostgreSQL; Rust as a future option on the stated conditions. **Not decided by it:** any purchase, any decision record, any change to an approved document.

| The owner asked | Where it is answered |
|---|---|
| 1. Out-of-order delivery; missing sequence numbers | SY-3, SY-6 (section 8.7) |
| 1. Durable identifiers; deduplication enforced by the database | SY-2 |
| 1. Acknowledge only contiguous applied sequences | SY-5, SY-6 |
| 1. Crash-safe, transactional | SY-1, SY-5, and the crash table |
| 2. Split-brain | HB-1 to HB-3 (section 8.8) |
| 2. Write ownership, fencing, failover, failback | Section 8.4; HB-1 to HB-4; the failover table; the failback steps |
| 2. Unsynchronised transactions when a hub is replaced | "What the dead hub had not yet sent"; HB-5, HB-6 |
| 3. Measurable criteria for receipt, kitchen ticket, kitchen screen, drawer | The targets of section 7.7; E1-12, E2-09 |
| 3. Lost acknowledgements; duplicate physical actions | Section 7.7; E1-09 |
| 3. A Rust bridge only if the network approach fails | The order of remedies in section 7.7; section 7.8 |
| 4. Card Reader at $199; verify before standardising | Section 13.5, checks RD-1 to RD-7; EH-12 |
| 5. One implementation of the rules; nothing new without measurable benefit | Section 7.8 |

**Where the answer goes beyond, or differs from, what was asked.**

1. **Exactly once on paper cannot be promised.** A printer can print and fail to say so. The plan picks the cheaper mistake for each action: a kitchen ticket may repeat, marked as a copy; a drawer and a receipt never repeat by themselves.
2. **Split-brain cannot be made impossible by software while hub and cloud cannot talk.** So nothing fails over automatically, and a takeover from an unreachable hub includes switching it off by hand.
3. **No time-limited permission (lease) for the hub.** It would stop a hub during a long outage, which is the moment the hub exists for.
4. **With a hub, the hub can send to printers directly.** That is the same application in the same language, so a bridge in Rust has a narrower use than the request implies: a restaurant without a hub, or a device with no network interface.
5. **The Card Reader is a battery device that sleeps.** Helcim says it must be awake to receive a payment. That is the first thing to test.
6. **Cost.** These rules add about 55–95 hours, most of it in the hub. The total was then 1,245–1,950 hours.

### 19.6 The owner's final clarifications (2026-12-18)

Recorded here, word for word, as in section 19.5.

> The revised Stage E planning direction is acceptable.
>
> Please make the following final clarifications in docs/pos-plan.md:
>
> 1. Ensure gapless synchronization record numbering uses a transactional counter per origin. Standard PostgreSQL sequences cannot guarantee gapless numbering after transaction rollback.
> 2. Keep the store hub as a supported deployment option. Support both cloud-only and cloud-plus-store-hub deployments, with the deployment choice determined by restaurant requirements and accepted outage procedures.
> 3. Document independent encrypted backups and tested restoration procedures in addition to mirrored storage.
> 4. Include a production performance goal of 500 milliseconds for cash drawer opening, with a provisional p95 acceptance threshold of one second, subject to physical hardware testing.
> 5. Epson's Server Direct Print manual documents communication retries when reporting print results. Verify the exact behavior for the selected printer model and firmware during hardware trials.
>
> Keep the existing technology stack and Rust decision unchanged.
>
> Do not expand the scope further. Do not implement Stage E. Keep all current MVP development priorities unchanged.

**What "acceptable" does and does not mean here.** The owner accepts the direction. This document stays a Draft that authorises nothing, and the proposed changes to approved documents (PC-1 to PC-6) are not approved by that sentence.

| Clarification | Where it is made |
|---|---|
| 1. A transactional counter per origin; sequences cannot be gapless after a rollback | SY-3 (section 8.7); section 10.2; E3-08 |
| 2. Two supported deployments, chosen by the restaurant's requirements and its accepted outage procedure | Section 8.3; section 1 item 8; section 15.6; section 18.2 item 3 |
| 3. Independent encrypted backups and tested restores, beside mirrored disks | Section 8.8, "Three protections"; drill D7; section 12; E3-02, E3-15; section 18 |
| 4. Drawer: goal 500 milliseconds; threshold one second for 95%, subject to hardware testing | Section 7.7; E1-12; PA-23 |
| 5. Epson's retries when reporting print results, verified on the chosen model and firmware | Section 7.7; E1-12; PA-20 |
| Stack and Rust decision unchanged | Section 7.8, unchanged in substance |

**Three things these clarifications bring with them.**

1. **The drawer goal is hard for a printer that asks at intervals.** If one second is the shortest interval, the average wait alone is half a second. The trial measures it first; meeting the goal will probably need a path where the server does not wait to be asked (section 7.7).
2. **A hub's backup is never used to restart it.** It is used to recover unsent records into the cloud. A hub restarted from an older copy would issue numbers the cloud has already seen (SY-10).
3. **Cost.** The independent backup and its tested restore add about 10–15 hours. The total is now 1,255–1,965 hours. The Epson statement is the owner's; the manual was not read for this plan.

## 20. Sources

Two kinds. **F-n** pages were opened and read on 2026-12-18. **S-n** were seen as search summaries only, the page itself not opened; each is a lead to confirm. Vendors change these pages: re-read them when a sub-phase is specified.

### 20.1 Read (F)

| # | Source |
|---|---|
| F-1 | Square, Terminal API overview — <https://developer.squareup.com/docs/terminal-api/overview> |
| F-2 | Square, Take payments with the Terminal API — <https://developer.squareup.com/docs/terminal-api/square-terminal-payments> |
| F-3 | Square, In-person payment options — <https://developer.squareup.com/docs/in-person-payment-options> |
| F-4 | Square, Collect application fees — <https://developer.squareup.com/docs/payments-api/take-payments-and-collect-fees> |
| F-5 | Square, Idempotency — <https://developer.squareup.com/docs/build-basics/common-api-patterns/idempotency> |
| F-6 | Square, Webhooks overview — <https://developer.squareup.com/docs/webhooks/overview> |
| F-7 | Square, Refund payments — <https://developer.squareup.com/docs/payments-api/refund-payments> |
| F-8 | Square, OAuth API overview — <https://developer.squareup.com/docs/oauth-api/overview> |
| F-9 | Square, Web Payments SDK overview (first part of the page) — <https://developer.squareup.com/docs/web-payments/overview> |
| F-10 | Square Developer Terms of Service, last updated 27 October 2026 — scanned by keyword, not read in full — <https://squareup.com/us/en/legal/general/developers> |
| F-11 | Helcim, Overview of the Helcim API — <https://devdocs.helcim.com/docs/overview-of-helcim-api> |
| F-12 | Helcim, Payment Hardware API overview — <https://devdocs.helcim.com/docs/overview-of-payment-hardware-api> |
| F-13 | Helcim, Pairing devices — <https://devdocs.helcim.com/docs/pairing-devices-with-your-third-party-system>; pairing mode — <https://devdocs.helcim.com/docs/turning-pairing-mode-on-and-off> |
| F-14 | Helcim, Initiating a purchase — <https://devdocs.helcim.com/docs/initiating-a-purchase-transaction>; reference, Start a purchase — <https://devdocs.helcim.com/reference/startpurchase> |
| F-15 | Helcim, Initiating a refund on hardware — <https://devdocs.helcim.com/docs/initiating-a-refund-transaction> |
| F-16 | Helcim, Webhooks — <https://devdocs.helcim.com/docs/webhooks>; for transactions — <https://devdocs.helcim.com/docs/enabling-webhooks-for-transactions> |
| F-17 | Helcim, Testing the Payment Hardware API — <https://devdocs.helcim.com/docs/testing-the-payment-hardware-api>; testing in-person transactions — <https://devdocs.helcim.com/docs/testing-in-person-transactions> |
| F-18 | Helcim, Idempotency — <https://devdocs.helcim.com/docs/idempotency>; suspected duplicate transactions — <https://devdocs.helcim.com/docs/suspected-duplicate-transactions> |
| F-19 | Helcim, Payments (refund and reverse) — <https://devdocs.helcim.com/docs/payments> |
| F-20 | Helcim, API rate limits — <https://devdocs.helcim.com/docs/api-rate-limits> |
| F-21 | Helcim, Programmatic revenue share — <https://devdocs.helcim.com/docs/programmatic-revenue-share>; connected account registrations — <https://devdocs.helcim.com/docs/connected-account-registrations>; connected account webhooks — <https://devdocs.helcim.com/docs/connected-account-webhooks> |
| F-22 | Helcim, Integration Partner Program — <https://devdocs.helcim.com/docs/integration-partner-program>; the programme agreement (USA), scanned by keyword, not read in full — <https://legal.helcim.com/us/integration-partner-program-agreement/> |
| F-23 | Helcim, PCI compliance scope — <https://devdocs.helcim.com/docs/pci-compliance-scope> |
| F-24 | Helcim, Overview of HelcimPay.js — <https://devdocs.helcim.com/docs/overview-of-helcimpayjs>; payment types and methods — <https://devdocs.helcim.com/docs/available-payment-types-and-methods-through-helcimpayjs> |
| F-25 | Helcim, Fee disclosures (USA) — <https://legal.helcim.com/us/fee-disclosures/> |
| F-26 | Helcim, reference, list card transactions — <https://devdocs.helcim.com/reference/getcardtransactions> |
| F-27 | Helcim help, Card Reader (3rd generation): about — <https://learn.helcim.com/docs/about-the-card-reader-gen-3>; set-up and pairing — <https://learn.helcim.com/docs/set-up-the-card-reader-gen-3>; accepting payments — <https://learn.helcim.com/docs/accept-payments-card-reader-gen-3>; troubleshooting — <https://learn.helcim.com/docs/troubleshoot-card-reader-gen-3> |
| F-28 | Star Micronics, CloudPRNT Protocol Guide 2.7.0, last updated 4 December 2026: client settings — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/client.html>; protocol overview — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/protocol-guide.html>; polling time — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/protocol-reference/http-method-reference/server-polling-post/polling-timing.html>; server response — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/protocol-reference/http-method-reference/server-polling-post/json-response.html>; job confirmation — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/protocol-reference/http-method-reference/job-confirmation-delete/index.html> |

**Not read, and so not relied on:** Epson's Server Direct Print manual (the owner states that it documents communication retries when reporting print results; to be verified on the chosen model and firmware in E1-12); Helcim's help pages for the Smart Terminal; Square's App Marketplace requirements and its webhook-signature page; Helcim's reference pages for refund, reverse and a single transaction; anything from Finix, CardPointe or Stripe beyond search summaries.

### 20.2 Search summaries only (S)

| # | Source |
|---|---|
| S-1 | Square developer forum, "How Square terminal work in offline mode?" — <https://developer.squareup.com/forums/t/how-square-terminal-work-in-offline-mode/13703> |
| S-2 | Square help, "Process offline payments" — <https://squareup.com/help/us/en/article/7777-process-offline-payments> |
| S-3 | Square developer documentation, Terminal API overview — since read: F-1 |
| S-4 | Stripe documentation: Terminal for POS partners — <https://docs.stripe.com/extensibility/terminal-for-pos-partners>; offline payments — <https://docs.stripe.com/terminal/features/operate-offline/overview>; readers — <https://docs.stripe.com/terminal/readers> |
| S-5 | Epson, Server Direct Print FAQ — <https://www.epson.pt/pt_PT/faq/KA-01044/contents?loc=en-us>; Odoo documentation, Epson Server Direct Print — <https://www.odoo.com/documentation/master/applications/sales/point_of_sale/configuration/epson_server_direct_print.html> |
| S-6 | Star Micronics, CloudPRNT client settings — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/client.html>; "What is CloudPRNT" — <https://star-emea.com/what-is-cloudprnt/> |
| S-7 | Receipt printer listings: SHI (Epson TM-m30III, TM-T88VII) — <https://www.shi.com/product/45813096/Epson-OmniLink-TM-m30III>; CDW (Star mC-Print3) — <https://www.cdw.com/product/star-mc-print3-thermal-3-cutter/6806941>; Staples (Star mC-Print3, TSP143IV) |
| S-8 | Kitchen printer listings: WebstaurantStore and CDW (Epson TM-U220B); Newegg and Staples (Star SP742 CloudPRNT) |
| S-9 | Chrome for Developers, "Local Network Access" permission prompt — <https://developer.chrome.com/blog/local-network-access> |
| S-10 | Square help, fees and pricing — <https://squareup.com/help/us/en/article/5068-fees-and-pricing>; NerdWallet, Square fees 2026 — <https://www.nerdwallet.com/business/software/learn/square-fees> |
| S-11 | Square developer documentation: take payments and collect fees — since read: F-4; sandbox testing — <https://developer.squareup.com/docs/devtools/sandbox/testing> |
| S-12 | Square, PCI compliance guide — <https://squareup.com/guides/pci-compliance>; Square developer forum, an unanswered question on a platform's own PCI validation — <https://developer.squareup.com/forums/t/pci-dss-which-saq-for-an-oauth-platform-that-redirects-buyers-to-payment-links/28882> |
| S-13 | Cellular backup: UScellular — <https://customer.uscellular.com/products/failover-internet/>; Verizon — <https://www.verizon.com/business/products/internet/lte/>; two secondary cost guides |
| S-14 | Best Buy listing, mini PC with Intel N150 and 16 GB |
| S-15 | Reseller help page listing Stripe readers — <https://intercom.help/daysmart-payments/en/articles/10159624-available-devices-with-stripe>; Stripe Terminal — <https://stripe.com/en-us/terminal> |
| S-16 | CDW and Newegg listings, APG Vasario cash drawers |
| S-17 | Tablet prices in 2026 buying guides (TechRepublic, BGR, others) — conflicting on the iPad |
| S-18 | Newegg listings, 15.6-inch all-in-one POS terminals |
| S-19 | Square developer documentation: pairing a terminal with a device code — <https://developer.squareup.com/docs/terminal-api/integrate-square-terminal>; countries where the Terminal API is offered |
| S-20 | Helcim pricing — <https://www.helcim.com/pricing/>; Smart Terminal — <https://www.helcim.com/smart-terminal/> |
| S-21 | Helcim help, tipping in its own POS app — <https://learn.helcim.com/docs/enable-configure-tips>; changelog, tip parameter removed from some Payment API endpoints — <https://devdocs.helcim.com/changelog/tip-parameter-removed-from-select-payment-api-endpoints> |
| S-22 | Helcim help pages on the Smart Terminal — <https://learn.helcim.com/docs/what-is-the-helcim-smart-terminal>. A search found no statement that it takes payments without a connection |
| S-23 | Finix, for software platforms — <https://finix.com/who-we-serve/software-platforms>; embedded and integrated payments compared — <https://finix.com/resources/blogs/embedded-vs-integrated-payments-whats-the-difference> |
| S-24 | Helcim, starting a HelcimPay.js session: two tokens, valid 60 minutes; local addresses not supported by default — developer documentation, seen in search summaries |

## 21. The fifteen deliverables, and the documents touched

| # | Deliverable the owner asked for | Where |
|---|---|---|
| 1 | Gap analysis | Section 3 |
| 2 | Reusable components | Section 4 |
| 3 | Changes recommended during the MVP | Section 5; wording in 19.1 |
| 4 | Changes that can wait | Section 6 |
| 5 | Updated functional and technical documentation | This plan, at planning depth (Q-034); changes to approved documents proposed in 19.1 |
| 6 | Proposed database entities | Section 10 |
| 7 | APIs and event contracts | Section 11 |
| 8 | Hardware configurations with estimated costs | Section 13 |
| 9 | Offline architecture and synchronisation | Section 8 |
| 10 | Payment integration strategy | Section 9 |
| 11 | Prioritised backlog with acceptance criteria | Section 15 |
| 12 | Estimates for a solo developer with AI assistance | Section 16 |
| 13 | Risks and mitigations | Section 17 |
| 14 | Production-readiness criteria for a first installation | Section 18 |
| 15 | Documents created or modified | Below |

**The payment-processor request of 2026-12-18**, by the document it named. Each is met in this plan, as Q-034 provides; approved documents change only through section 19.1.

| The owner asked to update | Where |
|---|---|
| Architecture | Sections 7.2 and 9.4 to 9.6 |
| Functional requirements | Section 9.10 (PY-1 to PY-14) |
| Database schema | Section 10 |
| API specifications | Sections 9.4 and 11 |
| Implementation roadmap | Sections 9.1, 15.3 to 15.5 and 16 |
| Architecture decision records | Section 19.2 |
| Limitations, partner approvals, unsupported workflows | Sections 9.3 and 17; open points PA-12 to PA-19 |
| Hardware replacement and compatibility | Section 13.4 |

**Created:** this document. **Changed, without change of meaning:** [discovery-notes.md](discovery-notes.md) §2 (the owner's request, answer and payment-processor decisions, verbatim); [open-questions.md](open-questions.md) (Q-033 and Q-034 raised and resolved; a note that Q-034's resolution was applied to the payment decisions); [product-brief.md](product-brief.md) §10 (a one-line pointer to this plan, as Q-034 option 2 provides); [README.md](README.md) (index row); `HANDOFF.md` (status line). **Not changed:** requirements, architecture, data model, API, security, UI design, the discovery kit, every decision record, every task.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-18 | First draft, under the owner's resolutions of Q-033 (option 1) and Q-034 (option 2) | — |
| 2026-12-18 | The owner's payment-processor decisions: Square, then Helcim. Section 9 rewritten from both providers' official documentation; a provider boundary with declared capabilities; provider accounts, onboarding, credentials and change of processor; requirements PY-1 to PY-14; sub-phase EH; card-terminal compatibility (13.4); the processor-change drill (18.3); risks 17 to 24; PC-6; open points PA-12 to PA-19; sources split into read (F) and search summaries (S). Estimates rise from 1,040–1,610 to 1,190–1,855 hours. Replaces the first draft's "one real provider and one simulated" | — |
| 2026-12-18 | The owner's review (section 19.5). Retained: the stack, the browser till, network printers and the store hub. Rust kept as an option under a stated rule. Added: synchronisation rules SY-1 to SY-14 (8.7); write mode, epoch, fencing, failover, failback and hub replacement — rules HB-1 to HB-6, drills D1 to D6 (8.8); hardware targets, lost confirmations and the order of remedies (7.7); the rule for anything new (7.8); the Helcim Card Reader and checks RD-1 to RD-7 (13.5); backlog E3-13 to E3-16 and EH-12; integrity rules 13 to 16; risks 25 to 29; open points PA-20 to PA-23. The hub is no longer "decided at E3": its items are Must. Estimates rise from 1,190–1,855 to 1,245–1,950 hours | — |
| 2026-12-18 | The owner's final clarifications (section 19.6): the transactional counter per origin made explicit (SY-3); cloud-only and cloud-plus-hub as two supported deployments, chosen for each restaurant (8.3); independent encrypted backups and tested restores beside mirrored disks, with drill D7 (8.8, 12); the cash drawer goal of 500 milliseconds and threshold of one second for 95% (7.7); Epson's retry behaviour to be verified on the chosen model and firmware (7.7, E1-12). Stack and Rust decision unchanged. Estimates rise from 1,245–1,950 to 1,255–1,965 hours | — |
| 2026-12-18 | A pointer to the task-level backlog, [pos-implementation-backlog.md](pos-implementation-backlog.md). No change of meaning | — |
