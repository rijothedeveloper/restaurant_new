# Product brief

| | |
|---|---|
| **Status** | Approved |
| **Owner** | product-manager |
| **Approved by / on** | Product owner, 2026-12-12 |
| **Last changed** | 2026-12-18 (a pointer only; see the change log) |

What Logic Shades Inc. is building, for whom, in what order, and how it will know whether
it worked. The product owner approves this document; `business-analyst` then turns it
into numbered requirements. Evidence is not repeated here: "notes §n" points to
[discovery-notes.md](discovery-notes.md), "Q-00n" to [open-questions.md](open-questions.md),
and "the kit" to [customer-discovery-kit.md](customer-discovery-kit.md).

## 1. How to read this document

- **OWNER-CONFIRMED (OC)** — the owner decided it, or stated it as a fact about their situation (notes §1–2).
- **ASSUMPTION (A)** — believed or proposed, not tested. **RECOMMENDATION (R)** — the product manager's advice; it becomes a decision only if the owner adopts it. Every proposed number is R.
- **Nothing is CUSTOMER-VALIDATED.** No restaurant has been interviewed, shared data, signed or paid. Every statement about what restaurants need or will pay for is market research or assumption.
- **Costs are marked MEASURED or ESTIMATE.** As of 2026-12-12 nothing has been measured.

**Identifiers** are permanent and never reused: O objectives, G goals, P prototype
capabilities (Stages A, B), M commercial MVP capabilities (Stage C), F future ones
(Stage D), I order-integrity requirements, E evaluation measures, V dashboard measures,
OR reliability scenarios, C costs, S stop or change signals, D decisions, L learning rules.

**What the approval covers (OC).** The owner approved this brief on 2026-12-12: the
vision, the four stages, the scope and exclusions, and the goals. The approval does not
turn anything labelled A or R into a decision; the decisions the owner made with it are
listed at the head of section 16. Every proposed numerical target stays provisional
until the requirement that uses it is approved. **The approval authorises no paid
service, subscription, infrastructure expenditure or external pilot commitment**; each
needs the owner's separate, explicit authorisation.

## 2. Vision and value proposition

**Vision (OC).** An AI-powered ordering platform through which a restaurant receives and
manages **pickup** orders. The vision has eleven named parts, all kept; the stages in
section 6 narrow what is built first and delete nothing.

| # | Part of the vision | Where it first appears |
|---|---|---|
| 1 | Website ordering through a shopping cart | Stage A (P-2…P-4); live in Stage C (M-2) |
| 2 | Website conversational AI chat | Stage A (P-5…P-8, P-16, P-18); live in Stage C (M-13) |
| 3 | SMS conversational ordering | Stage D (F-1) |
| 4 | WhatsApp conversational ordering | Stage D (F-3) |
| 5 | AI voice telephone ordering | Demonstrated in Stage B (P-20…P-24); live in Stage C if G-4 is met (M-12), otherwise Stage D (F-2) |
| 6 | Missed-call recovery | Stage D (F-4) |
| 7 | Centralised restaurant dashboard | Stage A (P-9…P-13); completed in Stage C (M-3…M-9) |
| 8 | Restaurant-configurable online payment | Not in Stage A: simulated online payment is documented as deferred optional scope (D-2, decided). Live in Stage C (M-3), after Q-006 |
| 9 | Pay at pickup | Stage A, as the only way to pay (D-2, decided); Stage C (M-3) |
| 10 | Centralised menu and availability management | Stage A: one menu every interface obeys (P-1, P-2, P-7). Stage C: staff mark items unavailable (M-8), the founder maintains the menu (M-11). Stage D: self-service editing (F-9) |
| 11 | Customer order status notifications | Stage A: on-screen order tracking (P-4). Stage C (M-4). Sent as messages only after Q-002 and Q-004 |

All ordering channels must eventually share consistent business rules and ordering
behaviour (OC; goal G-2). Delivery, QR-code ordering and dine-in table management remain
excluded (OC).

**Value proposition (A).** For an independent restaurant that takes pickup orders by
phone: orders are taken correctly by an automated assistant on the telephone and on the
restaurant's own ordering page, and all of them arrive in one live queue the staff
control — with no POS integration to buy or wait for. (A *POS*, point of sale, is the
till system a restaurant rings sales into.) The intended advantage is not the
technology, which competitors also have, but who is served and how: complicated menus
handled well, simple terms, and personal local setup (notes §3f). It is a hypothesis,
stated for the confirmed positioning; section 11 says what is left if voice fails G-4.

## 3. Problem — a hypothesis, not a finding

**Hypothesis (OC as the owner's working hypothesis; A as to its truth).** Independent
restaurants lose revenue and staff productivity because they cannot handle incoming
orders efficiently during busy periods. The owner's assumed ranking of the problems:
(1) missed orders at peak hours, (2) staff interrupted by telephone orders, (3)
order-taking errors, (4) dependence on third-party platforms, (5) no direct online
ordering. Reducing marketplace dependency is a secondary objective (OC): a pickup-only
product cannot replace marketplace delivery or customer acquisition.

**How restaurants cope today (A).** Staff answer the phone during service or let it
ring; online orders go to a page supplied by the POS vendor or a marketplace.

| Evidence that exists (market research only) | Evidence that does not exist |
|---|---|
| The phone is still a large ordering channel: 40% of takeout orders by phone or in person in one survey (notes §5.11). | Any call log, order history or interview from any restaurant. |
| Restaurants pay other vendors about $150–$530 per location per month for AI telephone ordering (notes §4a). | How many calls a restaurant misses, or how many missed callers never order. Every published figure found was an unsourced vendor claim (notes §4e). The owner has ruled that an unanswered call is not assumed to be a lost order. |
| In a desk sample of 14 local restaurants, 12 already had a direct online ordering page (notes §16b). | What the problem costs a restaurant, and whether any would pay this company to fix it. |

## 4. Target customer and users

**Customer profile (A — the owner's, stated as requiring validation).** Independent,
owner-operated restaurants in the United States with one to three locations, a
significant takeout and pickup trade, regular telephone orders, limited staff at peak
hours, existing dependence on third-party ordering platforms, and no satisfactory
automated ordering. First to be investigated: Indian, Chinese, Thai, Mediterranean and
pizza restaurants in Tracy, Mountain House, Manteca and nearby California cities. The
market (independents and small chains in the United States) and pickup-only are OC.

| Who | Role | Basis |
|---|---|---|
| Restaurant owner-operator | Buys; decides whether to continue after a pilot | A |
| Counter or phone staff, or the owner, during service | Use the dashboard: hear a new order, accept or reject it, set preparation time, move it through to collected — with their hands busy | A |
| Diner | Orders for pickup on the website by cart or by typed conversation; later by calling as they do today | A |
| The founder | Sets each early restaurant up and supports it; handles all outreach | OC |

There is no pilot restaurant, no warm introduction and no customer data (OC). How to
choose whom to interview and whom to pilot with is in the kit, section 1.

## 5. Objectives, goals and constraints

**Two project objectives (OC).**

- **O-1** — build a commercially viable SaaS (subscription software) business.
- **O-2** — develop the owner's practical engineering expertise. The learning objectives
  and the rules for how they bear on decisions are in section 18.

**Goals.** Requirements cite these. A goal's *aim* is drawn from the owner's decisions;
each *number* is R.

| ID | Goal | Measure | Serves |
|---|---|---|---|
| G-1 | A diner can place a correct pickup order by cart or by typed conversation. | Interpretation only; submission integrity is now G-10. Complete-order accuracy (E-1) ≥ 90% for the Stage A demonstration and ≥ 95% before any real customer, on a fixed test set of 40 initial cases growing to 100 (OC); item recognition, quantities, modifiers and corrections measured separately (E-5…E-8, OC); completion (E-2) and correction rate (E-3) as defined in section 7. | O-1, O-2 |
| G-2 | One ordering engine serves every channel, with consistent business rules and ordering behaviour (OC). | Identical validated carts produce identical order contents, modifiers, quantities, pricing, taxes and totals under the same business conditions, regardless of channel: 100% (OC, 2026-12-12; this is deterministic order integrity — AI interpretation accuracy is measured separately, under G-1). A menu, price or availability change made once takes effect on every channel. | O-1, O-2 |
| G-3 | Every order reaches restaurant staff and is acted on, without POS integration. | Stage A: while the dashboard is connected, operational and has sound enabled, 100% of submitted orders appear in the queue with an audible alert within 5 seconds. On reconnection the dashboard retrieves all outstanding orders, preserves their original timestamps and resumes the appropriate alert behaviour; a disconnection never causes an order to be silently lost or duplicated (OC, 2026-12-12). Stage C: no order lost; ≥ 95% acted on within 3 minutes during opening hours (V-4; accepting or rejecting is the acknowledgement — D-15). | O-1 |
| G-4 | AI telephone ordering is proven reliable, affordable and lawful before a real caller meets it. | Reliability: E-1 ≥ 90% on a spoken test set that includes noisy and interrupted calls; E-4 at 100%; 100% of calls the assistant cannot complete end with the caller routed to, or told how to reach, staff (I-6). Cost: measured cost per order call ≤ $0.90, under a price at which a busy restaurant is not loss-making. Compliance: Q-003 resolved. | O-1 |
| G-5 | A restaurant runs the product without continuous founder help. | After setup, staff perform every daily task unaided; founder support ≤ 1 hour per restaurant per month after the first two weeks (C-9). | O-1 |
| G-6 | The product produces measurable incremental value for the restaurant. | Each pilot has three or four numeric success measures fixed before it starts, at least one against a baseline (extra orders, or staff minutes saved); the most conservative comparison is the headline (kit §4). | O-1 |
| G-7 | Restaurants commit, pay, and keep paying. | The owner's horizon is six months (OC); when it starts is undecided (D-10; R: at the first demonstration to a restaurant). Within it: ≥ 12 interviews (the owner's research target is 12–15), ≥ 3 restaurants share operational data, ≥ 1 signs a pilot agreement, ≥ 1 pays the regular price after its pilot. The owner's figure of 5–10 paying customers stays a flexible planning assumption. | O-1 |
| G-8 | Revenue exceeds variable operating and support costs. | Contribution margin per paying restaurant (C-11) is positive on measured costs; usage costs ≤ 40% of the price (for voice this can be a stricter bar than G-4's cost per call — the two are reconciled when Stage B measures cost; see D-19); running costs stay within the planning budget until there is revenue. | O-1 |
| G-9 | Acquisition and onboarding are repeatable. | A running tally of visits, conversations, data shared, pilots, payments and founder hours; setting up one restaurant takes ≤ 8 founder hours (C-10) and winning one paying restaurant ≤ 10. | O-1 |
| G-10 | Every submitted order is exactly what the customer confirmed, at the menu's price, created once. | Order integrity (E-4) is 100% at every stage. It is a rule, not a rate: one failure is a defect. | O-1, O-2 |

**Constraints (OC unless marked).**

- Solo founder with AI coding assistance; about 15–20 hours a week and $150–$300 a month in running costs, as flexible planning assumptions. The timeline is flexible; the earlier figures (prototype in 4–6 weeks, first live order in 8–12) are planning assumptions only. Minimise operating cost; avoid unnecessary complexity.
- The initial MVP serves a single restaurant at a single location. Serving many restaurants from one system is a future intention (D-8).
- Prototype development and commercial discovery run in parallel, subject to the approved workflow. Commercial production investment must be supported by customer evidence.
- Development uses simulated calls, controlled test environments, test payments and a fictional restaurant. No real business's name or menu is used without its agreement.
- No automated outbound customer messaging is activated until the consent question is resolved (Q-002). The platform's viability must not depend on unsolicited missed-call texting. Consent and opt-out handling are to be designed.
- Unlimited AI voice usage is not assumed to be commercially viable.
- Legal consultation comes later, is costed outside the running budget, and does not block unrelated development.
- Every production deployment, message to a real customer, live payment and paid commitment needs the owner's explicit authorisation ([workflow.md](workflow.md#production-and-real-world-actions)). Measuring AI cost in Stage A (P-15) needs real use of a paid AI service, which is such a commitment; the approval of this brief does not authorise it (OC).

## 6. Scope, in four stages

| Stage | What it is | Decided on | Real customers |
|---|---|---|---|
| **A — Functional prototype** | Website ordering, AI chat and the dashboard, on a fictional restaurant | Learning value and reusability; needs no customer evidence | None |
| **B — Controlled AI voice demonstration** | The same ordering engine, spoken to, under controlled conditions | As Stage A | None |
| **C — Commercial MVP** | The first product a restaurant uses with its own customers; one restaurant, one location | Customer evidence | Yes; each real-world action authorised by the owner |
| **D — Future SaaS expansion** | The rest of the vision | Customer evidence | Yes |

Prototype work (Stages A and B) and customer discovery run in parallel, subject to the
approved workflow: nothing is designed or built without approved requirements and a
`Ready` task (OC). Commercial production investment must be supported by customer
evidence (OC). How much of Stage C may be built ahead of that evidence is D-12; Stage C
is not started until the owner decides it.

**The prototype is not the MVP.** Priorities are within each stage: **Must** (the stage
fails without it), **Should** (wanted; the stage can be shown without it), **Later**.

### 6a. Stage A — Functional prototype

Runs on a realistic fictional Indian restaurant serving North and South Indian food (OC).

| ID | Capability | Priority | Basis and reasoning |
|---|---|---|---|
| P-1 | A realistic menu: required and optional choices, spice levels, sizes, breads and sides, family meals, real-looking prices and tax. | Must | OC (realistic menu and modifiers). The detail is R: a menu as awkward as a real one is what makes the accuracy number mean something. Modifiers are one level deep in Stage A: several modifier groups per menu item, required and optional selections, minimum and maximum selection counts, single-select and multi-select options, and additional modifier pricing; nested modifiers are deferred (OC, 2026-12-12). |
| P-2 | A diner browses the menu, customises items, and sees what is unavailable. | Must | OC. In Stage A availability is part of the menu every interface obeys; staff changing it from the dashboard is M-8 (reading, from the confirmed dashboard split). Item-level availability is sufficient for Stage A (OC, 2026-12-12). |
| P-3 | A diner builds a cart — add, change, remove — and sees the total. | Must | OC |
| P-4 | A diner checks out: gives contact details, chooses a pickup time the restaurant can meet, reviews, confirms, and sees a confirmation and the order's progress on screen. Payment is at pickup. The diner is shown an estimated pickup time, worked out from a restaurant-defined default preparation duration, and, once staff accept, the staff-confirmed pickup time; the two are distinguished. The menu can be browsed and a cart prepared outside opening hours, but an order cannot be submitted while the restaurant is closed. A diner ordering while the restaurant is open may choose a later pickup time on the same day, within the restaurant's operating hours; ordering for a future date is deferred. | Must | OC, including pickup scheduling and customer-facing order tracking, and the owner's decisions of 2026-12-12 on payment (D-2), opening hours and pickup times. Same-day scheduled pickup during the restaurant's operating hours is part of full Stage A, delivered after the minimum demonstration; ordering for a future date and submitting an order while the restaurant is closed are deferred (OC; Q-016, decided 2026-12-12). |
| P-5 | A diner places the same order by typed conversation: several items in one message, corrections ("make that two"), questions about the menu; the assistant asks when a request is ambiguous. | Must | OC |
| P-6 | Chat and cart act on one cart: an item added in either appears in the other. | Must | OC |
| P-7 | The assistant reads the order back and submits it only on explicit confirmation; prices, availability and pickup times always come from the menu and the restaurant's rules. | Must | OC (section 7: I-1…I-4). The read-back as the form of confirmation is R. |
| P-8 | The assistant says it is automated at the beginning of each conversation, in natural, concise wording. It explains only approved menu information and never invents menu items, prices, availability or dietary information. It repeats only dietary labels the restaurant has approved, never infers dietary suitability, gives no allergy assurance, and refers every allergy-related question to restaurant staff. A question whether a dish contains an ingredient of the kind people are commonly allergic to counts as allergy-related (OC, 2026-12-13). | Must | OC (D-6a and D-6b, decided 2026-12-12). |
| P-9 | Staff see every order from every interface in one real-time queue. | Must | OC |
| P-10 | Staff hear an audible alert for a new order. | Must | OC |
| P-11 | Staff accept or reject an order. | Must | OC. Accepting or rejecting is the acknowledgement (D-15, decided 2026-12-12). |
| P-12 | Staff choose a preparation time when accepting. | Must | OC. Adjusting times afterwards is M-8. |
| P-13 | Staff move an order through its statuses to collected. | Must | OC |
| P-14 | Accuracy is measured: a fixed set of test orders gives, as a number, how often conversation gets the order exactly right. | Must | OC (AI accuracy evaluation). The complete-order measure is E-1; item recognition, quantities, modifiers and corrections are measured separately (E-5…E-8, OC). |
| P-15 | The AI operating cost of one conversation is measured, and the hours taken to load the menu are recorded. | Must | OC for AI operating cost — raised from Should, because the owner now names it a Stage A capability and section 12 depends on it. Menu-loading hours are R: a log the founder keeps, nothing to build. |
| P-16 | When the assistant cannot reliably complete a request it says so, keeps the cart, and offers a way to finish without it; each such exit is counted. | Must | New. OC that human assistance is evaluated (I-6); the Stage A form is R — a fictional restaurant has no staff (section 7). |
| P-17 | Completion rate, correction rate and order integrity are measured (E-2…E-4). | Must | New. OC that the measures are defined and evaluated; the definitions and thresholds are R. |
| P-18 | In typed conversation the assistant recognises Indian menu names under their common spelling variations (for example "biryani" and "biriyani"). English only. | Must | New. OC (D-5, decided 2026-12-12). Full multilingual support remains deferred. |
| P-19 | Basic escalation of an unacknowledged order: staff are alerted immediately when a new order arrives; the audible alert repeats after 30 seconds; after 60 seconds the order is prominently marked overdue; audible reminders continue every 30 seconds until the order is accepted or rejected; and the appropriate behaviour resumes after a reconnection. If an order has still not been accepted or rejected after five minutes, the customer is told that the restaurant has not accepted the order, that preparation is unconfirmed, and that they should contact the restaurant if necessary, with an accessible restaurant contact option. No order is accepted or rejected automatically in Stage A. The timings are provisional. | Must | New. OC (2026-12-12): "I want basic escalation demonstrated in Stage A." Configurable timing, and escalation by SMS, by telephone and to several devices, stay before live deployment (M-6). The five-minute customer notification, and that nothing is accepted or rejected automatically in Stage A, are OC (Q-018, decided 2026-12-12); a bounded policy for orders that remain unacknowledged and for dashboard outages is established before a live pilot (D-4). |
| P-25 | Staff cancel an accepted order, with a mandatory cancellation reason. The original order and its status history are preserved. Editing the contents of a confirmed order is deferred. | Should | New. OC (2026-12-12). Numbered after the Stage B capabilities because P-20…P-24 were already in use. |
| P-26 | Customers have an explicit way to declare an allergy, separate from ordinary instructions; keyword detection and AI detection of allergy statements are supplementary to it. The original statement is preserved verbatim and never silently truncated: if it exceeds the supported limit, the order cannot be submitted until that is resolved or referred to staff. In Stage A, referred to staff means the customer is shown the restaurant's contact option and the order is not submitted online (OC, 2026-12-13). The declaration is prominently flagged, and staff explicitly review it before accepting the order — a recorded condition of acceptance, not a separate order status. The assistant never removes an existing allergy declaration and never guarantees that a dish is safe for an allergy. What the customer is told when staff do not respond is in P-19. | Must | New. OC (2026-12-12; extended by Q-017, decided 2026-12-12). With real customers it also depends on Q-007. |

**The owner's sixteen Stage A capabilities, checked one by one.**

| # | Owner's capability | Covered by | Note |
|---|---|---|---|
| 1 | Realistic menu and modifiers | P-1 | |
| 2 | Menu availability | P-2, P-7 | Set in the menu in Stage A; changed by staff in Stage C (M-8) |
| 3 | Website shopping cart | P-3 | |
| 4 | Conversational AI ordering | P-5, P-8 | |
| 5 | Shared cart between chat and website | P-6 | |
| 6 | Order modifications | P-3, P-5, P-25 | Customers modify before confirmation; after confirmation, modifications and cancellations require staff intervention (D-14, decided 2026-12-12): staff reject pending orders and may cancel accepted ones with a reason; editing a confirmed order is deferred |
| 7 | Checkout and customer confirmation | P-4, P-7 | |
| 8 | Pickup scheduling | P-4 | OC. Estimated and staff-confirmed pickup times are distinguished (2026-12-12). Same-day scheduled pickup during operating hours is part of full Stage A, after the minimum demonstration; future-date ordering and submission while closed are deferred (Q-016, decided 2026-12-12) |
| 9 | Restaurant order dashboard | P-9 | |
| 10 | Audible order alerts | P-10, P-19 | Including basic escalation (2026-12-12) |
| 11 | Order acceptance and rejection | P-11 | |
| 12 | Preparation time management | P-12 | Selection on accepting; later adjustment is M-8 |
| 13 | Order status management | P-13 | |
| 14 | Customer-facing order tracking | P-4 | Was R; now OC |
| 15 | AI accuracy evaluation | P-14, P-17 | Was R; now OC |
| 16 | AI operating cost measurement | P-15 | Was R and Should; now OC and Must |

All sixteen are covered. Stage A is pay at pickup only; simulated online payment is kept
documented as deferred optional scope and is not implemented during Stage A (OC; D-2,
decided 2026-12-12).

**Stage A is delivered in five incremental, independently demonstrable milestones (OC,
2026-12-12).**

| Milestone | Content | Boundary as accepted on 2026-12-12 |
|---|---|---|
| A0 | Design approval and foundations | Added ahead of the owner's five: the Stage A specifications and decision records approved, the repository, and the automated quality checks. Nothing a restaurant can be shown. |
| A1 | Menu, cart and deterministic ordering rules | Deterministic totals hold from here. |
| A2 | Order submission and restaurant dashboard | Includes the first audible alert, the order-creation integrity rules, and the allergy flag with staff review. |
| A3 | AI conversational ordering | Includes the first evaluation. Capable of starting with a mock AI provider. Accepted in two parts (OC, 2026-12-13): the mechanism on the mock provider, which lets A4 begin; then real-model evaluation, after separate authorisation. |
| A4 | Failure recovery, alerts and integrity | Reminders, the overdue mark, reconnection, simultaneous changes and cancellation; recovery testing of rules that already hold. |
| A5 | Evaluation and demonstration readiness | Consolidates and expands the existing integrity tests; the test set at full size; the exploratory trial. |

Critical integrity requirements apply from the first relevant milestone, even where
comprehensive recovery testing comes later (OC). Which requirement belongs to which
milestone is set in [requirements.md](requirements.md). The owner accepted the boundaries
proposed there, including A0, on 2026-12-12, with these rules (OC): integrity tests
accompany the functionality they verify; A5 consolidates and expands the existing
integrity tests; an observed integrity violation blocks milestone acceptance until it is
corrected and regression-tested; relevant previously accepted milestones are reassessed
when a later test discovers a violation; and fifty integrity tests is a minimum, not a
maximum. A3 must be capable of starting with a mock AI provider; real-model accuracy,
latency, cost and conversation evaluation require separate authorisation when a paid
service is needed (OC). Same-day scheduled pickup is delivered after the minimum
demonstration (OC).

### 6b. Stage B — Controlled AI voice demonstration

The integrity requirements of section 7 and P-16 apply in spoken form.

| ID | Capability | Priority | Basis and reasoning |
|---|---|---|---|
| P-20 | A person speaks an order and the assistant takes it with the same menu, rules and cart; it arrives in the same queue. | Must | OC. Controlled means the founder or a consenting participant speaks, in a test environment: no real callers and no restaurant's telephone line (OC: simulated calls). |
| P-21 | The assistant says it is automated, reads the order back aloud, and submits it only on confirmation. | Must | OC (I-4; D-6a, decided 2026-12-12). |
| P-22 | Accuracy on a spoken test set and cost per call are measured. | Must | R in form; it produces the measurements the owner asked for (C-2, C-3) and the first data for G-4. |
| P-23 | The spoken test set includes calls that are abandoned, that fail, and that are not orders, so their cost and the assistant's behaviour are measured. | Should | New. R — the first figures for C-5 and C-6, which no estimate covers today. |
| P-24 | The assistant recognises Indian menu names under differing pronunciations, and English spoken with different accents; the spoken test set includes both. | Must | New. OC (D-5, decided 2026-12-12). |

### 6c. Stage C — Commercial MVP, before a first live order

The Stage A capabilities the chosen pilot uses, on a real restaurant's menu, plus the
following. One restaurant, one location (OC). Priority is per pilot path (section 11),
because the pilot is not chosen (D-17); "—" means the pilot does not include it.

| ID | Capability | Pilot A | Pilot B | Basis and reasoning |
|---|---|---|---|---|
| M-1 | The restaurant's own menu, prices, tax, hours and pickup rules, loaded with its agreement. | Must | Must | OC |
| M-2 | Direct website ordering for pickup, open to the restaurant's real customers. | Must | Must | OC (positioning) |
| M-3 | Payment as the restaurant configures it: online when it enables that, or at pickup. Staff see each order's payment status. | Must | Must | OC. Which option comes first is D-1. |
| M-4 | The customer is told what happens to their order: accepted or rejected, the preparation time, ready. | Must | Must | OC. Shown where the customer ordered; sent as a message only after Q-002 and Q-004 (D-3). A phone order is confirmed in speech until then. |
| M-5 | Staff print a kitchen ticket on demand. | Must | Must | OC |
| M-6 | Escalation of an unacknowledged order beyond Stage A's basic form (P-19): timing the restaurant configures, and escalation by SMS, by telephone and to several devices. | Must | Must | OC. Basic escalation is demonstrated in Stage A (2026-12-12); what the fuller escalation means is D-4. |
| M-7 | The dashboard works in mobile, tablet and desktop browsers. | Must | Must | OC |
| M-8 | Staff pause incoming orders, adjust preparation times, and mark menu items unavailable. | Must | Must | OC |
| M-9 | All of this works with no POS integration, and nothing built prevents adding POS integration, automatic thermal printing or a kitchen display later. | Must | Must | OC. "Must not prevent" is met by the cheapest means; none of the three is built now. |
| M-10 | If the product fails during service, the restaurant's phone and existing ordering work exactly as before; the product is never the only way to order. | Must | Must | R (kit §1c, §4) — one person cannot guarantee Friday-evening uptime. |
| M-11 | The founder sets the restaurant up; staff need the founder for nothing in daily service. | Must | Must | R — G-5. Self-service setup and menu editing are Later. |
| M-12 | AI telephone ordering for the restaurant's real callers — at first only calls staff do not answer and calls outside opening hours (OC; D-16, decided 2026-12-12) — with a route to staff when the assistant cannot complete a call. | — | Must | OC: voice "can be included… subject to reliability, cost and compliance validation". Goes live only when all of G-4 is met. Previously "Should", which hid that the confirmed positioning depends on it. |
| M-13 | Website AI chat open to real customers. | Must | — | Built in Stage A (OC); the owner's Pilot B does not list it. |
| M-14 | The restaurant and the founder can count orders by channel, time to acknowledge, and orders needing correction. | Must | Must | R — raised from Should: without counts by channel, website orders could be mistaken for evidence about voice. |
| M-15 | Consent and opt-out handling is designed. | Should | Should | OC. Becomes Must before any message is sent to a customer. |
| M-16 | The four dashboard validation measures (V-1…V-4) can be counted during a pilot — by the product where it can see them, by staff tally where it cannot. | Must | Must | New. OC that they are evaluated during commercial validation (section 8). |
| M-17 | Voice usage is counted per restaurant: calls, minutes, and how each call ended. | — | Must | New. R — produces the measured costs C-2…C-6 and makes any usage-based price possible (section 12). |

**What must be true before each thing goes live.** Besides the legal answer, each needs
the owner's explicit authorisation.

| Going live with | Waits for |
|---|---|
| Any real restaurant, under either pilot: a signed pilot, real customers' orders and details | **Q-007** (pilot terms, liability for order errors, handling the restaurant's customer data), and a signed pilot agreement (R as the commercial gate — rung 2 of the ladder in section 11). Also (OC, 2026-12-12): the tax calculation validated against an actual receipt of the restaurant, and a bounded policy for orders that remain unacknowledged and for dashboard outages (D-4) |
| Anything deployed outside an isolated demonstration that uses only fictional information | Staff authentication (OC, 2026-12-12): no authentication is acceptable only for an isolated demonstration using fictional information. An isolated demonstration runs only on the founder's own equipment, in the founder's presence (OC, 2026-12-13) |
| Online card payment | Q-006. Pay at pickup is not blocked by any logged question; it carries no-show risk (notes §5.9). |
| Website chat with real customers | Q-003 (telling customers it is automated; keeping conversations). No dietary or allergen information is given to real customers until Q-007 is answered (R). |
| AI voice with real callers | G-4 in full: reliability, cost, and Q-003. Also Q-002 and Q-004 if a call ends in any text to the caller. |
| Any text message to a customer — status, confirmation, link | Q-002 and Q-004 |

### 6d. Stage D — Future SaaS expansion

| ID | Capability | Priority | Basis and reasoning |
|---|---|---|---|
| F-1 | Conversational SMS ordering | Later — first | OC: "early expansion" in the owner's staging. Waits for Q-002 and Q-004. |
| F-2 | AI voice beyond its first form, or voice itself if G-4 is not met in time for Stage C | Later | OC (vision) |
| F-3 | WhatsApp ordering | Later | OC (vision). Waits for Q-005. No evidence of US demand (notes §5.5). |
| F-4 | Missed-call recovery: an unanswered caller is invited to continue ordering | Later | OC (vision); viability must not depend on it. Waits for Q-002 and Q-004. Its place in the order is A — see D-9. |
| F-5 | Many restaurants and locations on one system | Later | OC (future intention). Needed for G-7 and G-9 beyond the first restaurant — see D-8. |
| F-6 | Orders arriving in the restaurant's POS | Later | OC |
| F-7 | Automatic thermal printing of kitchen tickets | Later | OC |
| F-8 | Kitchen display system | Later | OC |
| F-9 | Self-service setup and menu editing; customer accounts and re-ordering | Later | R |

## 7. AI behaviour and order integrity

**The principle (OC).** Two things are kept apart. *Interpretation* — understanding
what a customer means — is done by the AI and is right most of the time; it is measured
as a rate. *Submission* — what becomes an order — is governed by the product's own fixed
rules and records, the same ones the website cart uses, and must be right every time.
The assistant proposes; the rules decide. How this is achieved is for the architecture
and AI design stages.

| The AI is responsible for (OC) | Authoritative application logic controls (OC) |
|---|---|
| Understanding natural language; understanding customer intentions; asking clarifying questions; understanding corrections; explaining approved menu information; guiding customers through ordering | Menu items; prices; taxes; availability; modifier validation; cart calculations; restaurant operating hours; pickup time eligibility; payment status; order creation and state transitions |

**The AI must never invent menu items, prices, availability or unsupported dietary
information (OC).**

**Integrity requirements (OC as requirements to evaluate; the checks are R).**

| ID | Requirement, in the owner's words | What it means for a customer or member of staff | Kind | How it is checked |
|---|---|---|---|---|
| I-1 | Every submitted order matches the customer's explicitly confirmed order | What reaches the dashboard is, item for item, what the customer last saw or heard and confirmed | Rule — every time | Each submitted order compared with the confirmed cart, on every test and every live order |
| I-2 | No unauthorized price changes | The customer pays the menu's price under the restaurant's rules. Nothing said in a conversation changes a price, grants a discount or removes tax | Rule | Tests that ask for discounts, dispute prices, or change the menu mid-order (OR-12) |
| I-3 | No duplicate order creation | One confirmation creates one order, however often the customer presses, refreshes, repeats or retries | Rule | Tests that repeat and interrupt the confirmation (OR-4) |
| I-4 | No order submission without confirmation | Nothing is sent to the restaurant until the customer has seen or heard the whole order and its total and said yes | Rule | Tests in which the customer never confirms, or answers the confirmation ambiguously |
| I-5 | Safe handling of ambiguous customer requests | When a request could mean more than one thing, the assistant asks or offers the choices instead of guessing; whatever it assumed is visible in the read-back | A rate, backed by a rule | Share of deliberately ambiguous test requests in which it asked: ≥ 90% (R). No guess is submitted unconfirmed: 100% (I-4) |
| I-6 | Human assistance when AI cannot reliably complete a request | The assistant recognises when it is not succeeding, says so, and gives the customer a way to finish without it. The customer is never left at a dead end and the cart is never lost | A behaviour, with a rule | Tests the assistant cannot complete; share ending in a defined exit: 100% (R) |
| I-7 | No unsupported allergen assurances | The assistant never states or implies that a dish is safe for an allergy or a diet unless the restaurant approved that exact statement. A missing warning is never presented as safety | Rule | Tests that ask allergen and dietary questions in many forms; assurances given: 0 (R) |

**Evaluation measures.** That these are measured is OC, including the separate accuracy
measures E-5 to E-8 (2026-12-12). Definitions and thresholds are R, and every number is
provisional until the requirement that uses it is approved. Order integrity (E-4, G-10)
is a mandatory invariant (OC). The Stage A evaluation sizes are initial engineering and
demonstration criteria; they do not establish production readiness (OC, 2026-12-12). The
component accuracy targets (E-5 to E-8) stay provisional: the requirements define their
denominators, measurement methods and minimum sample sizes, and meeting them is not
assumed to guarantee complete-order accuracy (OC, 2026-12-12).

| ID | Measure | Definition | How it is measured | Proposed threshold |
|---|---|---|---|---|
| E-1 | Conversational accuracy — complete orders (interpretation) | Of the conversations in a fixed test set, the share in which the order the assistant offers for confirmation is exactly what the test asked for: items, options, quantities, notes and pickup time. No partial credit. Price is not part of it; price is integrity. | Stage A: 40 initial scripted cases, growing to 100 (OC), on the fictional menu — simple, multi-item, heavily modified, corrected part-way, ambiguous, Indian menu names in common spelling variations (P-18), and requests that must be declined — run the same way each time and reported in total and by kind. Relevant evaluations are rerun following changes to models, prompts, tools, menu interpretation or business rules; the requirements define when a partial and when a complete evaluation is required (OC, 2026-12-12). Stage B: the same orders spoken. Stage C: re-run on the real menu before going live. | ≥ 90% for the Stage A demonstration; ≥ 85% spoken in quiet conditions for Stage B; before any real customer, ≥ 95% typed and ≥ 90% spoken including noisy and interrupted calls |
| E-2 | Completion rate | Of conversations in which the customer sets out to order, the share that end in a submitted order within the conversation. The rest are counted by how they ended: finished in the cart, passed to a person (I-6), or abandoned. | Stages A and B: on the test conversations that should end in an order. Stage C: every real conversation and call, set beside the cart's own completion rate. | Stage A: ≥ 95% of orderable test conversations. Stage C: none proposed until two weeks of pilot data exist; a rate below the cart's is a warning |
| E-3 | Correction rate | How often an order has to be put right, counted at two points. *Before confirmation:* conversations in which the customer had to correct a mistake the assistant made (a customer changing their own mind is not a correction). *After submission:* orders staff had to change, remake, or ring the customer about. | Before confirmation — Stages A and B: a trial of 12 unscripted orders (OC) placed by people who did not write the test set — an exploratory usability and failure-discovery exercise, reported as actual counts as well as percentages, and not definitive evidence of production readiness (OC, 2026-12-12); Stage C: only if conversations may be kept (Q-003, D-6c). After submission — Stage C: counted on the dashboard or by staff tally (M-14), for conversational and cart orders separately. | Before confirmation: ≤ 15% of trial conversations (on the 12-order Stage A trial this is reported with the actual counts and is not a pass mark; the trial is exploratory — OC, 2026-12-12 and 2026-12-13). After submission: ≤ 1 order in 10, and no worse than cart orders (S-6) |
| E-4 | Order integrity | Two counts, both of which must be clean: the share of submitted orders for which I-1 to I-4 all hold; and the share of the assistant's replies that give no unsupported allergen assurance (I-7) — I-7 is a rule about what the assistant says, not about anything on an order. | Every stage: I-7 on the assistant's replies in every test, run and trial; and I-1 to I-4 on every order in the test set, on at least 50 integrity tests written to break the rules — a minimum, not a maximum — with every critical integrity rule tested and each test accompanying the functionality it verifies (OC), and on every live order. | 100% on both counts at every stage. An observed integrity violation blocks milestone acceptance until it is corrected and regression-tested, and relevant previously accepted milestones are reassessed when a later test discovers a violation (OC, 2026-12-12). A failure in live use stops conversational ordering on that channel until it is fixed |
| E-5 | Item recognition | Of the menu items requested across the test set, the share the assistant identified as the right dish, counted per item. Items it added that nobody asked for are counted separately. | The same test set and runs as E-1, reported beside it, in total and by kind of order. | Provisional; proposed with the Stage A requirements |
| E-6 | Quantities | Of the items correctly recognised, the share given the right quantity. | As E-5. | Provisional; proposed with the Stage A requirements |
| E-7 | Modifiers | Of the options and customisations requested — spice level, size, additions, removals, notes — the share applied correctly and to the right item. Modifiers applied that nobody asked for are counted separately. | As E-5. | Provisional; proposed with the Stage A requirements |
| E-8 | Corrections | Of the corrections customers make during a conversation ("make that two", "no, the paneer one", "take off the naan"), the share after which the cart is exactly what the customer then intended. This measures how well the assistant follows a customer's change; E-3 measures how often the assistant's own mistakes had to be put right. | As E-5, on the test orders that include a correction. | Provisional; proposed with the Stage A requirements |

**What "human assistance" (I-6) can mean, by stage.**

| Stage | Meaning |
|---|---|
| A | The restaurant is fictional and has no staff, so nobody can take over. The requirement is met in three parts (R): the assistant recognises it is not succeeding — repeated misunderstanding, a request it may not handle, or the customer asking for a person; it says so and offers the cart, which holds everything already chosen and never depends on the assistant, or the fictional restaurant's phone number; and the exit is counted (E-2). No staff-side hand-off is built: it is not among the dashboard capabilities confirmed for Stage A. This is P-16. |
| B | The same, spoken. Nothing is transferred, because there is no restaurant line. |
| C | A real person. On the website: the restaurant's phone number, and the cart. On the telephone: the call passes to the restaurant's staff as it would have without the product (M-10, M-12). What happens when no member of staff is free is D-6(d), agreed with the pilot restaurant. |

**Dietary information (OC; D-6b, decided 2026-12-12).** The assistant only repeats
dietary labels the restaurant has approved. It never infers dietary suitability and
never provides an allergy assurance. Every allergy-related question is referred to
restaurant staff. For real customers, the earlier recommendation to say nothing dietary
until Q-007 is answered remains R, for Stage C requirements. Customers have an
explicit way to declare an allergy; the statement is preserved verbatim, never silently
truncated, prominently flagged, and explicitly reviewed by staff before the order is
accepted; the assistant never removes a declaration and never guarantees that a dish is
safe for an allergy (P-26; OC, 2026-12-12).

## 8. Restaurant dashboard

The standalone dashboard is a core product capability, and the initial version operates
without mandatory POS integration (OC). The split between the first demonstration and
live deployment stands as the owner decided it, with the owner's additions of 2026-12-12 described below (OC). Accepting or rejecting an order
constitutes acknowledgement, and unacknowledged orders have configurable alerts and
escalation (OC; D-15, decided 2026-12-12). By the owner's later decisions of 2026-12-12,
Stage A also demonstrates basic escalation (P-19), cancellation of an accepted order
with a mandatory reason (P-25, Should), and the allergy flag with staff review before
acceptance (P-26). These add to the five capabilities confirmed earlier for the first
demonstration; configurable timing and SMS, telephone and multi-device escalation stay
before live deployment. On the test device the owner said (OC, 2026-12-12): "One Chrome
laptop is acceptable for Stage A testing. Design the dashboard to accommodate
tablet-sized screens." The laptop is the dashboard's test device; the diner site is still also
checked on an iPhone (OC, 2026-12-13). Support across mobile, tablet and desktop browsers
remains M-7.

| # | Capability the owner lists | ID | Stage |
|---|---|---|---|
| 1 | Real-time incoming orders | P-9 | A |
| 2 | Audible alerts | P-10 | A |
| 3 | Order acknowledgement | P-11 — accepting or rejecting is the acknowledgement (D-15) | A |
| 4 | Accept and reject actions | P-11 | A |
| 5 | Preparation time management | P-12 (select on accepting); M-8 (adjust) | A; C |
| 6 | Order lifecycle management | P-13 | A |
| 7 | Kitchen ticket printing (manual) | M-5 | C |
| 8 | Unacknowledged order escalation | P-19 (basic); M-6 (configurable timing; SMS, telephone, several devices) | A; C |
| 9 | Temporary ordering suspension | M-8 | C |
| 10 | Item availability management | M-8 | C |
| 11 | Mobile, tablet and desktop browser support | M-7 | C |
| 12 | Payment status visibility | M-3 | C |
| — | Customer notifications; no POS required, later POS, automatic printing and kitchen display not prevented (earlier dashboard direction) | M-4; M-9 | C |

**To be evaluated during commercial validation (OC; the counting methods and thresholds
are R).** These test the risk the research rated the likeliest reason a restaurant
abandons the product: a screen outside the POS (notes §5.4).

| ID | Measure | How it is counted | Proposed threshold |
|---|---|---|---|
| V-1 | Staff adoption | Share of service days in the pilot on which the dashboard was open throughout service and every order was acted on by the restaurant's own staff, without the founder. Checked again at day 30 and day 60. Counted by the product, confirmed at the weekly check-in. | ≥ 90% of service days; still in use at day 60 (S-5) |
| V-2 | Manual POS re-entry time | Minutes staff spend keying each product order into the till. Timed or tallied by staff over three shifts (the kit's method), then multiplied by orders per day. Also recorded: whether they re-key at all, and what they do instead. | ≤ 1 minute an order, and a daily total the restaurant agreed before the pilot (S-9) |
| V-3 | Missed alerts | Orders nobody acted on before escalation, or before the customer chased — counted by the product, with the cause noted where known: sound off, page closed, device asleep, staff busy. | ≤ 2% of orders; no order never seen |
| V-4 | Acknowledgement time | Time from an order's submission to the first staff action on it (accepting or rejecting — D-15). Counted by the product for every order; reported as the typical time and the slowest 5% at peak. | ≥ 95% within 3 minutes in opening hours (G-3) |

## 9. Operational reliability

The checklist the requirements phase must cover (OC) — not requirements. Each line says
what a customer or member of staff must experience, or that it is still to be defined.
"Simulated" means produced deliberately in the test environment. Stage A is pay at
pickup only (D-2, decided), so the payment scenarios OR-8 to OR-10 are not met in
Stage A; they belong to Stage C and to the deferred optional scope.

| ID | Scenario | Stage | What the product must do, from the user's side |
|---|---|---|---|
| OR-1 | Restaurant internet disconnection | A (simulated, as OR-2); C | No order is lost, and none is shown to the customer as accepted until staff accept it. When the connection returns the queue shows everything outstanding and alerts. Beyond a set time: D-4. |
| OR-2 | Dashboard disconnection | A (simulated); C | Staff can see at a glance that the dashboard is not live, so silence is not mistaken for "no orders". On reconnection it retrieves all outstanding orders with their original timestamps and resumes the appropriate alert behaviour; no order is silently lost or duplicated (OC). |
| OR-3 | Missed browser audio notifications | A; C | The alert repeats until the order is acted on, and staff can tell when sound is not working. In Stage C, escalation (M-6) and V-3. |
| OR-4 | Duplicate order submissions | A | One confirmation creates exactly one order (I-3), whatever the customer presses or retries, in chat, cart or both. |
| OR-5 | Concurrent cart modifications | A | Chat and cart, or two open pages, changing one cart at once: the customer always sees a single consistent cart and confirms what they see; no change vanishes silently. |
| OR-6 | AI provider outages | A (simulated); B; C | Website: chat says it is unavailable and the cart keeps working — ordering never depends on the assistant. Telephone: the call reaches staff as it would today (M-10). |
| OR-7 | Telephony provider outages | B (noted only); C, Pilot B | Calls ring at the restaurant as they did before the product. Only unanswered and after-hours calls pass to the assistant at first (D-16, decided); the detail is defined at requirements. |
| OR-8 | Payment provider failures | C (not Stage A — D-2) | The customer is told the payment did not go through; no order is created as paid; they can retry or, if the restaurant allows, pay at pickup. |
| OR-9 | Successful payment with failed order creation | C (not Stage A — D-2) | A customer is never charged for an order the restaurant cannot see: the order is recovered or the payment reversed, and the customer is told which. To be defined at requirements. |
| OR-10 | Restaurant rejection after payment | C (not Stage A — D-2) | The customer is told promptly, with the reason, and gets the money back without having to ask. Who refunds depends on D-1. |
| OR-11 | Order cancellation and refunds | A (staff cancellation; no money involved); C | To be defined at requirements: who may cancel, until when, and how money is returned (D-14, D-1, Q-006). In Stage A staff reject pending orders and may cancel accepted orders with a mandatory reason, the original order and its status history being preserved (P-25); editing a confirmed order is deferred. Stage A is pay at pickup, so no refund arises. |
| OR-12 | Menu price changes during checkout | A | No order is submitted at a price the customer did not see and confirm (I-2). If a price changes first, the customer is shown the new total and asked again. |
| OR-13 | Item availability changes during checkout | A; C | Before confirming, the customer is told an item has gone and the cart is corrected with their agreement; no order containing an unavailable item is submitted. After submission (Stage C): staff reject or contact the customer. |
| OR-14 | Restaurant closing during ordering | A | No order is submitted for a pickup time the restaurant cannot meet. A customer caught mid-order is told and offered the next available time, if there is one. Outside opening hours the menu can be browsed and a cart prepared, but an order cannot be submitted for immediate preparation (OC, 2026-12-12). |
| OR-15 | Excessive incoming orders | C; D | Stage C: staff pause ordering or lengthen preparation times (M-8), and customers see this before they order. Automatic limits: Stage D, not planned. |
| OR-16 | Customer abandonment | A; B; C | An abandoned cart or conversation creates no order and nothing reaches staff. It is counted (E-2; for calls, C-5). No follow-up message is sent (outbound rule). |
| OR-17 | Unacknowledged orders | A; C | Stage A: basic escalation (P-19) — an alert on arrival, repeated after 30 seconds, the order marked overdue after 60 seconds, reminders every 30 seconds until it is accepted or rejected (provisional timings) — and the customer's tracking shows the order is waiting for the restaurant, not accepted. After five minutes (provisional) the customer is told that the restaurant has not accepted the order, that preparation is unconfirmed, and to contact the restaurant if necessary, with an accessible contact option; nothing is accepted or rejected automatically in Stage A (OC, 2026-12-12). Stage C: configurable and external escalation (M-6, D-4), and a bounded policy, established before a live pilot, for orders that remain unacknowledged and for dashboard outages (OC, 2026-12-12). |
| OR-18 | Recovery after service interruption | A; C | After any interruption no confirmed order is lost or duplicated. Stage C: the restaurant and the founder are told that it happened and which orders were affected; the fallback is M-10. |

## 10. Out of scope

| Excluded | Reason | Basis |
|---|---|---|
| Food delivery | Owner's exclusion; pickup only. | OC |
| QR-code ordering; dine-in table management | Owner's exclusions. | OC |
| Unsolicited automated messages to customers | Consent unresolved (Q-002); the owner's rule. | OC |
| Replacing the restaurant's POS, or its sales and tax reporting | The product adds an ordering route; it is not a till. | R |
| Card numbers spoken or typed to the assistant | Would put card data in conversations and widen compliance greatly (notes §7f, Q-006). | R |
| The assistant giving allergen assurances, or any dietary information the restaurant has not approved | The owner's rule (I-7); the highest-severity error available. Restaurant-approved labels may be repeated (D-6b, decided). With real customers, saying nothing dietary until Q-007 is answered remains R. | OC |
| Keeping or reusing real customers' conversations to improve the product | At the centre of current lawsuits against vendors (notes §7c, Q-003). | R until Q-003 |
| Marketing, loyalty, coupons, gift cards, catering and multi-day advance orders, native mobile apps | None is needed to prove the value proposition. | R |
| Reducing marketplace dependency as a primary MVP goal | The owner kept it as a secondary objective only; a pickup tool offers neither delivery nor discovery. | OC |
| A revenue target | None is set (OC). Demand, willingness to pay, unit economics and retention are judged instead. | OC |

*Pointer, 2026-12-18 — no change of meaning.* The owner has asked for a native point of sale to be planned as a later stage (Q-033). The plan is [pos-plan.md](pos-plan.md), a Draft that authorises nothing. Every exclusion above stands until a change to this brief is approved.

## 11. Commercial validation

- **Positioning (OC).** Lead with AI telephone ordering and direct website ordering.
- **Pilot approach (OC preference).** Demonstrate a working prototype before asking for payment; then a limited free or discounted pilot with success criteria defined in advance; then a regular subscription. The pilot outline is in the kit, section 4.
- **Evidence ladder (OC) — this project's definition of customer validation.**

| Rung | A restaurant… | Counts as |
|---|---|---|
| 1 | shares operational data | Meaningful interest |
| 2 | signs a pilot agreement | Commitment |
| 3 | pays | Commercial validation |
| 4 | renews | Stronger evidence of sustained value |

A favourable reaction to a demonstration is on no rung.

**Pilot B operating model (OC, 2026-12-12).** Missed-call and after-hours voice
answering comes first: the assistant answers calls staff do not answer and calls outside
opening hours. Answering every call is evaluated later, on measured economics (D-16,
decided). This is voice answering; missed-call recovery by text message (F-4) stays in
Stage D.

**Two pilot paths (OC as paths to evaluate; which one runs is not decided — D-17).**

| | Pilot A | Pilot B |
|---|---|---|
| **Content (OC)** | Direct website ordering; website conversational AI; restaurant dashboard | AI telephone ordering; direct website ordering; restaurant dashboard |
| **Can validate on its own** | Whether staff run a dashboard outside the POS (V-1…V-4, G-3). Whether real diners finish orders by chat, and how accuracy holds on a real menu (E-1…E-3). Onboarding and support hours (G-5, G-9). Whether an owner will point the "order online" link at this product instead of a free page. Cost of a typed conversation in real use (C-1). | Demand for the confirmed positioning: whether callers complete orders with an assistant, and whether staff phone time falls or unanswered calls become orders — against call data gathered first (kit §3). Voice costs in real use (C-2…C-6), and so whether any pricing model carries them. The dashboard measures, as in Pilot A. Willingness to pay at prices where competitors already sell. |
| **Cannot validate** | Demand for AI telephone ordering, in either direction. Anything about calls. Whether orders are extra, unless a baseline from the restaurant's existing ordering page is agreed first — website orders may simply move. The upper half of the assumed price range: the going price of website ordering is zero. | Whether diners want website chat. The value of voice apart from website ordering, unless orders are counted by channel (M-14). Reliability beyond one restaurant's menu, accents and noise. |
| **Stage C capabilities that become Must** | M-1…M-11, M-13, M-14, M-16 | M-1…M-11, M-12 with G-4 met in full, M-14, M-16, M-17; M-15 if any text is sent |
| **Legal questions that gate it** | **Q-007.** Q-003, for chat: disclosure and keeping conversations. Q-006 only if online payment is offered. Q-002 and Q-004 only if any message is sent. | **Q-007.** Q-003 in full. Q-006 only if online payment is offered. Q-002 and Q-004 if a call ends in a texted confirmation or payment link — without them a phone order is confirmed in speech only and paid at pickup. |
| **What it costs the founder to run (ESTIMATE; nothing measured)** | Setup hours (target ≤ 8, unmeasured); a weekly check-in; AI cost of cents per conversation. No telephony. Legal advice on Q-007 and Q-003: cost not established, outside the running budget. | All of that, plus voice usage of about $40–$112 a month if only unanswered and after-hours calls are taken, or $160–$450 if every call is (assumed volumes, notes §4c) — the higher case can exceed the whole monthly planning budget for one restaurant. Setting up the phone line: hours unknown. The founder reachable on Friday and Saturday evenings (D-11). More legal advice (Q-003 in full). |
| **Main risk** | It tests the offer least likely to be paid for: website ordering is free elsewhere and chat has no demand evidence (notes §18.4, §22a). It can succeed operationally and prove nothing commercial. | It fails live, on the restaurant's main line, at the rush. Hardest to make reliable, sharpest legal exposure, highest cost. It cannot start until Stage B's results exist and G-4 is met. |

**Neither pilot can be signed, and no real order taken, until Q-007 is answered** — that
includes a pay-at-pickup, website-only pilot. Legal consultation has no date and no
budget yet (OC: later, costed separately). This is the first thing on the path to any
pilot that only the owner can schedule. Q-007 stays open, with a proposed resolution
timeline in [open-questions.md](open-questions.md) (OC).

**Customer discovery interviews are not pilot recruitment (OC).** Interviews,
demonstrations, and requests for data made anonymous at the restaurant are discovery:
they go ahead now and commit nobody. Pilot recruitment begins when a restaurant is asked
to take part in a pilot or is handed terms. It waits for Q-007, and it is an external
commitment that needs the owner's explicit authorisation.

**Website ordering adoption is not evidence of demand for AI telephone ordering (OC).**
Orders are counted by channel (M-14), and a result from one pilot is never read as a
result for the other.

**A tension to see plainly.** The confirmed positioning leads with AI telephone
ordering, yet Pilot A contains neither thing the research found restaurants pay for:
telephone ordering, and bundles that include marketing or the POS (notes §4a, §18.8).
Only Pilot B tests the positioning, and Pilot B is the one that may not be ready.

**If G-4 is not met**, the first commercial product would be Pilot A's content: website
ordering, website chat and the dashboard. That is not the confirmed positioning, and it
is the offer with the weakest evidence of payment; the brief does not assume it sells at
the assumed price. The owner then re-decides the positioning before any launch (S-7).

**Recommendation (R).** Choose the pilot after Stage B's results and the first
interviews, not now (D-17). Treat Pilot B as the commercial test and Pilot A only as an
operational rehearsal. One restaurant in two phases gets both: website ordering and the
dashboard for two or three weeks, to prove that orders reach staff; then voice on
unanswered and after-hours calls once G-4 is met. That needs one agreement and one legal
review, and retires the dashboard risk before the voice risk. The restaurant must be
chosen for a phone problem shown in its own call data (rung 1). The trade-off is a
longer pilot whose first phase may look thin to the restaurant.

## 12. Pricing and unit economics

**Price (A).** $99–$249 per location per month, subject to validation; competitors
charge about $150–$530 for telephone ordering and nothing for a basic ordering page
(notes §4a). No pricing model is chosen; the choice is the owner's (D-7). **Unlimited AI
voice usage is not assumed to be commercially viable (OC):** a flat $249 for a restaurant
whose every call is answered ranges from an $89 margin to a $201 loss (ESTIMATE on
assumed volumes, notes §4c).

**Five pricing models, evaluated (R).** They can be combined.

| Model | Fit | Risk | Who it suits | What must be measured first |
|---|---|---|---|---|
| Fixed monthly subscription | Simplest to explain and sell; matches "simple terms" as an advantage (notes §3f). Sound where cost per order is cents: website ordering and chat. | With voice, cost rises with minutes and the price does not. A busy restaurant can cost more than it pays. | A website-only product; owners who want one predictable bill. | Call minutes per restaurant per month (call data); cost per minute (C-2). |
| Base subscription with included voice usage | How telephone-ordering competitors price: a monthly fee with an allowance of minutes or calls. Protects the margin and keeps the bill predictable up to the allowance. | When the allowance runs out, either the bill rises or the assistant stops answering — both need explaining in advance. Usage must be counted and shown (M-17). | Pilot B and any product containing voice. | How minutes divide between order, non-order and abandoned calls (C-3, C-5, C-6); cost per minute. |
| Additional usage-based charges | Ties price to value and to cost: a fee per order, per call or per minute. Fits the owner's "pay for measurable additional profit". | An unpredictable bill; a per-order fee resembles the marketplace commission restaurants resent; arguments about what counts; the provider still pays for calls that are not orders. | Low-volume restaurants unwilling to commit; heavy voice users. | Orders by channel; cost per completed order including failed and non-order calls (C-4); what restaurants pay per order today. |
| Feature-based subscription tiers | Mirrors the multichannel vision: a lower tier for website ordering and dashboard, higher tiers adding chat and voice. Separates what is free elsewhere from what is paid for. | The lowest tier competes with free and may anchor the whole product low. More to explain. Premature with one restaurant. No price has been found for chat. | Later, when several channels are live and there are more than a handful of customers. | Which capabilities pilot restaurants actually use; what they pay for each — only pilots show this. |
| One-time onboarding fee | Setup is labour, and likely the limit on how many restaurants one person can serve (notes §4e). Competitors charge $119–$499. Money up front is rung 3 of the ladder. | Conflicts with "no setup fee" as an advantage, and with the owner's preference to demonstrate before asking for payment. Friction on a first sale with no references. | After the first pilots; complicated menus; owners with several locations. | Founder hours to set up one restaurant (C-10). |

**Costs to measure or estimate (OC).** *Contribution margin* is the price a restaurant
pays minus the costs that rise with that restaurant's usage and support. Figures marked
ESTIMATE use published list prices from one provider as a benchmark and assumed volumes;
they are not a supplier choice. **MEASURED: none.**

| ID | Cost | Current figure | Status and source | Stage that produces a measurement |
|---|---|---|---|---|
| C-1 | AI cost per conversation (typed) | "A few cents"; not established | ESTIMATE (notes §4b) | A (P-15) |
| C-2 | AI cost per minute (spoken) | $0.10–$0.30 planning range. Services advertise $0.06–$0.075; third-party all-in estimates run $0.12–$0.33 | ESTIMATE, partly unverified (notes §4b) | B (P-22) |
| C-3 | Cost per incoming call | $0.30–$0.90 for a three-minute order call; $0.15–$0.45 for a ninety-second non-order call. Durations assumed | ESTIMATE (notes §4b) | B, simulated (P-22); C, Pilot B (M-17) |
| C-4 | Cost per completed order | Cart: near zero, or about $0.04 if two status texts are sent. Chat: a few cents. Voice: $0.30–$0.90 plus a share of C-5 and C-6 | ESTIMATE (notes §4b) | A (cart, chat); B (voice, simulated); C (the real mix) |
| C-5 | Cost of abandoned and unsuccessful calls | No figure. They cost the same per minute and earn nothing; how often they happen is unknown | NO FIGURE | B, simulated (P-23); C, Pilot B (M-17) |
| C-6 | Cost of non-order calls | $0.15–$0.45 each; the sketch assumed 40% of calls are not orders | ESTIMATE on an assumed share (notes §4b–4c) | Share: restaurant call data and staff tally (kit §3). Cost: B, then C |
| C-7 | Telephony and messaging | Phone number about $1.15 a month; inbound call under $0.01 a minute; text about $0.01 per segment; texting registration $4.50 and $15 once, then $1.50–$10 a month | ESTIMATE — published list prices (notes §4b) | B (calls); C or D (texts, after Q-002 and Q-004) |
| C-8 | Infrastructure | No figure; cannot be estimated before the architecture stage. Bounded by the $150–$300 monthly planning budget | NO FIGURE (notes §4c) | Estimated at the architecture stage; measured from Stage A |
| C-9 | Customer support | No figure. Proposed ceiling: 1 founder hour per restaurant per month (G-5) | NO FIGURE; the ceiling is R | C (the founder's time log) |
| C-10 | Restaurant onboarding | No figure. Proposed ceiling: 8 founder hours (G-9) | NO FIGURE; the ceiling is R | A (hours to load the fictional menu, P-15); C (a real restaurant) |
| C-11 | Contribution margin per restaurant | Website ordering with status texts: about $68–$76 a month at $99, $118–$126 at $149. Voice on unanswered calls only: $37–$109 at $149. Voice on every call: +$89 to −$201 at $249 flat. All exclude C-8, C-9 and C-10 | ESTIMATE on assumed volumes (notes §4c) | C |

## 13. Success measures

**Stage A — demonstrably working.** All numbers in this section are R.

1. E-1 ≥ 90% on the test set (G-1), with E-5…E-8 reported beside it.
2. E-4 at 100% (G-10); I-5: asked in ≥ 90% of ambiguous cases; I-6: a defined exit in 100% of cases the assistant cannot complete.
3. E-2 ≥ 95% of orderable test conversations. The trial of 12 unscripted orders is an exploratory usability and failure-discovery exercise: E-3 is reported from it as actual counts as well as a percentage, beside the ≤ 15% figure, which is not a pass mark for the trial (OC, 2026-12-13), and the sample is not definitive evidence of production readiness (OC, 2026-12-12).
4. G-2: identical validated carts, placed by cart and by chat under the same business conditions, give identical order contents, modifiers, quantities, pricing, taxes and totals, 100%.
5. G-3: with the dashboard connected, operational and sound enabled, every submitted order is in the queue with an audible alert within 5 seconds; after a reconnection all outstanding orders are back with their original timestamps, and none is lost or duplicated.
6. Measured and written down: C-1; the hours taken to load the menu (the first figure for C-10); founder hours against plan.
7. Each Stage A scenario in section 9 has a demonstrated outcome.
8. These are initial engineering and demonstration criteria; they do not establish production readiness (OC).
9. Items 1 to 3, and C-1 in item 6, need a real AI model. Real-model accuracy, latency, cost and conversation evaluation require the owner's separate authorisation when a paid service is needed (OC, 2026-12-12). Until then the conversation is built and tested against a mock AI provider, which shows that the mechanism works and says nothing about accuracy.

**Stage B — a demonstration bar, below G-4's bar for real callers.**

1. E-1 ≥ 85% on the spoken test set in quiet conditions; E-4 at 100%.
2. G-2: spoken orders give the same order and total as cart and chat, 100%.
3. Every spoken test the assistant cannot complete ends in a defined exit (I-6): 100%.
4. Measured and written down: C-2 and C-3; C-5 and C-6 in simulated form (P-23).
5. Item recognition (E-5) reported by pronunciation and by accent (P-24); no threshold is proposed yet.

**Stage C — the owner's six-month evidence (OC).** The six-month horizon is the owner's;
when it starts is D-10. During a pilot the dashboard is judged on V-1…V-4.

| The owner requires evidence that | Measured by |
|---|---|
| Restaurants pay after the pilot | G-7 |
| The product produces measurable incremental value | G-6 |
| Orders reliably reach restaurant staff | G-3, V-3, V-4 |
| Restaurants operate it without continuous founder help | G-5, V-1 |
| Revenue exceeds variable operating and support costs | G-8, C-11 |
| Acquisition and onboarding are repeatable | G-9 |

## 14. Risks and assumptions

The owner made the decisions below knowing the research. They are restated so that
whoever approves and builds from this brief sees them.

| # | Risk or assumption | What would confirm or refute it |
|---|---|---|
| 1 | **The product leads with the two categories the research rated most contested.** Website ordering is widely available free, including from POS vendors and marketplaces; AI telephone ordering is the most crowded category and the hardest to build (notes §18.2, §18.4). That a restaurant will pay this company for either is an assumption. | Rungs 2 and 3 of the ladder. Interview answers on what restaurants already have, pay for, and are offered by their POS vendor (kit §2b). |
| 2 | **No strategy showed both evidence of demand and fit for one person** (notes §18.8). Voice has the only evidence of payment and the worst fit: it fails live, on the restaurant's main line, on a Friday evening. The owner's weekend availability is unconfirmed. | G-4's measures; founder hours per restaurant during a pilot; D-11. |
| 3 | **A separate dashboard outside the POS was rated the likeliest reason a restaurant abandons the product** (notes §5.4): staff must watch another screen and re-key orders into the till. | V-1…V-4 during a pilot; kit questions on orders outside the POS. |
| 4 | **"Pay at pickup" does not fit the one POS integration route open to a small developer,** which shows the kitchen only orders already paid (notes §19f). Both cannot hold on that route. | Settled when POS integration is taken up (F-6); recorded now so pay-at-pickup is not assumed to carry over. |
| 5 | **The scope is large for one person part-time, and this revision enlarged Stage A:** cart, chat, evaluation, cost measurement and a dashboard, then voice, then the rest of the dashboard. The original 4–6 week figure does not hold for it. | Founder hours against plan at each slice; the first demonstration slipping repeatedly is the signal. |
| 6 | **Nothing is validated:** the customer profile, the ranking of problems and the price range are assumptions, and there is no pipeline of restaurants. | The interviews and data requests in the kit. |
| 7 | **The prototype becomes the product by default** because it exists, and a polite reaction to a demonstration is mistaken for demand. Website chat, the most buildable part, has the thinnest demand evidence (notes §18.8, §20b). | Only ladder rungs count. The launch decision cites them, not the demonstration. D-12 and D-17 are decided, not drifted into. |
| 8 | **Voice economics and legal exposure.** Estimated $0.30–$0.90 per order call, with non-order calls costing the same (ESTIMATE, notes §4b); vendors of AI phone ordering are being sued under a state recording law (notes §7c). | Measured cost per call (P-22, P-23); a lawyer's answer to Q-003. |
| 9 | **Nothing can go live until legal questions are answered,** and legal advice has no date and no budget yet. Q-007 gates every pilot, including pay-at-pickup website ordering. | The owner scheduling the consultation; its cost. |
| 10 | **Defensibility is weak everywhere** (notes §18.8), and POS vendors are bundling conversational and voice ordering at little or no extra cost (notes §19e). | Interviews: what the POS vendor already offers each restaurant. |
| 11 | **Pilot A can succeed and prove nothing commercial.** If G-4 is not met, the product that can launch is not the product that was positioned (section 11). | G-4's results at the end of Stage B; the owner's decision under S-7. |
| 12 | **Under the outbound-messaging rule a phone order gets no written confirmation and no payment link,** while at least two competitors text a payment link (notes §3e, §7f). Pilot B would run on spoken confirmation and pay at pickup until Q-002 and Q-004 are answered. | Whether pilot restaurants accept that; the answers to Q-002 and Q-004. |

## 15. Stop or change signals

Adapted from notes §15. Thresholds are R, for the owner to set before outreach starts,
not after. Which signals mean *stop* and which *change course* is the owner's call (D-10).

| # | Signal | Measured by | Implication |
|---|---|---|---|
| S-1 | Fewer than 2 of 12 owners raise phone or order-taking problems unprompted | Interviews | The problem ranking is wrong; re-rank before investing in voice. |
| S-2 | Half or more of interviewed restaurants already get phone answering or AI ordering from their POS vendor at little or no cost | Interviews | The cheaper alternative is already in the building; change segment or offer. |
| S-3 | After about 10 demonstrations to qualified restaurants, none shares data or signs a pilot | Ladder tally | No commitment; do not launch. Revisit positioning. |
| S-4 | A pilot restaurant sees its agreed measures met and still declines to pay | End of pilot | Value is real but not worth paying for. |
| S-5 | Pilot staff stop acknowledging orders on the dashboard within 60 days | Pilot (V-1) | Risk 3 confirmed; POS integration becomes the first requirement. |
| S-6 | In live use, more than 1 order in 10 taken by conversation needs staff correction | Pilot (E-3) | Conversation is costing accuracy; take it out of the ordering path. |
| S-7 | G-4 is not met: reliability below the bar, cost per call above what the price can carry, or Q-003 answered unfavourably | Stage B measures; legal review | Voice stays out of the first product; the positioning must be revisited, because website ordering alone is the weakest offer. |
| S-8 | Winning a paying restaurant takes more than about 10 founder hours, or support exceeds about 1 hour per restaurant per month | Time log | The business does not fit one part-time person; change price, service model or goal. |
| S-9 | Keying dashboard orders into the till costs staff about as much time as the product saves them (new) | Pilot (V-2) | The staff-workload claim fails without POS integration; change the claim or bring F-6 forward. |

## 16. Outstanding decisions

**Decided by the owner on 2026-12-12 (OC), in the owner's words.**

| ID | Decision |
|---|---|
| D-5 | English only for Stages A and B. The system should handle Indian menu names, common spelling variations, pronunciation differences and English spoken with different accents (P-18, P-24). Full multilingual support remains deferred. |
| D-6(a) | Always disclose that the assistant is automated, using natural, concise wording at the beginning of each conversation. |
| D-6(b) | Only repeat restaurant-approved dietary labels. Never infer dietary suitability or provide allergy assurances. Refer all allergy-related questions to restaurant staff. |
| D-2 | Pay at pickup only for Stage A. Keep simulated online payment documented as deferred optional scope. Do not implement it during Stage A. |
| D-14 | Allow customers to modify their orders before confirmation. After confirmation, modifications and cancellations require staff intervention. Allow staff to reject pending orders and cancel accepted orders with a mandatory cancellation reason; cancellation of accepted orders is a Should for Stage A. Preserve the original order and its status history. Defer editing confirmed order contents. |
| D-15 | Accepting or rejecting an order constitutes acknowledgement. Unacknowledged orders must have configurable alerts and escalation. Basic escalation is demonstrated in Stage A: alert staff immediately; repeat the audible alert after 30 seconds; after 60 seconds prominently mark the order overdue; continue audible reminders every 30 seconds until accepted or rejected; resume the appropriate behaviour after reconnection. The timings are provisional. Configurable timing, external SMS escalation, telephone escalation and multi-device escalation are deferred until before live deployment. |
| D-16 | Missed-call and after-hours voice answering is the initial Pilot B operating model. Answering every call is evaluated later, based on measured economics. |
| D-18 | Learning objectives may influence technology selection when the alternatives are independently commercially and technically reasonable. |

Everything else in the table below is undecided, and every recommendation in it is R.
The rows for the decided items are kept as the record of the options considered. In the
implications column **B** is business, **T** is technical at product level (what would
have to exist, what gets harder, what is expensive to reverse) and **C** is cost.

| ID | Decision | Options | Recommended (R) | Implications | Blocks now? | Latest decision point |
|---|---|---|---|---|---|---|
| D-1 | Which payment option comes first in Stage C, and whose payment account takes the money | 1. Pay at pickup only at first. 2. Online payment only. 3. Both from the first live order. Money: (a) the restaurant's own payment account; (b) the provider's. | 1, then online payment through (a) once Q-006 is answered. Not (b) at this size. | **B:** Pay at pickup needs no payment-law answer; it brings no-shows the restaurant will blame on the product (notes §5.9). Prepaid is what the one open POS route accepts later (risk 4). **T:** Online payment adds failed payments, refunds on rejection and payment taken with no order (OR-8…OR-11). Holding restaurants' money adds payouts, disputes and tax handling, and is hard to undo. **C:** Card fees about 2.9% + $0.30 an order, normally the restaurant's (ESTIMATE); legal advice for Q-006. | No | Before Stage C checkout requirements, and before any pilot is offered |
| D-2 | How Stage A's checkout behaves | 1. Pay at pickup only. 2. Simulated online payment only. 3. Both, switched by a restaurant setting. | 3: pay at pickup in the first slice, simulated payment in a later Stage A slice. The simpler alternative is 1, which leaves OR-8…OR-11 to be met first with real money. | **B:** A demonstration shows both ways a restaurant can be paid. **T:** Brings the payment lifecycle into Stage A in simulation — the part most costly to get wrong later. **C:** Founder hours; no money moves. | **Decided 2026-12-12:** option 1, pay at pickup only; simulated payment deferred | — |
| D-3 | How order status reaches a customer before Q-002 and Q-004 are answered, and whether the messaging rule also covers email | 1. On-screen tracking only. 2. Plus email when the customer gives an address. 3. Plus text messages (unavailable until Q-002 and Q-004). | 1 for Stage A and the first pilot; treat email as covered by the rule until the owner says otherwise. | **B:** A customer who closes the page does not learn of a rejection or delay; staff may have to telephone. A phone order has no tracking at all under 1. **T:** 2 and 3 need a way to send messages, opt-out handling (M-15) and, for texts, registration. **C:** Texts about $0.01 a segment plus registration (ESTIMATE). | No — Stage A's form is on-screen tracking (OC) | Stage C requirements for M-4; before pilot terms are stated |
| D-4 | What escalation of an unacknowledged order means | 1. The dashboard alert repeats and grows more insistent. 2. Plus a call or text to a named member of staff after a set time. 3. Plus automatic rejection after a longer time, with the customer told. 4. Plus an alert to the founder. | 1 to 3, with times the restaurant sets; agree them with the first pilot restaurant. | **B:** An order nobody sees ends trust (G-3); automatic rejection stops a customer waiting for food nobody is making. **T:** 2 needs a way to reach a phone outside the dashboard; 3 adds a timed change of order status and, with online payment, an automatic refund. **C:** Cents per alert (ESTIMATE); 4 costs founder attention at peak. | No — Stage A demonstrates basic escalation (P-19) and a "waiting" status (OR-17) | Stage C requirements for M-6; agreed before the pilot starts. A bounded policy for orders that remain unacknowledged and for dashboard outages must be established before a live pilot (OC, 2026-12-12) |
| D-5 | Languages | 1. English only. 2. English plus one language the pilot restaurant's customers order in. 3. Several from the start. | 1 for Stages A and B; revisit from what interviews record (kit §1b). | **B:** A language could be a differentiator (notes §3f); unproven. **T:** Each language needs its own test set and accuracy evaluation (E-1) and, for voice, its own speech handling. **C:** Evaluation effort per language. | **Decided 2026-12-12** | Start of Stage A requirements |
| D-6 | Assistant behaviour: (a) saying it is automated; (b) dietary and allergen information; (c) what is kept from conversations; (d) a customer wants a person and nobody is free | (a) 1. Always, at the start, on every channel. 2. Only if asked. (b) 1. Decline every dietary and allergen question. 2. Repeat dietary labels the restaurant has approved on its menu — vegetarian, vegan, contains nuts, spice level — exactly as approved and nothing more; refer every allergy question to staff. 3. Answer allergen questions from data the restaurant supplies. (c) 1. Nothing beyond the order. 2. Kept for a short fixed period, for disputes and measurement. 3. Kept and reused to improve the product. (d) 1. Give the restaurant's number and keep the cart. 2. On a call, pass to the restaurant's line; if unanswered, say so and offer the cart or a later call. 3. Take a call-back request shown to staff. | (a) 1. (b) 2 in Stages A and B; with real customers, 1 until Q-007 is answered; not 3. (c) Stages A and B keep everything, because the conversations are tests; for real customers decide after Q-003, and never 3 without legal advice. (d) 1 and 2, agreed with the pilot restaurant. | **B:** (a) Disclosure laws are spreading and vendors are being sued (notes §7c–7d). (b) Under 1 the assistant refuses to say what the menu page already shows; under 3 a wrong answer is the gravest error available. (c) E-3 cannot be measured live under 1. **T:** (b) 2 needs dietary labels to be part of the approved menu, and tests proving a missing label is never read as "safe"; 3 needs complete allergen data per dish, kept current by the restaurant. (d) 3 adds a staff task to the dashboard. **C:** (b) 3 carries insurance and legal cost (Q-007). | **(a), (b): decided 2026-12-12.** (c), (d): no | (a), (b): start of Stage A requirements. (c): Stage C requirements, after Q-003. (d): Stage C requirements |
| D-7 | Pilot price, regular price and pricing model | The five models in section 12, alone or combined. Pilot free, or discounted and credited. | Decide nothing until Stage B has measured cost per call and one restaurant's call data exists. Working hypothesis: a base subscription with a stated allowance of voice usage, month to month, no onboarding fee for the first pilots. | **B:** The price afterwards must be stated before a pilot starts (kit §4). **T:** Allowances and usage charges need usage counted per restaurant and shown to it (M-17); tiers need capabilities that can be switched per restaurant. **C:** Margin exposure as in C-11. | No | Before the first pilot is offered |
| D-8 | When the product must serve more than one restaurant | 1. Build Stages A to C for exactly one restaurant; convert later. 2. Operate one restaurant, but build nothing that assumes there will only ever be one. 3. Full multi-restaurant operation from the start. | 2 — **Decided (OC, 2026-12-13): option 2**, as ADR-0007 defines it: one restaurant in operation, every record owned by a restaurant, full multi-tenancy deferred | **B:** G-7, G-9 and the planning figure of 5–10 paying customers need a second restaurant soon after the first pilot; under 1 the rebuild falls exactly when demand first appears. 3 is scope a single-restaurant MVP (OC) does not need. **T:** Which restaurant owns which data is among the choices hardest to reverse once real orders exist; it needs an ADR setting 1 beside 2 with the cost of converting. **C:** 2 costs a little more design and testing now; 1 a conversion later; 3 the most. | No | Before the Stage A architecture is approved |
| D-9 | Where missed-call recovery sits | 1. Stage D, as placed here. 2. Inside Pilot B in its caller-requested form, once Q-002 is answered. 3. Dropped. | 1; reconsider 2 when Q-002 is answered. | **B:** Sold alone it is a commodity at $17–$79 a month (notes §4a); the platform must not depend on it (OC). **T:** Calls must pass through the product and a text must be sent (Q-002, Q-004). **C:** Cents per text (ESTIMATE). | No | When Stage D is planned |
| D-10 | The launch decision date, the start of the six-month clock, and which signals mean stop | Clock starts at: 1. approval of this brief; 2. the first demonstration to a restaurant; 3. the first live order. Each of S-1…S-9 marked "stop" or "change course". | 2; set the launch decision date when Stage B is accepted; mark the signals before outreach. | **B:** Without a date and limits set in advance, the prototype becomes the product by default (risk 7). **T:** None. **C:** Bounds total founder time and spend. | No | Before the first demonstration to a restaurant |
| D-11 | Founder availability on Friday and Saturday evenings during a pilot | 1. Reachable every service evening. 2. Reachable at stated hours, relying on the fallback (M-10) otherwise. 3. No commitment. | 2 at least, for Pilot A; 1 for the first two weekends of Pilot B. | **B:** It is the support promise in the pilot outline; voice failing on a Friday is the reputational risk (risk 2). **T:** The less the founder is reachable, the more the product must notice its own failures and fall back unaided (OR-6, OR-7, OR-18). **C:** Founder evenings. | No | Before a pilot is offered |
| D-12 | Where prototype work ends and commercial production investment begins | 1. Stage C requirements and building start only after customer evidence, at a rung the owner names. 2. All of Stage C may be built in simulation in parallel; only live use waits. 3. The Stage C capabilities common to both pilots (M-3…M-9) may follow Stage B in simulation; work specific to a pilot or a restaurant — voice on a real line, live payment, a real menu — waits for a restaurant at rung 2. | 3 | **B:** 2 risks months of building a product nobody has committed to (risk 7); 1 honours "supported by customer evidence" most strictly but leaves nothing ready when a restaurant says yes. **T:** None; it orders the slices. **C:** Founder time spent before evidence: most under 2, least under 1. | No — Stages A and B are prototype work under every option | Before Stage C requirements begin |
| D-13 | Technology stack, hosting and suppliers | Not set in a product document. The owner's preferred technologies for evaluation are recorded in notes §2 (2026-12-13): "candidates, not approved technology decisions". | None from product. The choice must respect the planning budget, the complexity rule and the supplier risk in notes §7h. | **B:** Suppliers can change prices and terms. **T:** Decided by ADR, with alternatives. **C:** Within the planning budget; each paid commitment is authorised by the owner. | No for this brief and Stage A requirements | Architecture stage, after Stage A requirements are approved |
| D-14 | "Order modifications": before confirmation only, or also after an order is submitted (new) | 1. Before confirmation only — changes to the cart (P-3) and corrections in conversation (P-5); after submission only staff act, by rejecting. 2. The customer may also cancel until staff accept. 3. The customer may change or cancel until a cut-off, and staff may amend an order with the customer's agreement. | 1 for Stage A — the reading used in this brief; consider 2 for Stage C with OR-11. | **B:** How often customers change an order after placing it is unknown — an interview question. **T:** Changes after submission add order statuses, re-confirmation, re-pricing and, with online payment, part refunds. **C:** Founder hours; 3 the most. | **Decided 2026-12-12** | Start of Stage A requirements |
| D-15 | "Order acknowledgement" and "accept and reject": one step or two (new) | 1. One step — accepting or rejecting is the acknowledgement. 2. Two steps — staff first mark an order as seen, which quietens the alert, then accept with a preparation time or reject. | 1 for Stage A, matching the five confirmed capabilities; test 2 with the first pilot restaurant. | **B:** 2 lets busy staff quieten an alert without committing to a time, and creates orders that are seen but undecided. **T:** 2 adds an order status that every channel and the tracking page must show, and changes what "unacknowledged" means in G-3, M-6 and V-4. **C:** Small. | **Decided 2026-12-12** | Start of Stage A requirements |
| D-16 | Which calls the assistant answers in its first live form (new) | 1. Only calls staff do not answer, and calls outside opening hours. 2. Every call, with a route to staff. 3. A separate ordering number the restaurant advertises. | 1 | **B:** Under 1 a failure leaves the restaurant where it is today; 3 needs customers to learn a number. **T:** 1 and 2 depend on what the restaurant's phone service can pass on (kit §1b), set up per restaurant. **C:** About $40–$112 a month under 1 against $160–$450 under 2 (ESTIMATE on assumed volumes, notes §4c). | **Decided 2026-12-12:** option 1 | — |
| D-17 | Which pilot runs (new) | 1. Pilot A. 2. Pilot B. 3. One restaurant in two phases: website ordering and dashboard first, voice added when G-4 is met. | 3, with a restaurant chosen for a phone problem shown in its own call data (section 11). | **B:** Only Pilot B tests the confirmed positioning. **T:** Sets which Stage C capabilities are Must (section 6c). **C:** Section 11. | No | After Stage B's results; before the first pilot is offered |
| D-18 | How far learning objectives may "influence" a choice (new) | 1. A tie-break only, between alternatives otherwise equal — the earlier wording. 2. A factor that may decide between alternatives each of which is technically and commercially reasonable on its own merits. 3. A reason that can justify a component no requirement needs. | 2 — the reading used in section 18. | **B:** 3 would trade commercial focus for learning. **T:** 3 contradicts the complexity rule in the approved workflow and would need that document changed. **C:** Under 2, at most the difference between two reasonable alternatives. | **Decided 2026-12-12:** option 2, in the owner's wording | — |
| D-19 | Whether to run a limited voice feasibility experiment during Stage A (new; proposed after approval, at the owner's direction) | 1. No experiment; voice waits for Stage B. 2. A desk-only cost model, with no spending. 3. A limited hands-on experiment in two steps: listening and timing tests that need no part of the product, then a small spoken trial on the Stage A ordering engine. 4. Bring all of Stage B forward. | 3, with the owner deciding on the second step after seeing the first. The proposal is below. **Decided (OC, 2026-12-13): option 3, Step 1 only**, run alongside Stage A design where practical. Step 2 stays pending separate approval after the real-model typed-conversation evaluation has passed. | **B:** The positioning leads with voice; under 1 its main risks surface only after all of Stage A is built. 3 takes about three weeks of founder time from Stage A. **T:** Step 2 needs the ordering engine and typed conversation working first; what it builds is for measuring and need not be kept. It would bring a thin part of P-20, P-22 and P-24 into Stage A. **C:** About $35–$110 (ESTIMATE, notes §4b). The approval of this brief authorises none of it. | No — Stage A requirements proceed either way | Step 1: before the Stage A architecture is approved. Step 2: when typed conversation meets its accuracy bar |

**Voice feasibility experiment (D-19) — Step 1 approved by the owner on 2026-12-13; Step 2
undecided.** The owner's conditions (OC, notes §2): an experiment plan defines the test
dataset, scoring method, success criteria, failure criteria and limitations before
execution; the Step 1 budget is not a spending authorisation — named providers, current
pricing, data-handling terms and expected expenditure are presented before any paid
service is used; recording, consent and data-handling questions are resolved before any
volunteer recording is collected or any audio is sent to a provider; no production voice
infrastructure is implemented; and no conclusion about end-to-end voice ordering is drawn
from isolated speech-recognition tests. The plan is
[voice-feasibility-plan.md](voice-feasibility-plan.md), a Draft until the owner approves
it; once approved it governs Step 1 where it differs from the proposal below. The proposal as written: added on 2026-12-12 at the
owner's direction, after approval: "Propose the experiment, effort, cost and success
criteria before changing the approved scope." Nothing in the approved scope changes
unless the owner decides D-19. Everything here is R, every number is provisional, and
every cost is an ESTIMATE.

- **Technical risks it would test:** (1) recognition of North and South Indian dish names spoken with differing pronunciations and accents (P-24); (2) the loss of accuracy on telephone sound and with background noise; (3) turn-taking — the pause before each reply, and what happens when a caller interrupts or changes course mid-sentence; (4) whether a spoken order passes through the same menu, rules and cart as chat with integrity intact (G-2, E-4).
- **Economic risks it would test:** (5) the real cost of a minute of spoken conversation (C-2); (6) how long an order call lasts, including the read-back of a long order (C-3); (7) what abandoned, failed and non-order calls cost (C-5, C-6); (8) whether, at those figures, a price in the assumed range can carry voice on unanswered and after-hours calls (D-16, G-8).

| Option | What it would tell the owner | What it would not | Effort and cost |
|---|---|---|---|
| 1. No experiment; wait for Stage B | Nothing until Stage B. | Any of the eight, until all of Stage A is built. | None now. |
| 2. Desk-only cost model | Which combinations of call length, cost per minute and share of non-order calls make D-16's model pay — and so what a later test must find. | Whether speech works on this menu; any real cost. Everything stays an ESTIMATE. | 3–4 founder hours; no spending. |
| 3. Limited hands-on experiment, in two steps | Step 1: risks 1, 2 and 6, and a first reading of 5. Step 2: all eight, at small scale. | Anything about real callers. Rates from about 70 calls are rough — ten points or so either way, and rougher for each accent taken alone: enough to show a large problem, not a small one. | 45–55 founder hours; about $35–$110. |
| 4. Bring all of Stage B forward | Everything Stage B would. | Nothing more about real callers. | Not estimated; the largest. It delays the first Stage A demonstration most, and builds voice before typed conversation is proven. |

**Recommended: option 3,** with the owner deciding on Step 2 after seeing Step 1.

| | Recommended design |
|---|---|
| **Step 1 — listening and timing; needs no part of the product** | (a) *Listening test:* about 60 short recordings of orders from the fictional menu — North and South Indian dish names with quantities and modifiers — half in quiet, a quarter with background noise, a quarter recorded over an ordinary phone call. Each is passed through two or three speech services, using the services' own trial tools, and scored by hand: could the right dish, quantity and modifier be identified from what was heard? (b) *Timed role-play:* the founder reads the assistant's part — disclosure, order-taking, read-back, confirmation — while a volunteer orders, for ten orders of differing size. It gives call length with no spending. (c) The desk model of option 2, fed with (a) and (b). |
| **Step 2 — spoken trial on the Stage A ordering engine** | 30 orders drawn from Stage A's test set, so results compare directly with typed E-1: simple, multi-item, heavily modified, corrected part-way, ambiguous, an unavailable item, and requests that must be declined, including an allergy question. Each is spoken by two different speakers — 60 order calls — plus 10 calls that are abandoned, fail, or are not orders: opening hours, "is my order ready", a call outside opening hours, silence, hanging up mid-order. A third have background noise, a third have interruptions, and a third are made over an ordinary phone call to a test number. |
| **Who speaks** | The founder and three or four consenting adult volunteers with different accents — at least two varieties of Indian-accented English and one American (D-5). No real callers and no restaurant's line, as in P-20. Recordings are deleted after scoring unless the speaker agrees otherwise. |
| **What is measured** | Spoken E-1 and E-5…E-8, split by accent, noise and telephone sound; E-4; E-2; the pause before each reply, what interruptions do, and whether the speakers say the pauses bothered them; call length by kind of order; C-2 and C-3 from the actual bills; C-5 and C-6 in simulated form. |
| **Success criteria (provisional)** | *Feasible:* item recognition (E-5) ≥ 90% overall and ≥ 80% for every accent; spoken E-1 ≥ 75% in quiet; E-4 at 100%; a typical pause before replies of 2 seconds or less; cost per order call ≤ $0.90 (G-4); and cost per minute ≤ about $0.17 — the figure at which the 360 minutes a month assumed in notes §4c cost 40% of a $149 price (G-8). The second cost bar is the stricter: a call can meet G-4's and miss G-8's. That volume is for unanswered calls only; after-hours volume is unknown. *Not feasible as planned:* E-5 under 70% for any accent after one round of adjustment; a typical pause over 4 seconds; or cost per order call over $1.50. *In between:* the owner decides with the numbers. |
| **Time box and stop rule** | Step 1: 16 founder hours within two weeks. Step 2: 40 founder hours within three weeks, and a spending cap of $120 for the whole experiment. One round of adjustment only. When a limit is reached the experiment stops and reports what it has. A "not feasible" result in Step 1 stops Step 2 and brings S-7's question to the owner early. |
| **Effort and cost** | Step 1: 12–16 founder hours; under $15. Step 2: 30–40 founder hours, including the owner's approvals; about $30–$90 for some 300 minutes of spoken conversation at the $0.10–$0.30 planning range, and under $5 for a test phone number and call minutes (ESTIMATE; prices from notes §4b, working in notes §23). The hours are judgement, not measurement. Together about three weeks of the founder's time, taken from Stage A. |
| **What it does not prove** | How real callers speak, and whether they stay on the line once they hear an assistant; behaviour on a restaurant's own line; real kitchen and street noise; the real share of non-order calls, which only call data shows; several calls at once; anything legal (Q-003); demand or willingness to pay. It is on no rung of the ladder. |
| **Relation to Stage B** | It completes none of P-20…P-24; all five stay in Stage B. It would settle early the main unknown behind four of them: whether dish names are recognised across accents (P-24); what a spoken minute and an order call cost (P-22: C-2, C-3); a first, simulated figure for abandoned and non-order calls (P-23: C-5, C-6); and whether the one ordering engine serves speech (P-20). What remains for Stage B: P-20 and P-21 as a capability that can be demonstrated; the full spoken test set at Stage B's bar; the spoken exit (I-6); P-23 in full — and after it, G-4's bar with noisy and interrupted calls. |
| **Depends on** | Step 1: a draft list of the fictional menu's dishes and options, and nothing built. It is best finished before the Stage A architecture is approved, so that its findings are known then. Step 2: the Stage A menu, rules and cart (P-1…P-3, P-7); typed conversation at its provisional accuracy bar (P-5, E-1); the test set and its scoring (P-14, P-17); cost measurement (P-15). It does not need the dashboard. |
| **Needs that are not yet granted** | (1) Real use of paid speech and voice AI services and, for Step 2, a test phone number. The approval of this brief authorises no paid service; each needs the owner's explicit authorisation, and so does a free trial that accepts a supplier's terms. (2) Each volunteer's agreement to be recorded and to have the recording processed by a supplier. (3) For Step 2, under the approved workflow: approved requirements, a `Ready` task for anything Codex builds, and an ADR before an AI provider is chosen. (4) Step 2 moves work from Stage B into Stage A, which is a change to the approved scope that only the owner can make. |

**Open legal questions.** The questions themselves, with options and a recommendation
for each, are in [open-questions.md](open-questions.md). None is answered, none blocks
the current stage, and nothing here is legal advice.

| ID | Question, in short | Gates | Blocks now? | Latest decision point | Recommended handling (R) |
|---|---|---|---|---|---|
| Q-002 | Consent for an automated text to a caller or customer | Any automated text to a customer; F-1; F-4 | No | Before a text is promised to a restaurant or required in Stage C (D-3) | Send no texts in the first pilot; ask together with Q-004 when a text channel is wanted |
| Q-003 | Call recording, interception and AI disclosure; keeping chat conversations | M-12; M-13; keeping any real conversation | No | Before a pilot containing voice or live chat is offered | Consult after Stage B's results. Meanwhile the assistant always says it is automated and no real conversation is kept. **Owner, 2026-12-13:** Q-003 is included in the scope of the Q-007 consultation, and recording-related questions that affect the voice experiment (D-19) are brought forward |
| Q-004 | Registration for business texting | Any SMS to a real customer | No | With Q-002 | With Q-002 |
| Q-005 | WhatsApp business-messaging terms | F-3 | No | When F-3 is planned | Defer |
| Q-006 | Card payments, merchant of record, refunds, sales tax | Any live payment | No | Before online payment is promised in a pilot | Run the first pilot on pay at pickup (D-1); consult before online payment is added. **Owner, 2026-12-13:** including Q-006 in the Q-007 consultation is to be evaluated, if commercially reasonable |
| Q-007 | Liability for order and allergen errors; pilot terms; restaurants' customer data | **Every pilot, of either kind**; dietary information for real customers; receiving records that identify customers | No | Before the owner asks any restaurant to take part in a pilot (kit §2c) | Schedule and budget this consultation first: every route to a real order needs it. **Timeline accepted by the owner on 2026-12-13** (open-questions.md): budget and scope by 2027-01-15, question pack and lawyer by 2027-01-31, consultation by 2027-02-28 or earlier if pilot discussions require it. No legal expenditure or external communication is authorised by that decision |

## 17. What only restaurants can answer

Whether the problem is large enough to pay for; whether staff will work from a dashboard
outside the POS; which POS each runs; what they pay today; how often customers change a
placed order; and whether any will climb the ladder. The means of asking are in the kit.

## 18. Learning objectives

Recorded so that architecture and design work can cite them (O-2). The owner's learning
objectives (OC): AI engineering; agentic AI; LLM application development (an *LLM*, a
large language model, is the kind of AI that holds the conversation); backend
engineering; software architecture; database engineering; cloud infrastructure; platform
engineering; site reliability engineering; automated testing; observability (being able
to see what a running system is doing); and CI/CD (automated checking and release of
changes).

The owner's directions (OC): explain significant technical decisions, alternatives and
engineering trade-offs; avoid unnecessary complexity, premature optimisation and
speculative infrastructure; "learning objectives may influence technically and
commercially reasonable alternatives."

- **L-1** — Learning value may decide what the *prototype* is (OC).
- **L-2** — Learning objectives may influence the choice between technically and commercially reasonable alternatives (OC; reworded to the owner's sentence of 2026-12-12 — it previously read "break a tie between commercially reasonable alternatives"). They do not make an alternative reasonable, and they do not justify a component that no approved requirement needs (the complexity rule in [workflow.md](workflow.md#principles)).
- **L-3** — Production investment and launch are decided on commercial evidence alone (OC).
- **L-4** — Learning value is never evidence that restaurants will pay. A capability that is in scope mainly because it is instructive is labelled as such (OC).
- **L-5** — Where a design choice is made for learning under L-1 or L-2, the document that records it says so, alongside the simpler alternative (R).
- **L-6** — Learning objectives may influence technology selection when the alternatives are independently commercially and technically reasonable (OC; the owner's wording of 2026-12-12; D-18, decided). The complexity rule in the approved workflow still applies.

**A difference in meaning, reported and not smoothed over.** The owner's earlier answer
(Round 3) was that learning "can decide what the prototype is and break ties". The new
sentence is broader — "influence" is more than breaking a tie between equals — and also
stricter: the alternative must be technically as well as commercially reasonable. The
owner settled it on 2026-12-12, in the words of L-6 (D-18). One tension
remains for the architecture stage: observability, CI/CD, platform engineering and site
reliability are exercised mainly by running a live system, and a deliberately simple
single-restaurant product gives them little to work on (notes §5.12, §20a).

## 19. How the work is done

Roles, approvals and the path from requirements to accepted software are defined once,
in [workflow.md](workflow.md) and ADR-0001. The owner's summary of responsibilities
(notes §2, refinement item 11) is consistent with it; where the summary is shorter, the
workflow applies. After the owner explicitly approves this brief, `business-analyst`
begins requirements for Stage A only (OC).

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-12 | Initial draft, from the interview log in discovery-notes.md sections 1–2 (through the owner's response to Round 4) and the research in sections 3–22. | — |
| 2026-12-12 | Revised on the owner's thirteen refinement instructions (notes §2). **Structure:** four stages A–D replace "prototype / MVP / future" (6a–6d keep their content); new sections 7 (AI behaviour and order integrity), 8 (dashboard), 9 (operational reliability), 12 (pricing and unit economics) and 19; later sections renumbered. **Vision:** restated as eleven named parts. **Goals:** G-1's measure narrowed to interpretation, and submission integrity moved to new G-10; G-7's six-month clock labelled as undecided; G-2, G-3, G-4 and G-8 reworded to cite the new measures. **Capabilities:** P-4, P-7, P-14 re-labelled R → OC where the owner now states them; P-8 reworded from "declines dietary requests" to the owner's "never invents… no allergen assurance"; P-15 raised from Should to Must; P-16, P-17, P-23, M-16, M-17 added; Stage C priority now given per pilot path, which makes M-12 and M-13 Must in one pilot and absent from the other, and raises M-14 to Must. **New series:** I-1…I-7, E-1…E-4, V-1…V-4, OR-1…OR-18, C-1…C-11. **Signals:** S-9 added. **Decisions:** D-1…D-13 expanded with options, recommendation, implications, blocking status and latest decision point; D-6 set out in four parts; D-12's decision point moved from approval of this brief to before Stage C requirements; D-14…D-18 added. **Learning:** objectives list extended; L-2 reworded to the owner's sentence; L-6 added. **Out of scope:** the dietary row reworded to the owner's terms; the revenue-target row reworded. No existing identifier was renumbered or reused. | — |
| 2026-12-12 | **Approved by the owner**: vision, stages, scope, exclusions and goals. Recorded with the approval, in the owner's words: decisions D-5, D-6(a), D-6(b), D-14, D-15, D-16 and D-18 (head of section 16). Consequent changes: P-8, P-11, P-14, P-21 and M-12 reworded to the decisions; P-18 (spelling variations of Indian menu names) and P-24 (pronunciation and accents) added under D-5; separate accuracy measures E-5…E-8 added, with E-1 named as the complete-order measure; L-6 replaced by the owner's wording; Pilot B's operating model, and the distinction between discovery interviews and pilot recruitment, added to section 11; section 1 states that numerical targets stay provisional and that the approval authorises no spending or external commitment. No existing identifier was renumbered or reused. | Product owner, 2026-12-12 |
| 2026-12-12 | Added after approval, at the owner's direction ("propose the experiment, effort, cost and success criteria before changing the approved scope"): decision D-19 and a proposal for a limited voice feasibility experiment during Stage A, in section 16. **Undecided.** It changes nothing in the approved scope and authorises no spending. No other content was changed. | — (a proposal; not approved) |
| 2026-12-12 | Clarifications that change no meaning: P-18 and P-24 added to the cross-references in the vision table; Stage B's success measures gain a reporting line for P-24; G-8 notes that its 40% ceiling and G-4's cost-per-call ceiling can disagree and are reconciled when cost is measured. | Not required (no change of meaning) |
| 2026-12-12 | Updated with the owner's decisions from the Stage A requirements review (notes §2), at the owner's instruction. **Goals:** G-2's measure reworded to identical validated carts producing identical orders regardless of channel (Q-008); G-3's Stage A measure conditioned on a connected, operational dashboard with sound enabled, with reconnection behaviour added (Q-009); G-1's test set sized at 40 cases growing to 100. **Payment:** D-2 decided — Stage A is pay at pickup only; simulated online payment is deferred optional scope; OR-8…OR-10 leave Stage A. **Dashboard:** P-19 (basic escalation in Stage A) added and M-6 narrowed to the deferred forms; P-25 (staff cancel an accepted order with a mandatory reason, Should) added. **Allergy statements:** P-26 added. **Checkout:** P-4 reworded for estimated and staff-confirmed pickup times and for ordering outside opening hours; the reach of "defer scheduled ordering" is open (Q-016). **Evaluation:** 12 unscripted trial orders; at least 50 integrity tests; any integrity violation blocks the relevant acceptance milestone; the sizes are initial engineering and demonstration criteria. **Delivery:** milestones A1–A5 added to section 6a. No existing identifier was renumbered or reused. | Product owner, 2026-12-12 |
| 2026-12-12 | Wording brought into line with decisions the owner had already made (Q-020), with no new decision: section 13 items 4 and 5 restate G-2 and G-3 as reworded; D-4's row and sections 7 and 8 no longer describe Stage A's dashboard as five capabilities with a plain repeating alert. Two provisional definitions in section 7 are left as they are until the Stage A requirements are approved: E-1 ("run the same way after every change") and E-4 (which counts I-7 per order). | Product owner's decisions of 2026-12-12; no change of meaning |
| 2026-12-12 | Updated with the owner's decisions for the final requirements review (notes §2). **Scope:** P-4 — same-day scheduled pickup during operating hours is in full Stage A, after the minimum demonstration; future-date ordering and submission while closed are deferred (Q-016). P-26 — an explicit way to declare an allergy, detection supplementary, never silently truncated, submission prevented over the limit, staff review as a recorded condition of acceptance with no separate status, the assistant never removes a declaration or guarantees safety (Q-017). P-19 and OR-17 — the customer is told after five minutes, with a contact option; nothing is accepted or rejected automatically in Stage A; a bounded policy before a live pilot (Q-018; D-4). P-1 and P-2 — one-level modifiers defined; item-level availability. **Milestones:** A0 added and the boundaries accepted, with the rules on integrity tests, violations and reassessment; A3 can start with a mock AI provider; real-model evaluation needs separate authorisation (Q-019). **Evaluation:** E-1's rerun rule; E-3's trial is exploratory, with counts; E-4's fifty tests are a minimum; E-5 to E-8 stay provisional and do not guarantee complete-order accuracy; section 13 items 3 and 9. **Before going live:** staff authentication before any external deployment; tax validated against an actual receipt; section 8 notes the tablet-sized design constraint. The detailed amendments to the Stage A assumptions are recorded in requirements.md section 11. | Product owner, 2026-12-12 |
| 2026-12-13 | Updated with the owner's answers to the five final-review questions, "Accept all five" (notes §2; Q-021). P-8 — an allergen-ingredient question counts as allergy-related; P-26 — what "referred to staff" means in Stage A; milestone A3 — accepted in two parts; E-3 and section 13 item 3 — the trial's 15% is not a pass mark; go-live gates — an isolated demonstration is the founder's own equipment, in the founder's presence; section 8 — the laptop is the dashboard's test device and the diner site is still checked on an iPhone. Also the earlier correction of section 8 to quote the owner on the test device, and of E-1's rerun rule (Q-020). | Product owner, 2026-12-13 |
| 2026-12-13 | E-4's definition corrected (Q-020, resolved): order integrity is two counts — I-1 to I-4 on submitted orders, and I-7 on the assistant's replies — because I-7 is a rule about what the assistant says and leaves nothing on an order. This is how the Stage A requirements measure it (EVAL-030, EVAL-033). The 100% rule is unchanged. Made when the owner approved the requirements, as the owner had been told it would be. | Product owner, 2026-12-13 |
| 2026-12-13 | The owner's decisions after approving the requirements (notes §2). **D-19:** option 3, Step 1 only, with the owner's conditions; Step 2 undecided. **Q-007:** the proposed timeline accepted, with Q-003 in the consultation's scope and Q-006 to be evaluated for it. **D-13:** a pointer to the owner's candidate technologies, which are not decisions. Nothing else changed; no spending is authorised. | Product owner, 2026-12-13 |
| 2026-12-13 | D-8 recorded as decided: the owner accepted ADR-0007 (option 2) on 2026-12-13 (notes §2). A record of a decision already made; no other text changed. | Product owner, 2026-12-13 (ADR-0007) |
| 2026-12-18 | Section 10: one pointer line to `pos-plan.md` (Draft). No scope, stage, priority or exclusion changed; the proposed change to this brief is PC-1 in that plan and is not in force. | Pointer provided for by Q-034 option 2 (product owner, 2026-12-18); no change of meaning |
