# Native POS — plan for Stage E

| | |
|---|---|
| **Status** | Draft |
| **Owner** | Claude (main session) |
| **Approved by / on** | — |
| **Last changed** | 2026-12-18 |

The plan the owner asked for on 2026-12-18: how the product could grow from a pickup-ordering platform into a restaurant management platform with its own point of sale, and what that means for the work in hand ([discovery-notes.md](discovery-notes.md) §2). It is written under two decisions the owner made that day: the POS is planned now as **Stage E**, after Stage C, and built only when customer evidence supports it (Q-033); and it is planned in this one document, at planning depth (Q-034).

**This plan authorises nothing.** It adds no requirement, task, code, purchase, account or supplier, and changes no approved document. Section 19 lists the changes to approved documents it *proposes*; none is in force until the owner approves it. When a sub-phase is taken up, its requirements, specifications, decision records and tasks are written in the workflow's order, and they — not this plan — say what is built.

**How to read it.** Everything is a RECOMMENDATION (R) by the main session unless labelled. **OC** = owner-confirmed. **A** = assumption, not tested. **ESTIMATE** = engineering judgement, not measured. Facts from outside the repository were looked up on 2026-12-18 and carry a tag: **[SNIPPET]** = seen in a search summary, the page itself not opened — a lead to confirm, not a fact; **[NOT VERIFIED]** = from general knowledge, not looked up. Sources are in section 20. Nothing here is legal advice.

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

## 1. The plan in one page

1. **Stage E, in five sub-phases.** E1 foundation → E2 counter-service till → E3 reliability and offline → E4 full-service → E5 advanced management. They replace "Phase A" to "Phase E", which would collide with Stages A to D and milestones A0 to A5.
2. **One engine, one more adapter.** The till is a new adapter on the existing ordering engine, like the website and the chat. No rule about a menu, a price, a tax or an order is written a second time (G-2).
3. **The till is the web application.** The existing React screens, laid out for touch, run in the browser of any tablet or PC. No desktop shell, no native Android application and no helper program is needed to begin.
4. **Printers fetch their own work.** Current Epson and Star receipt printers can ask a web address for print jobs and open a cash drawer as part of a job. One print queue in the application replaces drivers, USB, Bluetooth and device discovery.
5. **Cards go through a provider's terminal.** Square Terminal first, driven from the server and hidden behind a small payment boundary, with a simulated provider built before the real one. The restaurant uses its own Square account. Card numbers never reach the product.
6. **Orders stay unchangeable.** A *check* groups one or more orders and carries the payments. A correction is a new record — a further order, a void, a refund — never an edit. This keeps G-10 (an order is exactly what was confirmed, created once) and gives the audit trail a till needs.
7. **The first till needs the internet.** It is protected by a second internet path and a written outage procedure, and it is not a restaurant's only till until E3 is finished (brief M-10).
8. **Offline means a store hub, decided later.** The honest way to keep one engine and work without the internet is the same application and PostgreSQL on a small computer in the restaurant. SQLite on devices would mean a second copy of the rules. The choice is a decision record at the start of E3, after a short trial.
9. **The MVP changes almost nothing now.** No table, endpoint or line of code. Two documentation changes are proposed: four more "not designed out" capabilities in NFR-032, and one constraint on the future hosting decision (section 5).
10. **Size.** E1 to E4 is roughly 1,040 to 1,610 founder hours (ESTIMATE): one to two years at 15–20 hours a week, after Stage A and after the parts of Stage C the till depends on. E5 is a second product and is not estimated.

## 2. The request, evaluated

### 2.1 The twelve modules, and where each already stands

| Module in the owner's vision | Where it stands in the approved brief | In this plan |
|---|---|---|
| Website ordering | Stage A (P-2…P-4); live in Stage C (M-2) | Unchanged |
| AI phone ordering | Stage B; Stage C if G-4 is met (M-12) | Unchanged |
| SMS and WhatsApp ordering | Stage D (F-1, F-3); wait for Q-002, Q-004, Q-005 | Unchanged |
| Payment processing integration | Stage C (M-3), after Q-006 | The payment boundary of section 9 serves both online and till payments |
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
| Square Terminal is a neutral component | It ties the restaurant to a Square account, and Square sells its own restaurant POS and offers its sellers conversational and voice ordering (notes §19e) | The plan names what would have to be better than Square's own till as an open question (PA-2) |
| Operations must continue offline, so the design must be offline-first | Four different failures hide in "offline" (section 8.1). A second internet path removes most of the commonest one at a small monthly cost | Offline is staged: redundancy and procedure first, software second |
| Offline card payments are a matter of design | They are the provider's feature. Square's Terminal API does not work offline [SNIPPET]; Stripe's server-driven mode does not either [SNIPPET] | Stated plainly in section 8.6: no offline card payment through the till in this design |
| A hardware-independent platform | True for screens, which only need a browser. False for printers and card readers, where each model is its own test | One reference kit (section 13); screens stay free |
| The till is "another ordering channel" | True for creating an order. A till also edits, splits, voids and takes money, which the present order model deliberately does not do | The check model of section 10 |

### 2.3 Complexity to leave out, and simpler alternatives

| In the request | Simpler alternative | Why |
|---|---|---|
| USB, Bluetooth, Wi-Fi, Ethernet, device discovery | Network printers that fetch their jobs; scanners that type like a keyboard | No drivers, no browser permissions, nothing to discover. The printer is given one address once |
| PWA, Tauri, native Android, bridge, local server — evaluated as peers | The plain web application first; a store hub only for offline; the others only if a requirement forces one | Each is a new platform to build, sign, update and test (section 7.3) |
| Event-driven workflows | Appended records in the database, read by whoever needs them | ADR-0010 already rejected announcements from inside a transaction; a message broker is a new running part with no requirement behind it |
| A payment abstraction for several providers | One narrow boundary, one real provider, one simulated provider | An abstraction designed from one example fits only that example. The simulated provider is the second example that keeps the boundary honest |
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
| A — POS Foundation | **E1** | Staff sign-in, hosting and enforced separation between restaurants are *prerequisites* from Stage C, not part of E1. A simulated payment provider and a simulated printer are added, so that E1 can be finished and tested with no hardware |
| B — Counter Service POS | **E2** | Menu editing by staff and item availability from the till are added. "KDS integration" becomes a basic kitchen screen. Multiple registers arrive here for free, because the server is the single record |
| C — Reliability and Offline | **E3** | Split in two: monitoring, backups, updates and a second internet path first; offline software second, behind a decision record |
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
| Payment | Cash, card, split tenders, refunds, tips, reconciliation | One state, `due_at_pickup`; a deferred simulated lifecycle (requirements Appendix A) | Everything | L | E1, E2 |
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
| Checks and payments | E1, or Stage C if it takes online payment | New tables; each existing order gets a check of its own; `payment_state` becomes a value worked out from the payments | Orders, lines, history, the confirm mechanism |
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
  PV[Payment provider]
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
| Provider-notification adapter | Receives a payment provider's signed notifications | One entry point, checked by signature, feeding the same payment commands |
| Payment port | Start a card payment, cancel it, ask its state, refund it | The engine holds the money rules; the provider is replaceable; a simulated provider makes every case testable |
| Two timed jobs | Settle payments whose outcome is unknown; compare our records with the provider's each day | Run as founder commands on a timer of the operating system. No worker platform is added |

**What is deliberately absent.** No message broker, no cache, no second service, no second database product, no code installed on tills. A timed job inside the application's own process, or a queue, would need a new decision record (ADR-0006 says "nothing else").

### 7.3 The client: five options compared

| Option | What it adds | Good for | Cost to a solo developer | Verdict |
|---|---|---|---|---|
| **Web application in a browser** (what exists) | Nothing | Every tablet, PC and all-in-one terminal; instant updates; one codebase | Lowest. Cannot open USB or Bluetooth devices freely | **Use for E1–E4** |
| The same, *installable* (a PWA: a site that installs like an app and can keep pages for use offline) | A service worker and a manifest | Full-screen kiosk feel; starting when the network is briefly down | Low to add. Its offline storage can be cleared by the browser, and it tempts a second copy of the rules on the device | Add the full-screen part when wanted. Do not build offline on it |
| Tauri desktop shell | A Rust-based native wrapper, an installer per operating system, code signing, an update channel | Direct USB and serial devices on Windows, macOS, Linux | High: a new language and toolchain, and installations to support | Not now. Only if a required device cannot be reached any other way |
| Native Android application | A second front end in Kotlin, or a wrapped web view; store distribution | Android all-in-one terminals with built-in printers | High: a second UI codebase (ADR-0006 chose one) | Not now. Reconsider if the reference kit becomes an Android terminal |
| Local hardware bridge | A small program on one machine in the restaurant that relays to USB or serial devices | Legacy printers and scales | Medium: an installed program to update and support per site | Not needed with printers that fetch their jobs |
| Local restaurant server (store hub) | The application and PostgreSQL on a small computer on site | Working without the internet | High in operations: updates, backups, certificates, hardware faults | Decide at E3 (section 8) |

**Why the browser is enough.** The three devices a counter needs are reachable without device code: printers fetch their jobs over the network; the card terminal is driven from the server; a barcode scanner types like a keyboard. The simpler rejected alternative — the browser calling a printer directly on the local network — works, but Chrome now asks each user for permission before a public page may reach a local device [SNIPPET, S-9], which is one more thing to go wrong on a Friday.

**When this would be outgrown.** A restaurant that must use a scale, a legacy serial printer, or a customer display wired to the till; or a decision for device-side offline. Each would be a decision record.

### 7.4 Hardware integration

| Device | How the product talks to it | Confirmed |
|---|---|---|
| Receipt printer | The printer asks an address for jobs every few seconds and reports the result. Epson calls this Server Direct Print; Star calls it CloudPRNT | Epson: the printer "periodically" asks a web server and prints the reply; TM-m30III and TM-T88VII are among the supporting models [SNIPPET, S-5]. Star: default asking interval 5 seconds on mC-Print3 and TSP100IV [SNIPPET, S-6] |
| Cash drawer | Wired to the receipt printer; opened by a command inside a print job | Star: the server "can control peripherals connected to the printer (e.g. cash drawer…)" [SNIPPET, S-6]. Epson: standard drawer port [NOT VERIFIED for Server Direct Print] |
| Kitchen printer | The same mechanism, on an impact printer that survives heat | Star SP700 series supports CloudPRNT [SNIPPET, S-6] |
| Card terminal | Server to provider to terminal (section 9) | Section 9 |
| Barcode scanner | USB, typing like a keyboard | Standard behaviour [NOT VERIFIED per model] |
| Kitchen screen | A browser page on any screen | Nothing to integrate |
| Customer-facing display | The card terminal's own screen shows the amount; a second browser page if an itemised display is wanted | — |

**The print queue.** A print job is a record: which printer, what to print, its state (waiting, sent, printed, failed) and how many attempts. Staff see a failed job on the till and can reprint or redirect it to another printer. A printer that stops asking for jobs is shown as offline after a set time. **Two limits to state plainly:** a delay of up to one asking interval before paper moves, and whether a drawer opens fast enough to feel instant is unmeasured — it is the first thing the hardware trial in E1 measures. If it is too slow, the fallback is the printer's own local network interface from the till's browser, with the permission prompt accepted once.

### 7.5 Many registers

Two tills in one restaurant are two browsers on one server record. Nothing synchronises between them: each reads the same check and refreshes on the tick (ADR-0010). Two people acting on one check at once is handled as two diners acting on one cart are today — a lock on the check and a change count (ADR-0008), with the loser told to look again.

### 7.6 Many restaurants, many locations, and modules

- **A location is a `restaurants` row.** Its menu, tax, hours, devices and staff assignments hang from it, as everything already does (ADR-0007).
- **Enforced separation is a Stage C prerequisite**, not a Stage E design: the restaurant is chosen from the signed-in staff member or the paired device, never from the request, and the database refuses a row of another restaurant. ADR-0007 already names this as needing its own decision record before two real restaurants share a system.
- **A group above locations** — one owner, three sites, one menu — is a parent record added when a group exists. Sharing a menu between sites is the hard part and is left to E5.
- **Modules** are a per-restaurant list of switched-on capabilities, read by the adapters. An adapter for a module that is off refuses politely. Nothing about pricing is implied (D-7).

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
2. **E3 decides between staying on O1 and building O3**, by a decision record, after a trial of at most 30 hours that runs the product on a small computer and pulls the network cable.
3. **O2 and O4 are not recommended.** O2 breaks the one rule the whole architecture is built on. If a later requirement forces device-side offline — a food truck with one tablet and no place for a hub — it should be limited to *capturing* a sale for later pricing by the engine, never pricing on the device.

**Why SQLite is not the answer here.** SQLite is a fine database. The obstacle is that the engine's data access is native PostgreSQL statements (ADR-0005), and its integrity rests on PostgreSQL's locks, constraints and triggers (data model §6). Running the engine on SQLite means writing and proving all of that a second time. A hub running PostgreSQL reuses it unchanged. That is the "strong technical justification" the owner asked for before changing the stack — and it points to *not* changing it.

**What O3 costs, honestly.** A hub is a server the founder operates in someone else's building: an encrypted disk, automatic updates that cannot fail half-way, a backup that leaves the building, a way to reach it for support without opening the restaurant's network, a certificate so browsers on the local network trust it, and a spare. Hardware is about $190 [SNIPPET, S-14]. The work is in the operations.

### 8.4 If a hub is built: who writes what

Conflicts are avoided, not resolved. Every kind of record has exactly one place that is allowed to write it.

| Record | Written by | Travels |
|---|---|---|
| Menu, prices, tax, hours, staff, devices, settings | Cloud | Down to the hub, as whole versions. The hub applies a version only if it is newer |
| Online orders (website, chat, voice) | Cloud | Down to the hub, to be shown and cooked |
| In-store checks, orders, tenders, cash movements, drawer sessions, kitchen status | Hub | Up to the cloud, as appended records |
| Status of an online order (accepted, ready) | Hub while it is the store's working system | Up to the cloud |
| Card payments | The payment provider is the authority; both sides record what it says | Both ways, by provider reference |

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
  Cloud->>Cloud: Apply once, ignore any (origin, sequence) already seen
  Cloud-->>Hub: Acknowledged up to n+1
  Cloud->>Hub: Menu version 57 and online order A-311
```

- **Exactly once.** Each record carries its origin and a sequence number from that origin. The receiver stores the highest number applied and ignores anything at or below it. Sending twice is harmless.
- **Clocks.** A hub's clock can be wrong. Order within one origin comes from the sequence, never from a time, as the data model already requires. Business days are opened and closed explicitly, not at a clock's midnight.
- **Order numbers.** Each origin issues its own series, so two places never issue the same number.
- **What is lost offline.** Online orders cannot reach the restaurant; the website should say so (pause ordering automatically when the hub has not been heard from). Card payments (section 8.6).

### 8.5 Failure scenarios

| Scenario | E2 (online, resilient) | With a hub (E3) |
|---|---|---|
| Internet line drops for a few seconds | The till shows "Reconnecting"; the ticket on screen is kept; the command is retried safely (it carries a label) or its result is read again | Not noticed |
| Internet line down for an hour | The cellular path takes over. If both fail: outage procedure — paper tickets, cash, entered afterwards | The store works. Online ordering pauses. Cards per section 8.6 |
| The restaurant's router fails | Till down. Outage procedure | Till down. Outage procedure. **No design in this plan survives this** |
| A till loses power in the middle of a sale | The sale is on the server up to the last accepted command; the till reopens the ticket | The same, from the hub |
| A printer runs out of paper or goes offline | The job stays "waiting", then "failed"; the till offers another printer or a retry | The same |
| The provider does not answer after a card was presented | The payment is "unknown". The till will not charge again; it asks the provider until it knows (section 9.3) | The same, when the internet returns |
| The same command arrives twice | The second is recognised by its label and returns the first result | The same; and between hub and cloud by sequence |
| Two tills act on one check | One wins; the other is shown the new state | The same |
| The cloud service is down | Till down. Outage procedure | The store works |
| The hub fails | — | Tills fall back to the cloud if the internet is up; otherwise outage procedure. A spare hub is restored from the cloud |

### 8.6 Offline is not the same as offline card payments

- **A card payment needs the provider.** The till in this design never sees a card, so it cannot store one to charge later. Only the provider's own device can do that.
- **Square.** A forum answer reviewed by Square staff says the Terminal API does not support offline mode; Square's own till application on the same hardware does, storing payments on the device for upload within a set window [SNIPPET, S-1, S-2]. So offline card payments exist on Square hardware but **not for a third-party till driving the terminal**.
- **Stripe.** Its smart readers support offline mode, but Stripe's documentation says the server-driven integration and the JavaScript SDK do not; the mobile SDK does [SNIPPET, S-4]. Offline cards on Stripe would therefore need a native application — the path section 7.3 avoids.
- **So, in this design, while the internet is down:** cash; or a card taken on the restaurant's separate standalone terminal and recorded in the till as an "external card" tender with a reference typed by staff; or no card. A provider's offline payments also carry the risk that a stored card is later declined, and that loss is the restaurant's.
- **To confirm** before E2 is specified: the provider's current documentation, read directly, since both findings above are search summaries.

## 9. Payments

### 9.1 Principles

1. **The product never receives a card number.** The terminal takes the card and speaks to the provider. The product sends an amount and receives a result and a reference. Square states that its terminal "ensures PCI compliance" for the hardware side [SNIPPET, S-3].
2. **The product's own compliance position is not established.** No authoritative statement was found on what a third-party till that drives a terminal must itself validate under PCI DSS [SNIPPET, S-12]. This goes to the provider's developer support and into Q-006 before any real payment.
3. **The restaurant is the merchant.** It connects its own provider account; money goes from the customer to the restaurant. The product does not hold or pass on money. This is the recommended answer to D-1 for in-person payment and is not decided.
4. **Money rules live in the engine.** What is owed, what has been paid, whether a refund is allowed — decided by our records, in whole cents, in one transaction. The provider is asked to move money; it is not asked what a check owes.
5. **A simulated provider comes first** (the pattern of REQ-085): approve, decline, cancel, time out, answer late, answer twice. Every rule is tested against it before a real terminal exists.

### 9.2 The boundary

Four operations, deliberately few: **start** a card payment for an amount on a named terminal; **cancel** one not yet completed; **ask** the state of one; **refund** a completed one, in whole or part. Plus one inward path: the provider's signed notification that a payment changed state. Everything else — tips, receipts, surcharges — is our data, not the boundary's.

Stripe Terminal's server-driven integration has the same shape [SNIPPET, S-4], which is some evidence the boundary is not Square-shaped. It is not designed further until a second provider is actually wanted.

### 9.3 A card payment, step by step

```mermaid
stateDiagram-v2
  [*] --> Requested: staff choose Card
  Requested --> InProgress: provider accepted the request
  Requested --> Failed: provider refused the request
  InProgress --> Approved: provider reports completed
  InProgress --> Declined: provider reports declined
  InProgress --> Cancelled: staff or customer cancelled
  InProgress --> Unknown: no answer within the wait
  Unknown --> Approved: provider asked — completed
  Unknown --> Declined: provider asked — not completed
  Unknown --> Cancelled: provider asked — cancelled
  Approved --> [*]
  Declined --> [*]
  Cancelled --> [*]
  Failed --> [*]
```

1. Staff choose Card. The engine records a payment *attempt* with its own unique label, in a committed transaction, **before** anything is sent.
2. The engine sends the request to the provider with that label as the provider's idempotency key. A repeat of the request cannot create a second charge.
3. The terminal shows the amount; the customer pays or cancels.
4. The result arrives two ways — the provider's notification, and the till asking — whichever is first. Both lead to the same command, which applies a result once.
5. **Unknown is a state of its own.** While an attempt is unknown, the check cannot be closed, another card attempt for the same amount cannot be started, and the till says so in plain words. A timed job keeps asking the provider. A person can resolve it by hand only with an override, which is recorded.
6. On approval the tender is recorded, and if the check is now fully paid it closes — all in one transaction.

This is the same rule the product already follows for carts — after an unknown outcome, find out; never repeat blindly (api.md §5) — applied to money, where the provider's key makes the retry safe.

### 9.4 The rest

| Topic | Design at planning depth |
|---|---|
| Cash | A tender recorded at once, with the amount handed over and the change. A movement is written to the open drawer session in the same transaction. No session open → no cash tender |
| Split tenders | A check has many tenders; it closes when they sum exactly to what is owed. Splitting evenly gives the odd cent to the first share, by rule, and tests prove the shares always sum to the total |
| Split checks | By item or by seat: lines move to a new check before payment. An order's lines never change; only which check they are billed on |
| Tips | Entered on the terminal or on the till; stored as their own amount on the tender; never part of sales or tax |
| Refunds | A new record pointing at the original tender, for an amount up to what remains un-refunded. Card refunds go through the boundary; cash refunds move the drawer. Always a named person and a reason; above a set amount, an override |
| Voids | Before payment: a void record on a line or a check, with person and reason. After payment: a refund, never a void |
| Surcharges and fees | Not planned. Card surcharging is restricted by law in some places — part of Q-006 |
| Reconciliation | Each day, the provider's list of payments is compared with ours by reference and amount. Three reports: ours without theirs, theirs without ours, amounts that differ. Expected count of each: 0 |
| Disputes | Shown from the provider; handled by the restaurant with the provider |
| Platform fee | Square's current documentation shows an application fee on a terminal checkout; older answers said it was unsupported [SNIPPET, S-11]. Whether to take one is D-7 and is not assumed |
| Testing without hardware | Square's sandbox has no physical terminal; fixed test device identifiers produce set outcomes [SNIPPET, S-11]. Real-device tests need a real terminal and a real account in a controlled test |

### 9.5 Costs to the restaurant

Square Terminal about $299; in-person fee 2.6% + 15¢ on Square's free plan [SNIPPET, S-10]. Stripe's reader about $249 for the WisePOS E [SNIPPET, S-15]; its US in-person fee was not confirmed. These are the restaurant's costs, not the product's, and they matter for the pitch: a restaurant already on another processor will compare.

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
| Tender | Method, amount, tip, change given, provider reference | Appended | E1 |
| Payment attempt | One try at a card payment and each change of its state | Unique label per attempt; states of section 9.3 | E1 |
| Refund | Which tender, amount, person, reason, provider reference | Sum of refunds ≤ tender, enforced under a lock | E2 |
| Drawer session; cash movement | Opening float, closing count, variance; each movement in or out | One open session per register | E2 |
| Tax category; order tax line | Which rate an item carries; tax per rate per order | Replaces the single rate when needed | E1 |
| Kitchen station; kitchen ticket; ticket item | Where an item is cooked; what was sent; item progress | Routing by item category | E2 basic, E4 full |
| Printer; print job | A printer and its address token; a job and its state | Section 7.4 | E1 |
| Override | Who approved what, for whom, when, why | Appended | E1 |
| Business day | The trading day a sale belongs to | Opened and closed explicitly | E2 |
| Customer | Name, keyed fingerprint of phone, consent facts | Privacy rules first (section 12) | E2 (Should) |
| Dining table; seat; floor section | Layout and status | — | E4 |
| Outbox record; hub checkpoint | Records awaiting delivery; the last sequence applied per origin | Only if a hub is built | E3 |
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

## 11. APIs and record contracts

Outline only; `software-architect` writes the contracts per sub-phase in [api.md](api.md)'s conventions (JSON over HTTP, typed outcomes, structured errors — ADR-0011).

### 11.1 API groups

| Group | For | Examples of commands | Authentication |
|---|---|---|---|
| `/api/register/…` | The till | Open a ticket; add, change, remove a line; hold; send; open, split, merge, void a check; add a tender; start, cancel, ask a card payment; refund; open, count, close a drawer session; paid in, paid out; no-sale | Paired device **and** signed-in staff member |
| `/api/kitchen/…` | Kitchen screens | List tickets for a station; start, ready, bump, recall an item or ticket | Paired device |
| `/api/print/…` | Printers | Ask for the next job; report a result | A secret token in the printer's address, one per printer |
| `/api/provider/…` | Payment providers | Receive a notification | The provider's signature on each message |
| `/api/manage/…` | Managers | Menu, staff, devices, tables, reports, day close | Signed-in staff member with the permission |
| `/api/hub/…` | A store hub (E3, if built) | Deliver records; fetch reference data; acknowledge | Mutual credentials issued at installation |
| `/api/stream/…` | All screens | The existing tick, with channels for register and kitchen | As the screen's own group |

**Two rules that differ from the diner API, and why.**

- **Money commands carry an idempotency key.** The diner API has none, on purpose: a cart command that may or may not have happened is harmless to look up (api.md §5). A tender is not — "did the customer pay?" must have one answer when a till retries after a dropped connection. The key is stored with the result, and a repeat returns that result.
- **Every command names the actor.** The engine already records who caused each change (NFR-030); the register adapter supplies a real staff identity and device in place of the fixed word "staff".

### 11.2 Record contracts ("events")

The owner asked for event contracts. The recommendation is to define them as **records appended in the same transaction as the change they describe** — not as messages on a broker. They serve three readers: hub delivery (E3), reports, and any later integration (F-6).

Envelope, the same for every type: a unique identifier; the restaurant; the origin (cloud, or a named hub); a sequence number within that origin; the type; a schema version; the time by the origin's clock, for display only; the actor (staff member and device); the payload.

| Type | Payload carries | First needed |
|---|---|---|
| `check.opened`, `check.closed`, `check.voided` | Check reference, type, table, totals | E3 |
| `order.created` | The order as stored: lines, options, prices, tax, menu revision | E3 |
| `order.status_changed` | Order reference, from, to, reason | E3 |
| `adjustment.recorded` | Kind, amount, reason, approver | E3 |
| `tender.recorded`, `refund.recorded` | Method, amounts, provider reference | E3 |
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
| Card data | Never received, stored, logged or typed (section 9.1). No field anywhere accepts a card number | Keeps PCI scope as small as it can be; confirm under Q-006 |
| Provider credentials | The restaurant authorises the product through the provider's own sign-in; the resulting tokens are encrypted at rest, least scope, refreshable, revocable. Notifications are verified by signature | They can move money |
| Encryption | HTTPS everywhere (the owner's rule for production). Database and backups encrypted at rest by the host. A hub's disk encrypted | — |
| Backups | Automatic, daily at least, with point-in-time recovery where the host offers it; kept off the main system; **a restore practised before any pilot and on a schedule** | A backup that has never been restored is a hope |
| Updates | The cloud updates with schema changes that the old and the new version can both run against. A hub updates itself only outside service hours, keeps the previous version, and returns to it if a health check fails | A till that updates itself at 7 pm on a Friday is a lost service |
| Monitoring | Is the service up; is each restaurant's till, printer and terminal heard from; payments stuck in "unknown"; failed print jobs; failed backups. Alerts to the founder | G-5: the restaurant runs without continuous founder help, which needs the founder to know first |
| Customer data | A customer record needs a stated purpose, retention and deletion; marketing use waits for Q-002 and Q-004 | The brief's standing rule on consent |
| Recovery | Each device is replaceable in minutes: a till is a browser and a pairing code; a printer is one address; a terminal is re-paired with the provider | No state lives on a device |

## 13. Hardware

### 13.1 What to standardise, and what to leave free

| Device | Recommendation | Reason |
|---|---|---|
| Screens (till, kitchen, manager) | **Leave free.** Any tablet, PC or all-in-one terminal with a current browser | The till is a web page. This is where "hardware-independent" is true and costs nothing |
| Receipt printer | **Standardise on one model** that fetches its own jobs, on a network cable | Every printer model is its own test of paper width, cutter, drawer port and status reporting |
| Kitchen printer | One impact model that fetches its own jobs; or a kitchen screen instead | Thermal paper blackens near heat |
| Cash drawer | Any standard printer-driven drawer | It is opened by the printer |
| Card terminal | The first provider's own terminal | Section 9 |
| Scanner | Any USB scanner that types like a keyboard | Only if the restaurant sells packaged goods |

**Connections.** Network cable for everything that does not move (printers, fixed tills, hub). Wi-Fi for tablets carried around and for the card terminal if it must move. USB only between scanner and till, and drawer and printer. **Bluetooth is avoided**: pairings drop, and a browser cannot rely on them.

### 13.2 Prices found

Retail listings seen in search summaries on 2026-12-18. They move; none is a quotation.

| Item | Price | Tag |
|---|---|---|
| Square Terminal | $299 | [SNIPPET, S-10] |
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
| Hub (only if E3 chooses it) | One mini PC, and a spare | about $190 each | — |
| **Founder's development kit** | One receipt printer, one drawer, one card terminal; a kitchen printer when E2 starts | $800–$1,000; $1,250–$1,500 with the kitchen printer | — |

Who buys a restaurant's kit — the restaurant, or the product as part of a price — is a pricing decision (D-7). **Every purchase, and opening any provider account, is a paid commitment or an acceptance of terms and needs the owner's authorisation at the time** (workflow, production and real-world actions). Nothing here authorises one.

**For comparison.** The provider's own free till runs on the same $299 terminal with no other hardware. A restaurant will make that comparison (PA-2).

## 14. Testing strategy

| Layer | What it proves | How |
|---|---|---|
| Pricing rules | Totals, tax, discounts, splits are exact | A table of worked examples agreed with the owner, and generated cases: any split sums to its total; a refund never exceeds its tender |
| Engine on real PostgreSQL | Rules and constraints hold together | The existing harness (data model §9.6), extended |
| Concurrency | Two tills, one check: no double payment, no lost tender, no over-refund | The existing obligations style (data model §6.12): racing commands, repeated many times |
| Repeated and lost commands | A retry is harmless | Tests that drop the connection after the transaction commits, then retry |
| Payment boundary | Every state of section 9.3 | One test suite run against the simulated provider, and the same suite against the provider's sandbox |
| Print queue | Delivered once; failures seen | A simulated printer that asks, stalls, fails, reports late |
| Authorisation | Every command against every role; another restaurant's data | A generated matrix; the second-restaurant fixture |
| Financial integrity | The eight rules of section 10.3 | The check command run after every test run and before every acceptance; each rule also proven against a deliberately broken fixture |
| Migrations | Schema changes apply to empty and to previous versions | Existing validation (TASK-002) |
| Screens | The main journeys | A small number of end-to-end tests; touch targets and layouts checked at the reference sizes |
| Real hardware | Printer, drawer, terminal, scanner | Documented manual checks on the development kit, as the Mac and iPhone checks are today. Not in GitHub Actions |
| Failure drills | Every row of section 8.5 | Performed on the kit, written up, repeated before each pilot |
| A simulated service | Stability over hours | 500 checks over four hours on the kit (provisional), then the integrity check |
| Recovery | A backup restores | A timed restore into an empty system |
| Hub (if built) | Exactly-once delivery | Disconnect, duplicate, reorder and replay records; compare cloud and hub record by record |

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
4. The points PA-3 and PA-4 are answered by the provider, and the in-person part of Q-006 has an answer or a date.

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
| E1-06 | Payment boundary, simulated provider, payment attempts | M | The simulator produces every transition of section 9.3. While an attempt is unknown, the check cannot be closed and a second card attempt is refused. A notification delivered twice changes nothing. Two tills paying one check never overpay it |
| E1-07 | Repeat-safe money commands | M | Same label and same content returns the first result. Same label with different content is refused. Proven by dropping the connection after the commit |
| E1-08 | Audit trail and manager overrides | M | The application's database role cannot change or delete an audit record (tested as TASK-002 tests privileges). Every void, refund, discount and no-sale holds a person and a reason. An override holds two people |
| E1-09 | Print queue and simulated printer | M | A job is printed once. A job with no result after three attempts (p) is marked failed and shown on the till. A reprint is a new job marked as a reprint |
| E1-10 | Module switches | M | With the till module off, the till API refuses with a typed outcome and website ordering is unaffected |
| E1-11 | Financial integrity check | M | Reports each rule of section 10.3. Zero on the test data. Each rule detects its own deliberately broken fixture |
| E1-12 | Hardware trial on the development kit | M | Time from command to paper, and to the drawer opening, measured twenty times each and recorded. The print path is decided and written down. *Needs the kit's purchase authorised* |
| E1-13 | First real provider behind the boundary, in its sandbox | S | The suite that passes against the simulator passes against the sandbox, for the outcomes the sandbox can produce |

**Exit:** every Must accepted; integrity check zero; decision records of section 19.2 for this sub-phase accepted.

### 15.4 E2 — Counter-service till

**Goal:** a cashier takes an order, takes cash or card, the kitchen receives it, and the day closes with numbers that agree.

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| E2-01 | Register screen for touch | M | A trained person rings the standard five-item test order, with options, in under 30 seconds (p). Usable from 1024×768 upward. The running total always equals the engine's |
| E2-02 | Held tickets | M | Hold, list, recall. A held ticket survives closing the browser. Two held tickets never mix lines |
| E2-03 | Cash: tender, change, drawer | M | Change shown equals cash handed over minus what is owed. The drawer opens only for a cash tender, a cash refund, or a permitted and recorded no-sale |
| E2-04 | Card on the real terminal | M | Every case of E1-06 repeated on the terminal in the provider's test mode. Network pulled during a payment: no second charge; the attempt resolves after reconnection |
| E2-05 | Split tender | M | Cash plus card on one check; three cards on one check; the check closes only when paid exactly |
| E2-06 | Receipts | M | Printed on closing; reprint on request, marked as a copy. Shows the restaurant's legal details, tax by rate, tender and tip (content confirmed under Q-006) |
| E2-07 | Drawer sessions | M | One open session per register. Opening needs a counted float; closing needs a count entered before the expected figure is shown. Variance equals counted minus expected. Paid in and paid out need a reason |
| E2-08 | Voids and refunds | M | A void before payment and a refund after it each need their permission, a reason, and above $20 (p) an override. A refund never exceeds what remains of its tender, even when two are attempted at once |
| E2-09 | Kitchen, basic | M | Sending an order prints a kitchen ticket and shows it on the kitchen screen within two seconds (p) of the till's confirmation. Bump and recall work. A failed print is visible on the till |
| E2-10 | One order list for every channel | M | Website, chat and till orders appear in one list with their channel and payment state (M-3). Accepting, readying and collecting work for each |
| E2-11 | Day close and reports | M | Sales, tax by rate, tenders by method, channel, staff member, discounts, voids, refunds, tips, cash variance. Every total equals the integrity check's own sums. A closed day's report never changes. Export as a file |
| E2-12 | Item availability from the till | M | Marking an item unavailable removes it from the website and chat within one tick (BR-008) |
| E2-13 | Several registers | M | Two tills in one restaurant; the concurrency tests of section 14 pass |
| E2-14 | Daily reconciliation with the provider | M | The three difference lists of section 9.4 are empty on a clean day. A planted difference is reported |
| E2-15 | Outage behaviour and written procedure | M | A dropped connection shows "Reconnecting" and keeps the ticket. The one-page procedure is practised once on the kit |
| E2-16 | Installation runbook | M | A kit is set up from boxes to first sale in under two hours (p) by following it |
| E2-17 | Training mode | S | Training sales appear in no report and say so on the receipt |
| E2-18 | Customer lookup by phone | S | Finds earlier orders for that restaurant only. Privacy rules written first |
| E2-19 | Receipt by email or text | C | Waits for Q-002 and Q-004, and is a customer communication needing the owner's authorisation |

**Exit:** every Must accepted; all section 8.5 drills for E2 performed; section 18's first list met before any restaurant uses it.

### 15.5 E3 — Reliability and offline

**Goal:** the till can be a restaurant's only till.

| ID | Item | P | Acceptance criteria (planning depth) |
|---|---|---|---|
| E3-01 | Monitoring and alerts | M | The founder is alerted within five minutes (p) when: the service is down; a restaurant's till, printer or terminal has not been heard from during its opening hours; a payment is unknown for over ten minutes; a print job failed; a backup failed |
| E3-02 | Recovery targets, and a restore drill | M | The owner sets how much may be lost and how long a restore may take (R: five minutes; two hours). A timed restore meets both |
| E3-03 | Safe updates | M | An update is applied during a simulated service with no failed command. The previous version is restored in under ten minutes (p) |
| E3-04 | Second internet path in the reference installation | M | The main line is unplugged during a sale: the sale completes, or is retried safely, within 60 seconds (p) |
| E3-05 | Offline decision | M | A trial of at most 30 hours runs the product on a small computer with the cable pulled. A decision record chooses: stay online-only, or build the hub |
| E3-06 | Hub: installation image and local trust | M* | A hub is installed from nothing in under one hour (p). Tills reach it over a connection the browser trusts |
| E3-07 | Hub: reference data from the cloud | M* | A menu change in the cloud reaches the hub within one minute (p) when connected. An older version never replaces a newer one |
| E3-08 | Hub: records to the cloud, exactly once | M* | After disconnecting, duplicating, reordering and replaying, cloud and hub hold the same records, each once |
| E3-09 | Hub: order numbers per origin | M* | Numbers issued offline never collide with numbers issued in the cloud |
| E3-10 | Hub: updates and replacement | M* | An update outside service hours that fails its health check returns to the previous version by itself. A failed hub is replaced from the cloud in under one hour (p) |
| E3-11 | Website pauses when the store is unreachable | M* | When the hub has not been heard from for three minutes (p), the website stops taking orders and says so; it resumes by itself |
| E3-12 | Offline drills | M* | Every row of section 8.5 performed on the kit and written up |

\* Must only if E3-05 chooses the hub.

**Exit:** section 18's second list met.

### 15.6 E4 — Full-service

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

### 15.7 E5 — Advanced management (listed, not planned)

Self-service kiosk · groups of locations and shared menus · inventory counts, then ingredients, purchasing, suppliers and food costing · analytics beyond reports · customer accounts, loyalty and marketing (after Q-002, Q-004). Each is a product decision of its own, with its own evidence.

## 16. Estimates

Founder hours with AI assistance, in the manner of requirements §10.4, which puts Stage A at 205–325 hours. They cover specification, directing the implementation, reviews and rework. **ESTIMATE throughout.**

| Sub-phase | Hours | Weeks at 15–20 h | Made up of |
|---|---|---|---|
| **E1** Foundation | **180–280** | 9–19 | Checks and tenders 40–60 · pricing 30–50 · staff, roles, devices 35–55 · payment boundary and simulator 40–60 · print queue 15–25 · audit, overrides, integrity check 20–30 |
| **E2** Counter service | **260–400** | 13–27 | Register screens 70–110 · cash and drawer sessions 30–45 · real terminal and reconciliation 45–70 · voids and refunds 20–30 · kitchen and real printing 35–55 · reports and day close 35–50 · runbooks, outage procedure, training mode 25–40 |
| **E3** Reliability and offline | **300–480** | 15–32 | Monitoring, restore, safe updates, second line 60–90 · trial and decision 20–30 · hub 220–360. **Without a hub: 80–120** |
| **E4** Full service | **300–450** | 15–30 | Tables 40–60 · open checks, rounds, seats 60–90 · split, merge, transfer 50–75 · courses and stations 70–105 · tips, service charges, server reports 40–60 · table QR 40–60 |
| **E1–E4** | **1,040–1,610** | 52–107 | — |
| E5 | Not estimated | — | A separate product |

**What the figures leave out:** the Stage C prerequisites of section 15.1; legal advice; selling, installing and supporting at a restaurant; waiting for hardware; and anything a first installation teaches.

**How far to trust them.** Stage A's own estimate has not yet been tested against a finished slice. When it has, these should be scaled by the same factor. Work on real hardware and the hub are the least certain; a doubling there would not be surprising. Without AI assistance, at Stage A's ratio, E1–E4 would be about 2,000–3,000 hours.

**In calendar terms:** E1 and E2 together are five to eleven months of part-time work *after* their prerequisites. A sole-till pilot needs E1 to E3: roughly nine to eighteen months from the day E1 starts if a hub is built, six to twelve if not — plus the thirty days of section 18.2.

**Money, beyond hours:** the development kit, $800–$1,500 once; card fees on any real-card test; hosting (a Stage C decision); a restaurant's kit (section 13.3). All need authorising when they arise.

## 17. Risks and mitigations

| # | Risk | Mitigation |
|---|---|---|
| 1 | **Building a till nobody asked for.** No restaurant has been asked; the provider gives its sellers a till for nothing | The gate of section 15.2; the till questions of section 19.3; F-6 kept as the cheaper answer to the same problem |
| 2 | **Size.** One to two years part-time, on top of a Stage A the brief already calls large for one person (brief risk 5) | Sub-phases that each end in something usable and can each be the last; E5 left out; estimates re-scaled after Stage A's first slice |
| 3 | **Distraction from the MVP** | This plan changes no code, schema or task. Two documentation changes only (section 5) |
| 4 | **Wrong money** — a total, a tax, a split | Rules in one engine; worked examples checked against a real restaurant's receipts; the integrity check; daily reconciliation |
| 5 | **A customer charged twice, or not at all** | The unknown state; the provider's idempotency key; never retry blind; the timed settling job |
| 6 | **Failing during service as the only till** | Alongside first (M-10); sole till only after E3; monitoring; a practised outage procedure; agreed support hours (D-11) |
| 7 | **Dependence on one payment provider**, which also competes | The boundary and the simulated provider; a second provider only when wanted. Whether the provider's terms allow a competing till to drive its terminal is unconfirmed (PA-3) |
| 8 | **Printer delay or drawer delay** from the fetch model | Measured in E1-12 before any screen is built; a stated fallback (section 7.4) |
| 9 | **Hardware variety** | One reference kit; screens free; other models only when a paying restaurant needs one |
| 10 | **A hub in every restaurant** becomes the founder's second job | Decided only at E3, after a trial; online-only with a second line is a legitimate final answer |
| 11 | **Law**: payments, sales tax, tips, receipts, surcharges, the product's own PCI position | Q-006 answered before any real payment; nothing here is legal advice |
| 12 | **Theft by insiders** | Appended audit records; permissions in the engine; overrides; blind drawer counts; reports of voids, refunds and no-sales by person |
| 13 | **Lost data** | Backups kept elsewhere; a restore practised and timed; no state on any device |
| 14 | **Browsers and tablets change under us** — sleep, updates, local-network prompts | No dependence on local-network calls or browser storage; the reference kit re-tested after browser updates |
| 15 | **The facts in this plan are search summaries** and vendors change terms | Each is tagged; the ones that decide a design (PA-3, PA-4) are confirmed from the vendor before E1 |
| 16 | **Tax rules differ by place and item** | The till applies a restaurant's own categories and rates, checked against its receipts; it is not a tax-advice engine |

## 18. Readiness for a first installation

Two levels, because the brief's own rule is that the product is never the only way to order (M-10). Provisional numbers are the owner's to set.

### 18.1 A pilot *beside* the restaurant's existing till — after E2

1. Stage C's go-live gates are met: HTTPS hosting, staff sign-in, enforced separation, Q-006 and Q-007 answered, the tax calculation checked against the restaurant's own receipt.
2. Every Must of E1 and E2 is accepted, with its reviews passed, including the focused reviews for payments, authentication and migrations.
3. The integrity check reports zero over the simulated service of section 14, and over ten days (p) of the founder ringing test sales daily.
4. Every E2 drill of section 8.5 has been performed on the reference kit and written up.
5. Reconciliation with the provider is empty for five consecutive days (p) in test mode.
6. A restore has been performed within the agreed time.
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
3. If a hub was chosen: every offline drill passed in that building, and a spare hub is on hand.
4. Measured availability during the restaurant's opening hours over those thirty days is at or above the level the owner sets (R: 99.9%, about 20 minutes in a month of 12-hour days).
5. A paper fallback — a receipt book and a cash float — is kept on site and staff know where.
6. Spare paper, and a second device that can become the till in five minutes.
7. The owner decides, on those results, that M-10 may be relaxed for this restaurant. That is a change to the brief.

## 19. Proposed changes, decisions and open points

### 19.1 Changes to approved documents — none is in force until approved

| # | Document | Proposed change |
|---|---|---|
| **PC-1** | [product-brief.md](product-brief.md) | Add Stage E. **§2**: "Delivery, QR-code ordering and dine-in table management remain excluded (OC)" becomes "…remain excluded from Stages A to D (OC). A native point of sale, with dine-in tables and ordering from a table's QR code, is planned as Stage E and is not committed (OC, 2026-12-18)." **§6**: title "in five stages"; a table row "**E — Native POS** · The product's own till: counter service, then reliability, then full service · Customer evidence, at the gate in pos-plan.md §15.2 · Yes; each real-world action authorised by the owner"; a new **§6e** naming sub-phases E1–E5 and pointing to this plan, stating that Stage E follows Stage C, absorbs F-7 and F-8, and stands beside F-6 as the alternative answer to risk 3. **§10**: the rows "QR-code ordering; dine-in table management" and "Replacing the restaurant's POS, or its sales and tax reporting" gain "Excluded from Stages A to D; planned for Stage E". **§14**: a new risk — this plan's risks 1 and 2. **§16**: a new decision, D-20, "Whether and when Stage E starts", not decided. Stages A to D, their priorities and M-10 are unchanged |
| **PC-2** | [requirements.md](requirements.md), NFR-032 | Add to the list of later capabilities that are not designed out and for which nothing is built: "(4) payment recorded separately from the order, in more than one part and by more than one method; (5) orders that are not for pickup, and orders entered by staff, including while online ordering is closed; (6) a bill that groups more than one order; (7) a record created where the server could not be reached, delivered later exactly once." Its acceptance text changes "three later capabilities" to "seven" |
| **PC-3** | [architecture.md](architecture.md) §10; [data-model.md](data-model.md) §12 | One bullet for each of (4)–(7), saying how it is added later and what is not redone, taken from section 6 of this plan. Written by the two architects' roles when PC-2 is approved |
| **PC-4** | [architecture.md](architecture.md) §12, Group 5 | One line: "Whatever hosting is chosen, the application and PostgreSQL remain able to run together on one ordinary Linux machine, and no proprietary service of the host sits in the path of a request." Becomes a criterion in the hosting decision record |
| **PC-5** | [customer-discovery-kit.md](customer-discovery-kit.md) §2 | Add the till questions of section 19.3 to the interview guide |

PC-2 and PC-3 are the only changes that touch Stage A's baseline, and they add no work to it: they give reviewers a rule to check a design against.

### 19.2 Decision records Stage E will need — none proposed now

| Decision | Needed before |
|---|---|
| Hosting, with PC-4 as a criterion | Stage C |
| Staff and device authentication | Stage C; extended at E1 |
| Enforced separation between restaurants | Stage C |
| The check, tender and payment-attempt model; idempotency keys on money commands (an addition beside ADR-0008, which stays as it is for carts) | E1 — or Stage C if it takes online payment |
| The payment boundary and the first provider | E1 |
| Timed jobs (a departure from ADR-0006's "nothing else" if they run inside the application) | E1 |
| The printing path | E1, after the hardware trial |
| The offline approach | E3 |
| Any client beyond the browser (desktop shell, native Android) | Only if a requirement forces it |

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
| PA-2 | What this till must do better than the provider's own free till for a restaurant to choose it | Restaurants; then the owner |
| PA-3 | Whether the provider's developer terms allow a competing till to drive its terminal, and what the product itself must validate under PCI DSS | The provider's developer support; Q-006 |
| PA-4 | Offline card payments for a third-party till: confirm from the provider's own documentation | Reading the primary documentation before E2 is specified |
| PA-5 | Whether printers that fetch their jobs are fast enough, and open a drawer fast enough | E1-12 |
| PA-6 | Tax by item, tips, receipt contents, surcharges for the first restaurant's location | Q-006 |
| PA-7 | Whose payment account takes in-person payments (R: the restaurant's own) | Owner — D-1 |
| PA-8 | How modules and hardware are priced | Owner — D-7 |
| PA-9 | Whether Stage C takes online payment, which would bring the check model forward | Owner — D-1, M-3 |
| PA-10 | Stage E or F-6 first | Owner, on the answers to 19.3 |
| PA-11 | Founder support hours when a restaurant depends on the till | Owner — D-11 |

## 20. Sources

All seen as search summaries on 2026-12-18; no page was opened. Each is a lead to confirm.

| # | Source |
|---|---|
| S-1 | Square developer forum, "How Square terminal work in offline mode?" — <https://developer.squareup.com/forums/t/how-square-terminal-work-in-offline-mode/13703> |
| S-2 | Square help, "Process offline payments" — <https://squareup.com/help/us/en/article/7777-process-offline-payments> |
| S-3 | Square developer documentation, Terminal API overview — <https://developer.squareup.com/docs/terminal-api/overview> |
| S-4 | Stripe documentation: Terminal for POS partners — <https://docs.stripe.com/extensibility/terminal-for-pos-partners>; offline payments — <https://docs.stripe.com/terminal/features/operate-offline/overview>; readers — <https://docs.stripe.com/terminal/readers> |
| S-5 | Epson, Server Direct Print FAQ — <https://www.epson.pt/pt_PT/faq/KA-01044/contents?loc=en-us>; Odoo documentation, Epson Server Direct Print — <https://www.odoo.com/documentation/master/applications/sales/point_of_sale/configuration/epson_server_direct_print.html> |
| S-6 | Star Micronics, CloudPRNT client settings — <https://star-m.jp/products/s_print/sdk/StarCloudPRNT/manual/en/client.html>; "What is CloudPRNT" — <https://star-emea.com/what-is-cloudprnt/> |
| S-7 | Receipt printer listings: SHI (Epson TM-m30III, TM-T88VII) — <https://www.shi.com/product/45813096/Epson-OmniLink-TM-m30III>; CDW (Star mC-Print3) — <https://www.cdw.com/product/star-mc-print3-thermal-3-cutter/6806941>; Staples (Star mC-Print3, TSP143IV) |
| S-8 | Kitchen printer listings: WebstaurantStore and CDW (Epson TM-U220B); Newegg and Staples (Star SP742 CloudPRNT) |
| S-9 | Chrome for Developers, "Local Network Access" permission prompt — <https://developer.chrome.com/blog/local-network-access> |
| S-10 | Square help, fees and pricing — <https://squareup.com/help/us/en/article/5068-fees-and-pricing>; NerdWallet, Square fees 2026 — <https://www.nerdwallet.com/business/software/learn/square-fees> |
| S-11 | Square developer documentation: take payments and collect fees — <https://developer.squareup.com/docs/payments-api/take-payments-and-collect-fees>; sandbox testing — <https://developer.squareup.com/docs/devtools/sandbox/testing> |
| S-12 | Square, PCI compliance guide — <https://squareup.com/guides/pci-compliance>; Square developer forum, an unanswered question on a platform's own PCI validation — <https://developer.squareup.com/forums/t/pci-dss-which-saq-for-an-oauth-platform-that-redirects-buyers-to-payment-links/28882> |
| S-13 | Cellular backup: UScellular — <https://customer.uscellular.com/products/failover-internet/>; Verizon — <https://www.verizon.com/business/products/internet/lte/>; two secondary cost guides |
| S-14 | Best Buy listing, mini PC with Intel N150 and 16 GB |
| S-15 | Reseller help page listing Stripe readers — <https://intercom.help/daysmart-payments/en/articles/10159624-available-devices-with-stripe>; Stripe Terminal — <https://stripe.com/en-us/terminal> |
| S-16 | CDW and Newegg listings, APG Vasario cash drawers |
| S-17 | Tablet prices in 2026 buying guides (TechRepublic, BGR, others) — conflicting on the iPad |
| S-18 | Newegg listings, 15.6-inch all-in-one POS terminals |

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

**Created:** this document. **Changed, without change of meaning:** [discovery-notes.md](discovery-notes.md) §2 (the owner's request and answer, verbatim); [open-questions.md](open-questions.md) (Q-033 and Q-034 raised and resolved); [product-brief.md](product-brief.md) §10 (a one-line pointer to this plan, as Q-034 option 2 provides); [README.md](README.md) (index row); `HANDOFF.md` (status line). **Not changed:** requirements, architecture, data model, API, security, UI design, the discovery kit, every decision record, every task.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-18 | First draft, under the owner's resolutions of Q-033 (option 1) and Q-034 (option 2) | — |
