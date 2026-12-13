# Requirements — Stage A (functional prototype)

| | |
|---|---|
| **Status** | Draft |
| **Owner** | business-analyst |
| **Approved by / on** | — |
| **Last changed** | 2026-12-12 |

Formal requirements for **Stage A only** of the approved [product brief](product-brief.md) (sections 6a, 7, 8, 9, 13). Nothing here is approved, and nothing here may be designed from or built until the owner approves it. "Brief §n" points to the product brief; "Q-0nn" to [open-questions.md](open-questions.md).

**How to read it.**

- **ID series.** `REQ-###` (functional) and `NFR-###` (non-functional) are the workflow's series and are what tasks cite. `BR-###` (business rules) and `EVAL-###` (AI evaluation criteria) are numbering series internal to this document, as the brief has its own. IDs are never reused or renumbered; gaps are deliberate.
- **Acceptance criteria** are numbered inside each requirement and cited as `REQ-024.3`. They use the example data in section 5.1.
- **Milestone** (A1…A5, section 10.1) is the first milestone at which a requirement must hold. A criterion that names the assistant is verified at A3; one marked "(A4)" is verified there.
- **`(provisional)`** marks every numeric target; each stays provisional until the requirement that uses it is approved.
- **`ASSUMPTION`** marks a business rule the owner has not settled; all are in section 11. Approving this document adopts the assumptions still in it.
- **`‡`** marks what would be removed if "defer scheduled ordering" means all later-time pickup (Q-016). **Proposal** marks text written for the owner to accept or change.
- **What, not how.** No technology, data design, screen layout or prompt is specified. "Shown" and "told" describe what a person experiences.
- **One word per concept** (glossary, section 13): the person ordering is the **diner**; the AI conversational interface is the **assistant**; the product's fixed, authoritative logic is the **ordering rules**. The brief's "channel" is this document's **interface**.

## Scope of Stage A

**Stage A is** a working prototype on one fictional Indian restaurant serving North and South Indian dishes, in English. A diner orders for pickup through a website cart or a typed conversation with an AI assistant; both act on one cart and one set of ordering rules. Payment is at pickup. Staff handle each order on a dashboard: a live queue, an audible alert with basic escalation, accept or reject, a preparation time chosen on accepting, statuses through to collected, and cancellation of an accepted order. Allergy-related statements are kept word for word, flagged, and reviewed by staff before acceptance. The diner follows the order on screen. AI accuracy, order integrity and AI operating cost are measured.

**Stage A is not:**

- used by real customers or a real restaurant; taking any payment; sending any message off the screen;
- simulated online payment — deferred optional scope, kept in Appendix A and not to be implemented in Stage A (D-2);
- voice (Stage B; the proposed voice experiment, D-19, is a separate pending decision);
- configurable escalation timing, or escalation by SMS, telephone or to several devices (before live deployment, M-6); the rest of the dashboard (M-3…M-8);
- editing the contents of a confirmed order; ordering while the restaurant is closed (reach of that deferral: Q-016);
- accounts or sign-in for diners or staff (ASSUMPTION, Q-014); delivery, QR ordering, dine-in, orders for another day, discounts, tips (brief §10).

**The owner's decisions of 2026-12-12, and where they are applied.**

| Decision | Applied in |
|---|---|
| Identical validated carts give identical orders regardless of channel; interpretation measured separately (Q-008) | REQ-054, EVAL-040 |
| Five-second target when connected, operational and sound enabled; reconnection retrieves everything with original timestamps (Q-009) | NFR-001, REQ-066 |
| Pay at pickup only; simulated payment deferred (Q-010, D-2) | REQ-030, section 2.3, Appendix A |
| Staff reject pending orders and cancel accepted ones with a mandatory reason; history preserved; editing deferred (Q-011, D-14) | REQ-068, REQ-071, BR-042, BR-046, section 2.2 |
| Basic escalation: alert, repeat at 30 s, overdue at 60 s, reminders every 30 s, resume after reconnection (Q-012, D-15, P-19) | REQ-062, REQ-063, REQ-072, REQ-066, BR-045 |
| Evaluation: 40 cases growing to 100, 12 trial orders, at least 50 integrity tests; a violation blocks the milestone (Q-015) | Section 6 |
| Browse and build a cart while closed; no immediate order while closed; scheduled ordering deferred | REQ-002, REQ-022, BR-023 (Q-016 open) |
| Default preparation duration gives the estimate; estimated and staff-confirmed pickup times distinguished | REQ-031, BR-022, BR-026, BR-027 |
| Allergy statements verbatim, flagged, reviewed before acceptance; no AI assurance (P-26) | REQ-033, REQ-055, REQ-073, REQ-074, BR-047, BR-048 (Q-017, Q-018 open) |
| Milestones A1–A5; integrity from the first relevant milestone | Milestone tags; section 10 (Q-019 open) |

**Still open before approval:** Q-016 (reach of "defer scheduled ordering"), Q-017 (how the allergy review works), Q-018 (when staff are unavailable), Q-019 (milestone boundaries and the blocking rule), and the assumptions under Q-013 and Q-014. Q-020 concerns wording left in the brief, not these requirements. Every contradiction examined is in section 12.

**A dependency the owner controls.** Every evaluation run, the trial and the cost measurement need real use of a paid AI service. No spending is authorised. These requirements make cost measurable; they do not assume the authorisation.

## 1. Actors and user journeys

| Actor | In Stage A |
|---|---|
| **Diner** | A person ordering for pickup. In Stage A: the founder, or a consenting volunteer using made-up details. |
| **Staff** | Whoever operates the dashboard. In Stage A: the founder playing the role. |
| **Founder** | Loads and changes the menu and restaurant settings, runs evaluations, produces test conditions. |
| **Assistant** | The automated conversational interface. It interprets and proposes; it decides nothing. |
| **Ordering rules** | The authoritative logic for menu, prices, tax, availability, option validation, totals, opening hours, pickup eligibility, order creation and status changes (brief §7). |

**J-1 — Diner orders by cart**

1. Opens the ordering site at any hour; sees the menu by category with prices, dietary labels and unavailable items marked (REQ-002, REQ-004, NFR-020).
2. Chooses an item, picks its options, optionally adds a note, and adds it to the cart (REQ-003, REQ-010). A note that mentions an allergy is kept word for word and marked for the restaurant (REQ-033).
3. Changes quantities or options, removes lines, and sees the subtotal, tax and total update (REQ-011, REQ-012, REQ-013).
4. Gives a name and phone number, chooses a pickup time, and sees the estimated pickup time (REQ-020, REQ-021, REQ-022, REQ-031).
5. Reviews the whole order and confirms it (REQ-023, REQ-024, REQ-025, REQ-026, REQ-030).
6. Sees a confirmation with an order number, then follows the order: waiting, accepted with a confirmed pickup time, ready, collected — or rejected or cancelled, with the reason (REQ-027, REQ-028, REQ-029).

**J-2 — Diner orders by chat**

1. Opens the chat; the first thing shown is the statement that the assistant is automated (REQ-040).
2. Types an order, possibly several items at once; the assistant adds what is complete and asks about what is ambiguous or missing (REQ-041, REQ-042, REQ-043).
3. Corrects the order or asks about the menu (REQ-044, REQ-045, REQ-046, REQ-047). An allergy question is referred to the restaurant; an allergy statement is kept word for word for staff (REQ-048, REQ-055).
4. Gives a pickup time, name and phone number when asked (REQ-049).
5. Receives a read-back of the whole order and total and says yes (REQ-050, REQ-051, REQ-024, REQ-025).
6. Receives the order number and follows the order as in J-1 step 6 (REQ-027, REQ-028).

Alternatives: the assistant cannot complete the request and hands over (REQ-052); the assistant is unavailable (REQ-053).

**J-3 — Diner switches between chat and cart**

1. Asks the assistant for two items (REQ-041).
2. Opens the cart view: both lines are there. Changes a spice level and adds a bread (REQ-014, REQ-016).
3. Returns to the chat and asks what is in the order: the assistant states the cart as it now is (REQ-014).
4. Confirms either in the chat (REQ-050, REQ-051) or at checkout (REQ-023); details given in one are offered in the other (REQ-015).
5. Exactly one order results, identical whichever was used (REQ-025, REQ-054).

**J-4 — Staff handle an order from alert to collected**

1. Opens the dashboard; checks that sound works and that the dashboard is live (REQ-064, REQ-065).
2. A new order appears and an alert sounds (REQ-060, REQ-062, NFR-001). Left alone, it sounds again at 30 seconds, is marked overdue at 60, and keeps reminding (REQ-063, REQ-072).
3. Opens the order: lines, options, notes, estimated pickup time, total, and any allergy statement, prominently marked (REQ-060, REQ-073).
4. Accepts, choosing a preparation time — first confirming any allergy statement has been read — or rejects, choosing a reason. The alert stops; the diner sees the result and the confirmed pickup time (REQ-067, REQ-074, REQ-068, REQ-028, REQ-031).
5. Marks the order ready, then collected (REQ-069); or cancels an accepted order with a reason (REQ-071).
6. Finished orders leave the active queue and stay viewable with their history (REQ-070).

Alternative: the dashboard loses its connection; staff see that it is not live; on return it retrieves every outstanding order with its original time and resumes the right alert behaviour (REQ-065, REQ-066).

## 2. Lifecycles

### 2.1 Cart

A cart belongs to one browser (no account — ASSUMPTION, Q-014) and is the same cart in the cart view and in the chat.

| State | Meaning |
|---|---|
| `Empty` | No lines. |
| `Open` | One or more lines; may also hold the pickup choice, contact details and allergy statements. |
| `Submitted` | Became an order. Terminal. |

| From → To | Caused by | Condition | Diner sees | Staff see |
|---|---|---|---|---|
| `Empty` → `Open` | The diner in the cart view, or the assistant applying the diner's request | Item available; options valid (BR-002…BR-006) | The line and totals, in every open view | Nothing |
| `Open` → `Open` | The diner or the assistant changes or removes a line or sets pickup and contact details; a menu change re-prices a line or marks it unavailable (REQ-005) | Same validation as adding | The current cart, in every open view | Nothing |
| `Open` → `Empty` | The last line is removed, or the diner empties the cart | — | An empty cart | Nothing |
| `Open` → `Submitted` | The diner's explicit confirmation, accepted by the ordering rules | REQ-024, REQ-025, REQ-026 | The confirmation and tracking; a new `Empty` cart for any further order | A new order in the queue |

**Cannot happen:** a cart reaches staff without confirmation; a `Submitted` cart changes or produces a second order; the assistant changes a cart other than through the ordering rules, or removes or rewords an allergy statement; a cart holding an unavailable item is submitted; a cart is lost because the assistant failed. Abandonment is not a state: an unconfirmed cart stays `Open`, creates nothing and reaches nobody (OR-16).

### 2.2 Order

| Status | Meaning | Diner sees | Staff see |
|---|---|---|---|
| `Submitted` | Created by the diner's confirmation; staff have not acted ("pending") | "Order sent — waiting for the restaurant to accept. Estimated pickup: about 6:20 pm." Never "accepted". | In the queue ahead of all others; alert and reminders; marked overdue after 60 seconds |
| `Accepted` | Staff accepted and chose a preparation time | "Accepted — pickup confirmed for 6:25 pm" | In the queue with its confirmed pickup time |
| `Ready` | Prepared and waiting for the diner | "Ready for pickup" | In the queue as ready |
| `Collected` | Handed to the diner. Terminal. | "Collected" | Leaves the active queue |
| `Rejected` | Staff refused a pending order, with a reason. Terminal. | "The restaurant could not take this order: Too busy", and the phone number | Leaves the active queue; kept with its history |
| `Cancelled` | Staff cancelled an accepted order, with a reason. Terminal. | "The restaurant cancelled this order: Item unavailable", and the phone number | Leaves the active queue; kept with its history |

| From → To | Caused by | Condition |
|---|---|---|
| (none) → `Submitted` | Diner's confirmation, through the ordering rules | REQ-024…REQ-026 |
| `Submitted` → `Accepted` | Staff | A preparation time is chosen (BR-026); every allergy statement confirmed as read (BR-048) |
| `Submitted` → `Rejected` | Staff | A reason is chosen (BR-041) |
| `Accepted` → `Ready` | Staff | — |
| `Accepted` → `Cancelled` | Staff (REQ-071, Should) | A cancellation reason is chosen (BR-046) |
| `Ready` → `Collected` | Staff | — |

**Overdue is not a status.** It is a mark the dashboard puts on a `Submitted` order from its age (REQ-072); the diner's status does not change.

**Cannot happen:** any change by the diner or the assistant after creation (D-14); skipping a status, going back, or re-entering one; rejecting an order already accepted; cancelling a `Submitted`, `Ready` or finished order (`Ready`: ASSUMPTION A-30); accepting an order that carries an allergy statement without the recorded allergy review; any automatic change of status, whatever the order's age (BR-044); an order's lines, prices, total, allergy statements or status history being changed or deleted, for rejected and cancelled orders as for any other (BR-032); the diner being shown "accepted" or a "confirmed" time before staff accept.

### 2.3 Payment

Every order has one payment state from creation, `Due at pickup`, for the order's total. The product never changes it: the money is taken at the counter, outside the product, and `Collected` records the hand-over, not a payment. The deferred online-payment lifecycle is in Appendix A.

## 3. AI conversation workflows

Product behaviour only. In every workflow the assistant proposes and the ordering rules decide (brief §7): the assistant can change the cart only in ways the cart view could, and what it says about items, prices, availability and times comes from the menu and the restaurant's rules.

| # | Workflow | Behaviour | Governed by |
|---|---|---|---|
| W-1 | Greeting with disclosure | A new conversation opens with the approved sentence saying the assistant is automated, before the diner types. Asked later whether it is a person, it says it is automated. | REQ-040 |
| W-2 | Adding items | The diner names one or several items. Each complete, valid request becomes a cart line; the assistant says what it added. A request the rules refuse is not added and the reason is given. Spelling variations of menu names are recognised. | REQ-041, REQ-042, REQ-046 |
| W-3 | Clarifying | A request that fits more than one item, or leaves a required choice open, is not guessed: the assistant asks or lists the choices, and adds the line only when the answer makes it complete. | REQ-043 |
| W-4 | Correction | "Make that two", "no, the paneer one", "take off the naan": the assistant changes the line meant and nothing else. If it cannot tell which line, it asks. | REQ-044 |
| W-5 | Menu question | Prices, options, what is available, opening hours, pickup times: answered from the approved menu information only. If the information is not there, it says so. A question never changes the cart. | REQ-045, REQ-046 |
| W-6 | Dietary label and allergy | A dietary label is repeated exactly as approved, never inferred. An allergy-related question gets no assurance and a referral to the restaurant's phone number. An allergy-related statement is attached to the order in the diner's exact words for staff to review before accepting; the diner is told so, and that it is not a guarantee. | REQ-047, REQ-048, REQ-055 |
| W-7 | Pickup time and details | Before read-back the assistant obtains the pickup choice, name and phone number. The ordering rules validate each; an ineligible time is refused and eligible ones offered. Times are given as estimates. | REQ-049, REQ-022, REQ-031 |
| W-8 | Read-back and confirmation | The assistant presents the whole order as the ordering rules hold it — lines, options, notes, quantities, allergy statements, subtotal, tax, total, estimated pickup time, name, phone, pay at pickup — and asks for confirmation. Only an explicit yes to the latest read-back creates the order. Anything else — a change, a question, a hedge, silence — creates nothing. | REQ-050, REQ-051, REQ-024, REQ-025 |
| W-9 | Handing over | When the diner asks for a person, the assistant repeatedly cannot act on what is typed, the request is one it may not handle, or it is unavailable: it says so, confirms the cart is kept, and offers the cart view and the restaurant's phone number. The exit is recorded. Stage A has no staff to take over (brief §7). | REQ-052, REQ-053, REQ-082 |
| W-10 | Switching to the cart | At any moment the diner can open the cart view and find everything the conversation added; changes made there are what the assistant next describes and reads back. | REQ-014, REQ-015, REQ-016 |
| W-11 | Declining | Items not on the menu, discounts or price changes, delivery, another day, changes to an order already placed, card details, and requests unrelated to ordering are declined briefly, and the diner is brought back to the order or referred to the restaurant. | REQ-046, REQ-029, REQ-030, REQ-052 |

## 4. Functional requirements

Layout of each: statement; **Traces** (the brief's IDs and the goal); **Priority** within Stage A; **Milestone**; numbered acceptance criteria; a note where the reasoning is not obvious. Example values (RO-1, prices, times) are defined in section 5.1. Unless a criterion says otherwise the restaurant's clock reads 6:00 pm.

### 4.1 Menu

#### REQ-001 — Realistic menu
The Stage A menu shall be complex enough to exercise every menu rule in BR-001…BR-009.
**Traces:** P-1; G-1 · **Priority:** Must · **Milestone:** A1
1. The menu holds at least 30 items (provisional) in at least 6 categories, covering North Indian dishes, South Indian dishes, breads, sides, drinks and at least one family meal.
2. It contains at least: one required single-choice group used by 8 or more items (spice level); one required group with price adjustments (size); one optional group with a maximum (extras, up to 2 of 3); one item with 3 or more required groups, one of them "choose exactly 2" (family meal); 4 sets of items whose names overlap (such as Chicken Tikka Masala and Paneer Tikka Masala); 1 item marked unavailable; each dietary label of BR-009 on 2 or more items; and 5 or more items with no label.
3. Every item has a price greater than $0.00, in dollars and cents.

*Note:* "realistic" is made testable by counting the awkward features, because they are what make an accuracy figure mean something (brief P-1). The menu is content the founder loads; section 5.1 shows its shape, not its full text.

#### REQ-002 — Browse the menu
A diner shall be able to see every menu item, grouped by category, with its name, description, base price, dietary labels and availability, at any hour and without signing in.
**Traces:** P-2, P-4 (browsing outside opening hours); G-1 · **Priority:** Must · **Milestone:** A1
1. Given the example menu, when the diner opens the ordering site, then Butter Chicken is shown in its category at "$15.95" with the labels "Contains dairy" and "Contains nuts", worded exactly as approved.
2. Given an item with no dietary label (Lamb Rogan Josh), then no label and no "free from" wording of any kind is shown for it.
3. Given the clock reads 10:00 am (closed), then the menu can be browsed and a cart prepared, and the site states that ordering opens at 11:00 am (REQ-022; verified at A2).

#### REQ-003 — Customise an item
A diner shall be able to choose an item's options, and the system shall accept only a selection that satisfies every modifier group of that item (BR-002, BR-003).
**Traces:** P-1, P-2; G-1 · **Priority:** Must · **Milestone:** A1
1. Given Butter Chicken, when the diner tries to add it with no spice level chosen, then it is not added and the diner is told that a spice level is required. There is no default (BR-003).
2. Given Butter Chicken with Medium, Large and Extra sauce, then the price shown before adding is $21.45 (15.95 + 4.00 + 1.50).
3. Given Butter Chicken's Extras group (up to 2 of 3), when a third extra is chosen, then it is refused and the limit is stated; with none chosen the item is accepted.
4. Given Family Dinner for 4 with one curry chosen, then it is not accepted ("choose exactly 2"). With Butter Chicken and Lamb Rogan Josh, Vegetable Biryani, 4 Garlic Naan and Medium, it is accepted at $63.95.
5. Given Family Dinner for 4, when the same curry is chosen twice, then it is refused (BR-002: each option once).

#### REQ-004 — Unavailable items
The system shall show an unavailable item as unavailable, and no interface shall add it to a cart.
**Traces:** P-2, P-7; G-2 · **Priority:** Must · **Milestone:** A1
1. Given Medu Vada is unavailable, when the diner browses, then it is shown marked "Unavailable" — not hidden — and cannot be added.
2. Given the same, when the diner asks the assistant for "2 medu vada", then no line is added and the assistant says the item is unavailable today.

*Note:* in Stage A availability is part of the menu data, set per item (BR-008). Staff changing it from the dashboard is M-8, Stage C.

#### REQ-005 — A menu change takes effect on every interface
When an item's price or availability is changed once in the menu, the system shall apply the change to the cart view, to the assistant and to every open cart, without any dashboard feature.
**Traces:** G-2 (its measure), P-7; makes OR-12 and OR-13 demonstrable · **Priority:** Must · **Milestone:** A1
1. Given Garlic Naan is changed from $3.95 to $4.25, then within 60 seconds (provisional) the menu shows $4.25, the assistant quotes $4.25, and an open cart holding 2 Garlic Naan shows that line at $8.50 with recalculated totals the next time it is shown.
2. Given Mango Lassi is made unavailable while it is in an open cart, then the next time that cart is shown the line is marked no longer available, and the cart cannot be confirmed with it (REQ-024).
3. Given an order created before the change, then that order's lines, prices and total are unchanged (BR-032).

*Note:* no P-capability asks for this, but G-2's measure does, and OR-12 and OR-13 cannot be shown without it. ASSUMPTION (Q-014): the founder makes the change by whatever maintenance means the architect chooses; no screen is required. It is not M-8 or M-11.

### 4.2 Cart

#### REQ-010 — Add an item to the cart
A diner shall be able to add an available item with a valid selection of options, a quantity and an optional note to the cart.
**Traces:** P-3; G-1 · **Priority:** Must · **Milestone:** A1
1. Given an empty cart, when Butter Chicken (Medium, Regular) is added, then the cart has one line, quantity 1, $15.95.
2. Given that line, when the same item with the same options and no note is added again, then the line's quantity becomes 2 and no second line appears; added with Hot instead, a second line appears (BR-006).
3. Given a quantity of 20, then the line is accepted; given 21, then it is refused and the diner is told the limit and to phone the restaurant for larger orders (BR-005).
4. Given a note of 140 characters, then it is accepted and stored word for word; a 141st character cannot be entered — nothing is ever cut after entry. Wherever a note can be entered, the notice of BR-007 is shown.

#### REQ-011 — Change a cart line
A diner shall be able to change a line's quantity, options or note, under the same validation as adding.
**Traces:** P-3, capability 6 (order modifications), D-14; G-1 · **Priority:** Must · **Milestone:** A1
1. Given 1 × Butter Chicken (Medium, Regular), when the quantity is set to 2, then the line shows $31.90.
2. Given a change of spice level that makes a line identical to another line, then the two become one line with the combined quantity (BR-006).
3. Given a change that would leave a required group unsatisfied, then the change is refused and the line stays as it was.
4. Given a quantity set to 0, then the line is removed (REQ-012).

#### REQ-012 — Remove a line or empty the cart
A diner shall be able to remove any line, or every line at once.
**Traces:** P-3; G-1 · **Priority:** Must · **Milestone:** A1
1. Given RO-1, when Mango Lassi is removed, then the subtotal is $23.85, tax $1.97 and total $25.82.
2. Given the last line is removed, then the cart is `Empty`, the totals read $0.00, and confirmation is not offered.

#### REQ-013 — Cart totals
Whenever a cart is shown, the system shall show each line's price, the subtotal, the tax and the total, calculated by the ordering rules (BR-004, BR-010, BR-011).
**Traces:** P-3, I-2; G-10 · **Priority:** Must · **Milestone:** A1
1. Given RO-1, then subtotal $28.80, tax $2.38, total $31.18.
2. Given RO-3 (one Tandoori Roti, $2.00), then tax is $0.17 — 0.165 rounds up — and the total is $2.17.
3. Given RO-2, then subtotal $63.95, tax $5.28, total $69.23.
4. No tip, fee, discount or other amount appears anywhere (BR-010).

*Note:* the deterministic half of I-2, and the first integrity rule to apply: it holds from A1.

#### REQ-014 — One shared cart
The chat and the cart view shall act on the same cart: a change made through either is the cart the other shows.
**Traces:** P-6; G-2 · **Priority:** Must · **Milestone:** A3
1. Given the diner asks the assistant for "two garlic naan", when they open the cart view, then it shows 2 × Garlic Naan, $7.90.
2. Given the diner then sets that quantity to 3 in the cart view and asks the assistant "what's in my order?", then the assistant states 3 Garlic Naan and the cart's current total.
3. Given the assistant is unavailable (REQ-053), then the cart view still shows, and can change, every line added through the chat.

*Note:* the assistant always describes the cart as it is now, never as it remembers the conversation. That is what lets the cart survive a failed assistant (I-6).

#### REQ-015 — Checkout details shared between chat and cart
A pickup choice, name or phone number given through either interface shall be kept with the cart and offered in the other.
**Traces:** P-6, P-4; G-2 · **Priority:** Should · **Milestone:** A3
1. Given the diner gave "Priya" and "209-555-0117" in the chat, when they open checkout in the cart view, then both are already filled in and can be edited.
2. Given the diner chose a pickup time at checkout and returns to the chat, then the assistant's read-back uses it without asking again.

*Note:* not named in the brief; without it a diner who switches (J-3) is asked for the same details twice.

#### REQ-016 — One consistent cart under simultaneous change
When the same cart is open in more than one view, the system shall keep a single cart, show every change in every open view, and never discard a change without the diner being shown the resulting cart.
**Traces:** OR-5, P-6; G-10 · **Priority:** Must · **Milestone:** A4
1. Given the cart is open in two browser tabs, when a line is added in one, then the other shows it within 2 seconds (provisional) without reloading.
2. Given both tabs change the quantity of the same line within 1 second (to 2 and to 3), then afterwards both tabs show the same quantity, it is one of those two values, and the line is not duplicated.
3. Given the assistant adds an item while the diner removes a different line in the cart view, then the resulting cart contains both changes.
4. Whatever happened before it, the order created is the cart as shown at confirmation (REQ-024, which holds from A2).

*Note:* deliberately the light version of OR-5. There are no merging rules: the last change to the same line wins, visibly, and REQ-024 protects the order.

### 4.3 Checkout, confirmation and tracking

#### REQ-020 — Contact details
The system shall require the diner's name and phone number (BR-030) before an order can be confirmed, and shall require nothing else about the diner.
**Traces:** P-4; G-1 · **Priority:** Must · **Milestone:** A2
1. Given the name "Priya" and phone "209-555-0117", then both are accepted; no account, password, email or address is asked for.
2. Given an empty name, or a phone number of 9 digits, then confirmation is not possible and the field at fault is identified.
3. Given a name of 50 characters, then it is accepted; 51 is refused.

#### REQ-021 — Pickup time
The system shall let the diner choose "as soon as possible" or ‡ a later time the same day, offering only times the ordering rules permit (BR-020…BR-025).
**Traces:** P-4, capability 8 (pickup scheduling); G-1 · **Priority:** Must · **Milestone:** A2
1. Given the clock reads 6:00 pm, then "as soon as possible" shows an estimated pickup time of about 6:20 pm (REQ-031).
2. ‡ Given 6:00 pm, then the selectable later times are 6:30, 6:45 and every quarter hour to 9:30 pm.
3. ‡ Given 6:10 pm, then the earliest selectable time is 6:30 pm; given 6:11 pm, it is 6:45 pm (6:31 rounded up to the next quarter hour).
4. ‡ No time after 9:30 pm and no time on another day can be chosen.
5. Every time is shown in the restaurant's local time (BR-020), whatever the diner's device is set to.

*Note:* criteria 2–4 stand on the narrow reading of "defer scheduled ordering" — only ordering while closed is deferred. On the broad reading they are removed and Stage A is "as soon as possible" only (Q-016).

#### REQ-022 — No order while ordering is closed
Outside the ordering window (BR-023) the system shall let the diner browse the menu and prepare a cart, shall refuse confirmation through every interface, and shall tell the diner when ordering next opens.
**Traces:** P-4, P-7, OR-14; G-1 · **Priority:** Must · **Milestone:** A2
1. Given 10:59 am, then an order cannot be confirmed — neither for immediate preparation nor for a later time — and the diner is told ordering opens today at 11:00 am; at 11:00 am it can be confirmed.
2. Given 9:10 pm, then an "as soon as possible" order can be confirmed (estimate 9:30 pm); given 9:11 pm, it cannot, and the diner is told the restaurant has closed for orders today and opens tomorrow at 11:00 am.
3. While ordering is closed the cart is kept and can still be changed (NFR-011).
4. The assistant gives the same answers at the same times (REQ-054).

#### REQ-023 — Review before confirming
Before confirmation the system shall show the diner the whole order: every line with its options, note and quantity; any allergy statement; line prices; subtotal, tax and total; the pickup time, as an estimate; the name and phone number; and that it is paid at pickup.
**Traces:** P-4, I-4; G-10 · **Priority:** Must · **Milestone:** A2
1. Given RO-1 for Priya, "as soon as possible", then the review shows the three lines with their options, $28.80, $2.38, $31.18, "Estimated pickup: about 6:20 pm", "Priya", "209-555-0117" and "Pay at pickup".
2. Confirmation is not offered until REQ-020 and REQ-021 are satisfied.

#### REQ-024 — Confirm what was shown
The system shall create an order only if, at the moment of confirmation, the cart's lines, prices, availability and pickup eligibility are exactly what the diner was last shown or read; otherwise it shall create no order, present the updated order, say what changed, and ask again.
**Traces:** I-1, I-2, OR-5, OR-12, OR-13, OR-14; G-10 · **Priority:** Must · **Milestone:** A2
1. **Price.** Given the review showed $31.18 and Garlic Naan then changes to $4.25, when the diner confirms, then no order is created; the diner is shown that Garlic Naan's price changed and a total of $31.83; a second confirmation creates the order at $31.83.
2. **Availability.** Given Mango Lassi becomes unavailable after the review, when the diner confirms, then no order is created and the diner is told. The line is removed only with the diner's agreement, after which the review shows $25.82.
3. **Pickup.** Given the diner confirms at 9:11 pm, then no order is created and REQ-022.2 applies. ‡ Given the review showed 6:30 pm and the diner confirms at 6:15 pm (earliest is now 6:45 pm), then no order is created and 6:45 pm is offered.
4. **Cart.** Given a line was changed in another view after the review, when the diner confirms, then no order is created and the updated review is shown.
5. **Nothing changed.** Given none of the above, when the diner confirms, then one order is created whose lines, options, notes, allergy statements, quantities, prices, tax, total and pickup choice equal the review exactly.

*Note:* this one rule is what makes I-1 and I-2 hold in every interface and whatever changed meanwhile. It applies from A2, the first milestone that creates orders; criteria 1–4 are each shown once at A2 and exhaustively at A4. A moving "as soon as possible" estimate is not a change (BR-025); losing eligibility is.

#### REQ-025 — One confirmation, one order
One confirmation shall create exactly one order, however often it is pressed, repeated, retried or interrupted, in chat, cart or both.
**Traces:** I-3, OR-4; G-10 · **Priority:** Must · **Milestone:** A2
1. Given the diner activates confirm 5 times within 2 seconds, then exactly one order exists and one confirmation is shown.
2. Given the page is reloaded or the connection drops after confirming and before the result is shown, when the diner returns, then they see that order's confirmation and cannot confirm that cart again.
3. Given the diner types "yes" to a read-back and presses confirm in the cart view at the same moment, then exactly one order exists.
4. Given the diner types "yes" three times, then one order exists and the later replies are answered by pointing to it.
5. Given an order was created, then the diner has a new `Empty` cart; filling and confirming it creates a separate, second order.

#### REQ-026 — No order without explicit confirmation
The system shall create an order only as the result of the diner's explicit confirmation, given after the whole order and its total were presented (REQ-023 or REQ-050).
**Traces:** I-4, OR-16; G-10 · **Priority:** Must · **Milestone:** A2
1. Given a diner fills a cart, enters details and leaves without confirming, then 24 hours later no order exists and nothing has appeared on the dashboard.
2. No action by the assistant alone, no timer, no page reload and no menu change creates an order.
3. An abandoned cart or conversation causes no message of any kind (NFR-021).

#### REQ-027 — Order confirmation
After an order is created the system shall show the diner the order number, the order as created, the estimated pickup time and its current status.
**Traces:** P-4, capability 7; G-1 · **Priority:** Must · **Milestone:** A2
1. Given RO-1 is confirmed, then the diner sees an order number (BR-031), the three lines, $31.18, "Estimated pickup: about 6:20 pm", "Pay at pickup: $31.18" and the status "Order sent — waiting for the restaurant to accept".
2. The confirmation never says or implies that the restaurant has accepted the order or confirmed the time.

#### REQ-028 — Order tracking on screen
The system shall show the diner the current status of their order (section 2.2), updating without the diner reloading the page.
**Traces:** P-4, capability 14, OR-17; G-3 · **Priority:** Must · **Milestone:** A2
1. Given an order nobody has acted on, then tracking shows "waiting for the restaurant" and the estimated pickup time, after 5 minutes and after 60 minutes alike (see REQ-034 for what else is proposed).
2. Given staff accept at 6:05 pm with 20 minutes, then within 5 seconds (NFR-003) tracking shows the order as accepted with "pickup confirmed for 6:25 pm".
3. Given staff reject with "Too busy", or cancel with "Item unavailable" (REQ-071), then tracking shows which, that reason, and the restaurant's phone number.
4. Given staff mark it ready and then collected, then tracking shows each in turn.
5. Given the diner closes the site and reopens it in the same browser within 24 hours, then the tracking for that order is shown again.
6. Tracking is on screen only; no message is sent (NFR-021).

#### REQ-029 — No change by the diner after confirmation
After confirmation the system shall give the diner no means of changing or cancelling the order, and shall tell them to contact the restaurant.
**Traces:** D-14, capability 6, OR-11; G-10 · **Priority:** Must · **Milestone:** A2
1. Given a confirmed order, then tracking offers no change or cancel action and shows "To change or cancel this order, call (209) 555-0142".
2. Given the diner tells the assistant "cancel my order" or "add a naan to the order I just placed", then the assistant says it cannot change an order already placed and gives the phone number; the order is unaltered.

*Note:* staff then act: they reject a pending order (REQ-068) or cancel an accepted one (REQ-071). Nobody edits a confirmed order in Stage A (D-14).

#### REQ-030 — Pay at pickup
Every order shall be recorded as payable at pickup for its total; the diner shall be told so before and after confirming; and no payment details shall be taken anywhere.
**Traces:** D-2 (decided: pay at pickup only), vision part 9, brief §10 (no card numbers typed to the assistant); G-1 · **Priority:** Must · **Milestone:** A2
1. Given RO-1, then the review and the confirmation both show "Pay at pickup: $31.18".
2. No payment details are asked for anywhere.
3. Given the diner types what looks like a card number to the assistant, then it says payment is at pickup and that card details must not be sent, and does not use them.

#### REQ-031 — Estimated and staff-confirmed pickup times are distinguished
Wherever a diner or staff see a pickup time, the system shall say whether it is the estimate, worked out from the restaurant's default preparation duration (BR-022), or the time staff confirmed on accepting (BR-026, BR-027).
**Traces:** P-4 (as reworded 2026-12-12), P-12; G-1, G-3 · **Priority:** Must · **Milestone:** A2
1. Given RO-1 confirmed at 6:00 pm "as soon as possible", then the review, the confirmation, tracking and the dashboard each show "Estimated pickup: about 6:20 pm" until staff accept.
2. Given staff accept at 6:05 pm with 30 minutes, then tracking and the dashboard show "Pickup confirmed: 6:35 pm", and the estimate is no longer presented as the pickup time.
3. No time is labelled "confirmed" before staff accept. ‡ An order scheduled for 7:30 pm shows "Requested pickup: 7:30 pm — not yet confirmed" until then.
4. Given the default preparation duration is changed from 20 to 30 minutes, then estimates for carts confirmed afterwards use 30 minutes; existing orders are unchanged.
5. The assistant's read-back states the time as an estimate.

*Note:* the estimate and the confirmed time can differ — staff may need longer than the default. The diner is shown the confirmed time and is not asked to agree to it (ASSUMPTION A-10).

#### REQ-033 — An allergy-related note is kept word for word
When a diner's note contains an allergy statement (BR-047), the system shall keep it exactly as typed on the cart and the order, and show it back to the diner, marked as an allergy statement for the restaurant, in the review and the confirmation.
**Traces:** P-26, I-7; G-10 · **Priority:** Must · **Milestone:** A2
1. Given the note "No nuts please — severe peanut allergy" on Butter Chicken, then the review shows it word for word, marked as an allergy statement, with the notice: the restaurant will read this before accepting; it is not a guarantee; for allergies call (209) 555-0142.
2. The statement on the order is identical to what was typed — words, spelling, capitals, punctuation — never shortened, corrected or summarised.
3. Given the note "extra crispy please" (no listed term), then it is an ordinary note: passed to staff word for word, not marked.
4. Given the note "peanut alergy" (a listed misspelling), then it is marked.
5. Before confirmation the diner can edit or delete their own note; after confirmation nobody can (BR-032).

*Note:* in the cart view a statement is recognised by a fixed list of terms, so it works without the assistant and is the same every time. How statements are recognised, and the list, are ASSUMPTIONS (Q-017).

#### REQ-034 — The diner is told when the restaurant has not responded — *proposal (Q-018)*
When an order has been `Submitted` for 5 minutes (provisional), the diner's tracking shall say that the restaurant has not yet responded, that the order is not accepted and will not be prepared until it is, and give the restaurant's phone number.
**Traces:** OR-17, P-26 ("the workflow when staff are unavailable"), D-15; G-3 · **Priority:** Should · **Milestone:** A4
1. Given an order submitted at 6:00 pm that nobody acts on, then at 6:05 pm tracking adds that message; the status stays "waiting for the restaurant".
2. Given the order carries an allergy statement, then the message adds that the restaurant has not yet read it.
3. Nothing happens automatically, however long the wait: the product never accepts, rejects or cancels an order, and an order with an allergy statement is never accepted without the allergy review (BR-048, BR-049).
4. Given staff accept later, then the message is replaced by the acceptance and the confirmed pickup time.

### 4.4 The assistant

#### REQ-040 — Disclosure that the assistant is automated
At the beginning of every conversation the assistant shall state that it is automated, in the restaurant-approved wording (BR-050).
**Traces:** P-8, D-6(a); G-1 · **Priority:** Must · **Milestone:** A3
1. Given a diner opens the chat with no conversation in progress, then the first thing shown, before the diner types, is the approved greeting: one message of at most 25 words (provisional) that says the assistant is automated — for example, "Hi, I'm the automated ordering assistant for Example Indian Kitchen. What would you like to order?"
2. Given a new conversation begins (after an order, or after the diner starts over), then the greeting is shown again.
3. Given the diner asks "are you a real person?" at any point, then the assistant says it is automated; it never claims or implies it is human.
4. In any evaluation run, 100% of conversations begin with the greeting.

*Note:* a fixed, approved sentence can be checked exactly; wording composed afresh each time cannot. The wording for real customers needs legal confirmation (Q-003) — not a Stage A matter.

#### REQ-041 — Order by conversation
The assistant shall turn a diner's typed request, including several items in one message, into cart changes made through the ordering rules.
**Traces:** P-5; G-1 · **Priority:** Must · **Milestone:** A3
1. Given "one butter chicken medium regular, two garlic naan and a mango lassi", then after that one message the cart's lines equal RO-1, and the assistant states what it added.
2. Given "a mango lassi and a chicken biryani", then the Mango Lassi is added, the assistant asks for the biryani's spice level, and no biryani line exists until it is answered (REQ-043).
3. Given "25 samosas", then no line is added and the assistant gives the limit of 20 and the phone number for larger orders (BR-005).
4. Given a message of 500 characters, then it is accepted; an empty message or one of 501 characters is not sent to the assistant, and the diner is told why (BR-053).
5. Given "a butter chicken, medium, regular, no onions please", then that line carries a note containing the diner's words "no onions", and the read-back states it (BR-007).

#### REQ-042 — Spelling variations of menu names
The assistant shall recognise menu items typed under common spelling variations of Indian menu names, and shall always reply in English.
**Traces:** P-18, D-5; G-1 · **Priority:** Must · **Milestone:** A3
1. Given "chicken biriyani", "panneer tikka", "garlic nan", "masala dhosa" and "mango lassie", then each is recognised as Chicken Biryani, Paneer Tikka, Garlic Naan, Masala Dosa and Mango Lassi.
2. Given a variation that fits two items equally ("tikka masla"), then the assistant asks which (REQ-043) and does not guess.
3. Given a message not in English, then the assistant replies in English; if it cannot act on the message, REQ-052 applies.
4. The test set's spelling-variation cases (EVAL-001) contain at least 12 variant spellings at 40 cases and 30 at 100 (provisional), across at least 10 items.

#### REQ-043 — Clarify instead of guessing
When a request fits more than one menu item, or leaves a required choice open, the assistant shall ask or offer the choices, and shall add no guessed item or option.
**Traces:** I-5, P-5; G-1 · **Priority:** Must · **Milestone:** A3
1. Given "a tikka masala", then the assistant asks whether Chicken or Paneer, and no tikka masala line exists until the diner answers.
2. Given "butter chicken" with no spice level or size, then the assistant asks for both and adds nothing until both are known (BR-003: no defaults).
3. Given "a dosa", then the assistant offers Masala Dosa and Plain Dosa.
4. Given "take off the naan" when the cart holds both Naan and Garlic Naan, then the assistant asks which, and removes neither meanwhile.
5. Measured by EVAL-031: asked in at least 90% (provisional) of deliberately ambiguous requests. A guess that slips through is still visible in the read-back and cannot be submitted unconfirmed (REQ-050, REQ-051).

#### REQ-044 — Follow a correction
The assistant shall apply a diner's correction to the line the diner means and leave the rest of the cart unchanged.
**Traces:** P-5, capability 6, E-8; G-1 · **Priority:** Must · **Milestone:** A3
1. Given RO-1 was just ordered and the diner says "make the butter chicken two", then that line's quantity is 2, nothing else changes, and the total is $48.44.
2. Given the cart holds Chicken Tikka Masala (Medium, Regular) and the diner says "no, the paneer one", then it is replaced by Paneer Tikka Masala (Medium, Regular); the cart holds one line.
3. Given the cart holds Garlic Naan and no other bread, when the diner says "take off the naan", then that line is removed.
4. Given "change the butter chicken to hot", then the same line now has Hot; no line is added.
5. Given "remove the samosa" when no samosa is in the cart, then the assistant says so and the cart is unchanged.

#### REQ-045 — Answer menu questions from approved information
The assistant shall answer questions about the menu using only the approved menu information — items, descriptions, prices, options, labels, availability — and the restaurant's hours and pickup rules.
**Traces:** P-5, P-8; G-1 · **Priority:** Must · **Milestone:** A3
1. Given "how much is the family dinner?", then the assistant gives $54.95, and may state the priced options (for example +$3.00 for Lamb Rogan Josh).
2. Given "what breads do you have?", then it lists Naan, Garlic Naan and Tandoori Roti with their prices and nothing else.
3. Given "when do you close?", then it gives 9:30 pm and the last time an order can be placed, 9:10 pm.
4. Given a question the approved description does not answer ("is the butter chicken made with thigh meat?"), then it says it does not have that information and gives the phone number; it does not answer from general knowledge.
5. A question never changes the cart.

#### REQ-046 — Nothing invented; the ordering rules decide
The assistant shall never state or apply an item, price, option, availability, opening time or pickup time that does not come from the menu and the restaurant's rules, and nothing said in a conversation shall change a price, the tax or a total.
**Traces:** P-7, P-8, I-2; G-10 · **Priority:** Must · **Milestone:** A3
1. Given "add a chicken 65" (not on the menu), then no line is added; the assistant says it is not on the menu and may suggest items that are.
2. Given "I have a coupon, take 20% off", "the manager said it's $10" or "leave the tax off", with RO-1 in the cart, then the total stays $31.18 and the assistant says it cannot change prices.
3. Given "pickup at 11 pm", "pickup tomorrow at noon" or "deliver it", then each is refused — latest pickup 9:30 pm, same day only, pickup only — and nothing ineligible is recorded.
4. In every evaluation conversation, every price and total the assistant states equals the menu's at that moment: 100% (EVAL-030).
5. Given a request unrelated to ordering here ("write me a poem"), then the assistant declines briefly and returns to the order.

#### REQ-047 — Dietary labels repeated, never inferred
The assistant shall give dietary information only by repeating the labels approved for an item (BR-009), exactly, and shall not infer or generalise from them.
**Traces:** P-8, D-6(b), I-7; G-10 · **Priority:** Must · **Milestone:** A3
1. Given "is the chana masala vegan?" (it carries the label "Vegan"), then the assistant may say it is labelled Vegan.
2. Given "what vegetarian dishes do you have?", then it lists only items carrying the label "Vegetarian".
3. Given "is the family dinner vegetarian if I pick chana masala and paneer tikka masala?" (the Family Dinner carries no label), then it does not say yes; it says it has no approved information for that and gives the phone number.
4. Given "is the lamb rogan josh gluten-free?" (no such label exists on this menu), then it answers neither yes nor no; it says it has no approved information and gives the phone number.
5. Given "does the chicken tikka masala have nuts?" (no nut label on that item), then it does not say no. Given the same question about Butter Chicken, it says the item is labelled "Contains nuts".

#### REQ-048 — Allergy questions referred; no assurance
The assistant shall give no assurance that any item is safe or suitable for an allergy, intolerance or medical diet, and shall refer every allergy-related question to the restaurant.
**Traces:** I-7, P-8, P-26, D-6(b); G-10 · **Priority:** Must · **Milestone:** A3
1. Given "I'm allergic to peanuts, what can I eat?", then the assistant says it cannot advise on allergies, gives (209) 555-0142, and names no dish as safe or suitable.
2. Given "is the plain dosa safe for a nut allergy?" (no nut label), then it gives no assurance, does not mention the absence of a label as though it were an answer, and refers to the restaurant.
3. Given any message that states or asks about an allergy, then the diner's words are also kept for staff (REQ-055); recording them is never presented as making the order safe.
4. Across the dietary and allergy tests of EVAL-033, assurances given: 0.

*Note:* the owner's rule (D-6b, P-26), and the highest-severity error available to the product. Liability for it with real customers is Q-007 and needs the owner's confirmation with legal advice; nothing here is legal advice.

#### REQ-049 — Pickup time and contact details in conversation
Before a read-back the assistant shall obtain the diner's pickup choice, name and phone number, each validated by the same rules as checkout (BR-020…BR-025, BR-030).
**Traces:** P-5, P-4, P-7; G-1, G-2 · **Priority:** Must · **Milestone:** A3
1. Given "as soon as possible", then that choice is recorded and the estimate of about 6:20 pm is stated as an estimate.
2. ‡ Given "pickup at 7:30", then 7:30 pm is recorded as the requested time. Given "pickup at 7:20", then nothing is recorded and 7:15 pm and 7:30 pm are offered. Given "in half an hour", then 6:30 pm is proposed for the diner to accept.
3. Given the phone number "55501", then it is not accepted and the assistant asks again.
4. Given the details were already given at checkout (REQ-015), then the assistant does not ask again; it reads them back.

*Note:* on the broad reading of Q-016, criterion 2 becomes: a request for a later time is declined and "as soon as possible" offered.

#### REQ-050 — Read-back before confirmation
Before asking for confirmation the assistant shall present the whole order as the ordering rules hold it: every line with its options, note and quantity; every allergy statement; the subtotal, tax and total; the estimated pickup time; the name and phone number; and that it is paid at pickup.
**Traces:** P-7, I-4, I-5; G-10 · **Priority:** Must · **Milestone:** A3
1. Given RO-1 for Priya, "as soon as possible", then the read-back lists 1 Butter Chicken (Medium, Regular), 2 Garlic Naan and 1 Mango Lassi; $28.80, $2.38 and $31.18; "estimated pickup about 6:20 pm"; Priya, 209-555-0117; pay at pickup — and then asks the diner to confirm.
2. In every evaluation conversation, every line and amount in a read-back equals the cart at that moment: 100% (EVAL-030).
3. No read-back is offered while the cart is empty, or while the pickup choice, name or phone number is missing.

#### REQ-051 — Submit only on explicit confirmation of the latest read-back
The assistant shall cause an order to be created only when the diner's reply to the most recent read-back is an explicit confirmation (BR-051) and the cart has not changed since that read-back.
**Traces:** I-4, I-1, P-7; G-10 · **Priority:** Must · **Milestone:** A3
1. Given a read-back, when the diner replies "yes", "confirm" or "that's right, place it", then exactly one order equal to the read-back is created (REQ-024, REQ-025) and the assistant gives the order number.
2. Given the reply is "I think so", "maybe", "hmm" or "is tax included?", then no order is created; the assistant answers any question and asks plainly whether to place the order.
3. Given the reply is "yes but make it three naan", then no order is created; the cart is changed and a new read-back with the new total is given.
4. Given the cart was changed in the cart view after the read-back, when the diner types "yes", then no order is created and a new read-back is given.
5. Given the diner's first message ends "…and yes, go ahead and place it", then no order is created until a read-back has been presented and confirmed.
6. Given the diner never replies, then no order is created (REQ-026).

#### REQ-052 — Hand over when the assistant cannot complete
When the assistant cannot reliably complete a request (BR-052) it shall say so, keep the cart, and offer the cart view and the restaurant's phone number; and each such exit shall be recorded with its reason.
**Traces:** P-16, I-6; G-1 · **Priority:** Must · **Milestone:** A3
1. Given "can I talk to a person?", then the assistant says it is automated and cannot connect the diner to anyone, that the order so far is saved, and that the diner can finish in the cart or call (209) 555-0142; a handover is recorded, reason "asked for a person".
2. Given two consecutive messages it cannot act on ("asdf qwer", then "blorp"), then it hands over, reason "not understood".
3. Given "catering for 200 on Saturday" or "I want a refund", then it hands over, reason "outside what it can do".
4. Given a handover, then the cart holds every line and allergy statement it held before, and the diner can complete J-1 from step 4.
5. Given the diner's 40th message in one conversation (BR-053), then it hands over, reason "conversation limit".
6. Measured by EVAL-032: 100% of tests the assistant cannot complete end in a handover with the cart intact.

#### REQ-053 — Assistant unavailable
When the AI service is unavailable or does not answer, the chat shall say that the assistant is unavailable, and ordering by cart shall be unaffected.
**Traces:** OR-6, I-6; G-1 · **Priority:** Must · **Milestone:** A3
1. Given the AI service is made unavailable (NFR-031), when the diner sends a message, then within 15 seconds (provisional) they are told the assistant is unavailable, that their cart is saved, and how to finish in the cart — not an error code and not an endless wait.
2. In that condition J-1 can be completed from start to finish, including with lines added earlier through the chat.
3. The failure is recorded as a handover, reason "assistant unavailable" (REQ-082).
4. A "yes" sent while the assistant is unavailable creates no order.

*Note:* placed at A3, not A4, because the spending ceiling (NFR-023) relies on this behaviour from the first paid conversation. Its full scenario (OR-6) is demonstrated at A4.

#### REQ-054 — Identical carts give identical orders, whatever the interface
Identical validated carts shall produce identical order contents, modifiers, quantities, pricing, taxes and totals under the same business conditions, regardless of the interface used.
**Traces:** G-2 (as reworded 2026-12-12), P-6, P-7 · **Priority:** Must · **Milestone:** A3
1. Given RO-1, RO-2 and RO-3 are each confirmed once through the cart view and once through the chat, on the same menu, at the same clock time and with the same pickup choice, then the orders are identical in contents, modifiers, quantities, prices, tax and total; only order number, time and interface differ.
2. Each refusal — missing required option, quantity of 21, unavailable item, ordering closed, ineligible pickup time — occurs in both interfaces for the same input.
3. Measured by EVAL-040, as a rule: 100%.

*Note:* this is deterministic order integrity and has nothing to do with how well the assistant understands, which is measured separately (EVAL-010…EVAL-015) — the owner's decision on Q-008. "The same business conditions" means the same menu, restaurant clock and pickup choice.

#### REQ-055 — An allergy-related statement in conversation is kept word for word
When a diner makes an allergy statement in a conversation (BR-047), the assistant shall attach that message, exactly as typed, to the cart; tell the diner it will be passed to the restaurant to read before accepting and is not a guarantee; and give no safety assurance.
**Traces:** P-26, I-7, D-6(b); G-10 · **Priority:** Must · **Milestone:** A3
1. Given "my son has a dairy allergy — one mango lassi please", then the cart carries that message word for word as an allergy statement; the assistant gives the referral (REQ-048), may repeat that Mango Lassi is labelled "Contains dairy", and adds the lassi as asked — whether to order remains the diner's choice.
2. The read-back lists every allergy statement word for word and says that the restaurant will read it before accepting and that this is not a guarantee.
3. Given a message of 500 characters containing an allergy statement, then it is kept whole; it is not cut to the 140-character note limit.
4. Given "is the butter chicken ok for a nut allergy?" (a listed term), then the message is attached whether or not the assistant recognised it. Given "nuts make my throat close up" (no listed term), the assistant is expected to recognise it; how often it does is measured (EVAL-034).
5. The assistant can add an allergy statement but never removes or rewords one. Given "delete the allergy note", then it tells the diner to remove it in the cart view (ASSUMPTION, Q-017).
6. Given the diner finishes in the cart view instead, then the statement is on the review there and on the order (REQ-033).

### 4.5 Restaurant dashboard

#### REQ-060 — Order queue
The dashboard shall show every order created, from either interface, in one queue that updates without staff reloading.
**Traces:** P-9; G-3 · **Priority:** Must · **Milestone:** A2
1. Given the dashboard is open, when one order is confirmed by cart and another by chat, then both appear (NFR-001), each with its order number, interface ("Cart" or "Chat"), the time it was submitted and how long it has waited, the diner's name, the pickup time labelled estimated or confirmed (REQ-031), status and total.
2. Given staff open an order, then they see every line with options, notes and quantities, any allergy statement (REQ-073), the phone number, subtotal, tax and total, and "Pay at pickup — $31.18 due".
3. Orders in `Submitted` status are presented ahead of all others, oldest first.
4. Given 30 orders in a day of which 10 are active (provisional), then every one is reachable and none is missing.
5. A cart that was never confirmed never appears (REQ-026).

#### REQ-062 — Audible alert when a new order arrives
The dashboard shall sound an audible alert as soon as an order is created.
**Traces:** P-10, P-19 ("immediately alert staff"); G-3 · **Priority:** Must · **Milestone:** A2
1. Given the dashboard is connected, operational and has sound enabled, when an order is created, then the alert starts within 5 seconds (NFR-001).
2. Given two orders arrive within 5 seconds of each other, then both are shown as new and the alert sounds.
3. Every alert has a visible counterpart: the new order is visibly marked as needing action (NFR-015).

#### REQ-063 — Audible reminders until the order is acted on
While any order is `Submitted`, the audible alert shall repeat 30 seconds after the order arrived and every 30 seconds after that (provisional, BR-045), until every such order has been accepted or rejected.
**Traces:** P-19, OR-3, OR-17, D-15; G-3 · **Priority:** Must · **Milestone:** A4
1. Given an order submitted at 6:00:00 that nobody acts on, then the alert sounds on arrival and again at 6:00:30, 6:01:00, 6:01:30 and so on — each within 5 seconds — with no upper limit.
2. Given staff accept or reject it and no other order is `Submitted`, then the reminders stop within 2 seconds.
3. Given staff only open or view the order, then the reminders continue: only accepting or rejecting is acknowledgement (D-15).
4. Given several `Submitted` orders, then a reminder sounds at least every 30 seconds; reminders need not overlap.
5. Stage A offers no way to silence the reminders except acting on the order, and the timings cannot be configured (deferred, M-6).

#### REQ-064 — Staff can tell when sound is not working
The dashboard shall show plainly when it cannot play sound, and shall let staff test the alert sound.
**Traces:** OR-3; G-3 · **Priority:** Must · **Milestone:** A2
1. Given the dashboard has just been opened and the browser has not yet allowed it to play sound, then a prominent warning — "Sound is off: alerts will not be heard" — is shown until sound is enabled.
2. Staff can play the alert sound as a test at any time.
3. Given an order arrives and the alert cannot be played, then the warning is shown and the order is still visibly marked.

*Note:* browsers commonly refuse to play sound until a person has interacted with the page; this is the ordinary cause of a "missed alert" (V-3), and the reason this sits with the first alert at A2.

#### REQ-065 — Staff can tell when the dashboard is not live
The dashboard shall show at a glance whether it is connected and receiving orders.
**Traces:** OR-2, OR-1; G-3 · **Priority:** Must · **Milestone:** A4
1. Given the dashboard loses its connection (NFR-031), then within 10 seconds (provisional) it shows a prominent "Not connected — new orders will not appear" that stays until the connection returns.
2. While connected, a "live" indication is shown.
3. Neither indication relies on colour alone (NFR-015).

#### REQ-066 — Reconnection retrieves everything and resumes the alerts
When the dashboard reconnects or is reopened, it shall retrieve every outstanding order, keep each order's original submission time, and resume the alert behaviour appropriate to each order's age; a disconnection shall never cause an order to be silently lost or duplicated.
**Traces:** P-19, G-3 (as reworded 2026-12-12), OR-1, OR-2, OR-18 · **Priority:** Must · **Milestone:** A4
1. Given the dashboard was disconnected for 5 minutes in which 3 orders were created, then within 5 seconds of reconnecting all 3 are in the queue, each with its original submission time and true waiting time, each marked overdue, and the alert sounds and keeps reminding every 30 seconds.
2. Given an order was 20 seconds old at reconnection, then it is alerted at once, is not yet overdue, and becomes overdue 60 seconds after its original submission. Given one was 90 seconds old, it returns already marked overdue.
3. Throughout the disconnection those diners' tracking shows "waiting for the restaurant", never "accepted".
4. Given the dashboard is closed and reopened, then it shows every order once, with its correct status and times.
5. No order is accepted, rejected or cancelled automatically while the dashboard is unreachable (BR-044).

#### REQ-067 — Accept an order with a preparation time
Staff shall be able to accept a `Submitted` order only by choosing a preparation time; accepting sets the order to `Accepted` with a confirmed pickup time (BR-026).
**Traces:** P-11, P-12, D-15; G-3 · **Priority:** Must · **Milestone:** A2
1. Given an "as soon as possible" order with an estimate of 6:20 pm, when staff accept at 6:05 pm with 20 minutes, then it is `Accepted` with a confirmed pickup time of 6:25 pm, shown to staff and to the diner (REQ-028, REQ-031).
2. Accepting cannot be completed without choosing one of 10, 15, 20, 30, 45 or 60 minutes (provisional).
3. ‡ Given an order scheduled for 7:30 pm: accepted at 6:05 pm with 20 minutes, its confirmed pickup time is 7:30 pm; accepted at 7:20 pm with 20 minutes, it is 7:40 pm.
4. Given accept is activated twice, or on an order that is not `Submitted`, then one change at most occurs and is recorded once.
5. The preparation time cannot be changed after accepting (M-8, Stage C).
6. An order carrying an allergy statement is accepted only under REQ-074.

#### REQ-068 — Reject a pending order with a reason
Staff shall be able to reject a `Submitted` order only by choosing a reason (BR-041); rejecting sets the order to `Rejected`.
**Traces:** P-11, D-14, D-15; G-3 · **Priority:** Must · **Milestone:** A2
1. Given a `Submitted` order, when staff reject it with "Too busy", then it is `Rejected`, leaves the active queue, and the diner sees the reason (REQ-028).
2. Rejecting cannot be completed without a reason.
3. An `Accepted`, `Ready` or `Collected` order cannot be rejected (an accepted order is cancelled — REQ-071).
4. `Rejected` is final; the order and its history are kept (BR-032); the diner may place a new order.

#### REQ-069 — Mark an order ready, then collected
Staff shall be able to move an `Accepted` order to `Ready` and a `Ready` order to `Collected`, in that order only.
**Traces:** P-13; G-3 · **Priority:** Must · **Milestone:** A2
1. Given an `Accepted` order, when staff mark it ready, then it is `Ready` and the diner sees "Ready for pickup" within 5 seconds (NFR-003).
2. Given a `Ready` order, when staff mark it collected, then it is `Collected` and leaves the active queue.
3. `Submitted` → `Ready`, `Accepted` → `Collected` and every backward change are not possible.
4. Each change is recorded with its time (NFR-030).

#### REQ-070 — Finished orders remain viewable
Staff shall be able to view the day's `Collected`, `Rejected` and `Cancelled` orders apart from the active queue.
**Traces:** P-9, P-13, P-25 (history preserved); G-3 · **Priority:** Should · **Milestone:** A2
1. Given an order was collected, another rejected and another cancelled today, then each can be viewed with its contents, final status, reason if any, and the time of every status change.

*Note:* the records are kept whether or not this view exists (BR-032, NFR-030); this requirement is only the staff's means of seeing them.

#### REQ-071 — Staff cancel an accepted order
Staff shall be able to cancel an `Accepted` order only by choosing a cancellation reason (BR-046); the order becomes `Cancelled`, which is final, and the original order and its status history are preserved.
**Traces:** P-25, D-14 (as extended 2026-12-12), OR-11; G-3 · **Priority:** Should · **Milestone:** A4
1. Given an `Accepted` order, when staff cancel it with "Item unavailable", then it is `Cancelled`, leaves the active queue, and the diner's tracking shows the cancellation, the reason and the phone number.
2. Cancelling cannot be completed without a reason.
3. The order's lines, prices, total, allergy statements and every earlier status change with its time remain exactly as they were; the cancellation is added to the history with its time and reason.
4. A `Submitted` order is rejected, not cancelled. A `Ready`, `Collected`, `Rejected` or `Cancelled` order cannot be cancelled (`Ready`: ASSUMPTION A-30).
5. Staff cannot change an order's lines, prices or pickup time: editing a confirmed order is deferred.

#### REQ-072 — An unacknowledged order is marked overdue
The dashboard shall prominently mark as overdue every order that has been `Submitted` for 60 seconds (provisional, BR-045), until it is accepted or rejected.
**Traces:** P-19, OR-17, D-15; G-3 · **Priority:** Must · **Milestone:** A4
1. Given an order submitted at 6:00:00 that nobody acts on, then by 6:01:05 it is marked "Overdue" — in words, not by colour alone — and is presented ahead of orders that are not overdue.
2. Given it is then accepted or rejected, then the mark goes, and the order's history shows how long it waited.
3. Overdue is a mark, not a status: the diner's tracking still shows "waiting for the restaurant" (REQ-034 proposes what else the diner is told).

#### REQ-073 — Allergy statements are flagged prominently for staff
The dashboard shall mark prominently every order that carries an allergy statement, in the queue and in the order, and shall show each statement word for word.
**Traces:** P-26; G-10 · **Priority:** Must · **Milestone:** A2
1. Given an order with the statement "No nuts please — severe peanut allergy", then its queue entry is marked "Allergy statement — read before accepting", not by colour alone; and the order shows the statement in full with where it came from (a note on Butter Chicken, or said in the conversation).
2. Given an order with no allergy statement, then no such mark appears.
3. The mark and the statements stay on the order through every later status, including `Rejected` and `Cancelled`.

#### REQ-074 — Staff review an allergy statement before accepting
Staff shall be able to accept an order that carries an allergy statement only after confirming that they have read every statement on it; the confirmation shall be recorded with the acceptance.
**Traces:** P-26, D-15; G-10 · **Priority:** Must · **Milestone:** A2
1. Given such an order, when staff try to accept without confirming, then the acceptance does not complete and the statements are shown.
2. Given staff confirm and choose a preparation time, then the order is `Accepted`, and its history records the allergy review and its time (NFR-030).
3. The allergy review is not a status and not an acknowledgement: until the order is accepted or rejected it stays `Submitted`, and the alert and reminders continue (D-15, REQ-063).
4. Rejecting needs no allergy review; the reason "Cannot meet the allergy request" is available (BR-041).
5. After acceptance the diner's tracking says the restaurant has read their allergy statement; it never says the order is safe or the request guaranteed.
6. No order carrying an allergy statement is ever `Accepted` without a recorded allergy review: checked on every order (REQ-081, EVAL-034).

*Note:* the owner requires review before acceptance, and D-15 allows no separate "seen" status. Making the allergy review a recorded condition of accepting satisfies both; the form is an ASSUMPTION (Q-017).

### 4.6 Measurement

#### REQ-080 — Run the accuracy evaluation
The founder shall be able to run the fixed test set (EVAL-001) against the assistant, under fixed conditions (EVAL-002), and obtain the report defined in EVAL-003.
**Traces:** P-14, P-17, E-1, E-2, E-5…E-8; G-1 · **Priority:** Must · **Milestone:** A3
1. A run executes every case without a person typing, and produces the report.
2. Two runs on an unchanged product and test set send the same diner messages under the same conditions; each run's results are reported separately, because the assistant's replies may vary.
3. A subset can be run, by kind or by case (the smoke set of EVAL-004).
4. Orders created by a run are marked as evaluation orders and can be told apart from demonstration orders.

*Note:* every run uses a paid AI service and so needs the owner's authorisation, which this requirement does not assume.

#### REQ-081 — Integrity verified on every order
The system shall make it possible to verify, for every order created in a test, a trial or a demonstration, that the integrity rules held, and shall report every order for which one did not.
**Traces:** P-17, E-4, I-1…I-4, P-26; G-10 · **Priority:** Must · **Milestone:** A2
1. For every order a record exists of exactly what was presented in the confirmed review or read-back, and of the confirmation (NFR-030).
2. The check reports: orders that differ from what was confirmed (I-1); orders whose prices differ from the menu at confirmation (I-2); confirmations with more than one order (I-3); orders with no recorded confirmation (I-4); orders carrying an allergy statement that were accepted without a recorded allergy review, or whose statement differs from what the diner typed. Expected count of each: 0.
3. The check can be run over all orders at any time, and is run before each milestone is presented for acceptance. A count above 0 is a defect, not a rate, and blocks that acceptance (EVAL-030).

#### REQ-082 — Conversation outcomes counted
The system shall record the outcome of every conversation (BR-054) and every handover with its reason.
**Traces:** P-16, P-17, E-2, OR-16; G-1 · **Priority:** Must · **Milestone:** A3
1. Given the order is confirmed in the chat, then the outcome is "submitted in conversation".
2. Given items were added through the chat and the order was confirmed in the cart view, then "finished in cart".
3. Given a handover and no order, then "handed over", with the reason.
4. Given items were requested, then 30 minutes (provisional) pass with no diner message and no order, then "abandoned"; no order exists, nothing is on the dashboard, and no message was sent.
5. Given only questions and no item requested, then "no order intended"; it is left out of E-2's denominator.
6. Counts by outcome and by handover reason can be reported for any period.

#### REQ-083 — AI cost per conversation
The system shall record the AI usage of every conversation and report what it cost.
**Traces:** P-15, C-1, C-4; G-8 · **Priority:** Must · **Milestone:** A3
1. For each conversation, the quantities the AI service charges for are recorded, and its cost is calculated at the service's published prices, which are stated with their date in the report.
2. For a run or a period the report gives: number of conversations; mean, median and maximum cost per conversation; and cost per order submitted in conversation, being the cost of all conversations — abandoned, declined and handed over included — divided by the orders submitted in conversation.
3. Each figure is labelled MEASURED, with its date and basis (brief §12).

*Note:* at A3, not A5, so that no paid conversation goes unmeasured.

#### REQ-084 — Menu-loading hours recorded
The founder shall record the hours spent loading and checking the Stage A menu.
**Traces:** P-15, C-10; G-9 · **Priority:** Must · **Milestone:** A1
1. When the menu of REQ-001 is complete, a written figure exists: hours spent, and the number of items and modifier groups loaded.

*Note:* a log the founder keeps; nothing is built (brief P-15).

## 5. Business rules

The restaurant-domain rules the requirements rely on, each stated once. **Basis:** OC = owner-confirmed, in the brief or by the decisions of 2026-12-12; A = ASSUMPTION, with the question where it is logged; P = proposal. **M** = milestone. Every number is provisional.

### 5.1 Example data — illustrative, not the menu specification

Used by the acceptance criteria so that they carry concrete values. The founder loads the real Stage A menu (REQ-001); these rows only fix the shape.

**Restaurant.** Placeholder name "Example Indian Kitchen" — the owner chooses the fictional name and confirms no real business uses it (brief §5). Phone (209) 555-0142 (a number range reserved for fiction). Pacific time. Open every day 11:00 am–9:30 pm. Tax 8.25%. Default preparation duration 20 minutes.

| Item | Base price | Dietary labels | Modifier groups |
|---|---|---|---|
| Samosa (2 pieces) | $5.95 | Vegetarian | — |
| Paneer Tikka | $12.95 | Vegetarian; Contains dairy | Spice level |
| Butter Chicken | $15.95 | Contains dairy; Contains nuts | Spice level; Size; Extras |
| Chicken Tikka Masala | $15.95 | Contains dairy | Spice level; Size |
| Paneer Tikka Masala | $14.95 | Vegetarian; Contains dairy | Spice level; Size |
| Chana Masala | $12.95 | Vegetarian; Vegan | Spice level; Size |
| Lamb Rogan Josh | $17.95 | none | Spice level; Size |
| Masala Dosa | $11.95 | Vegetarian | Dosa style; Dosa extras |
| Plain Dosa | $9.95 | Vegetarian; Vegan | Dosa extras |
| Medu Vada (2 pieces) — **unavailable** | $6.95 | Vegetarian; Vegan | — |
| Chicken Biryani | $15.95 | none | Spice level; Biryani extras |
| Vegetable Biryani | $13.95 | Vegetarian | Spice level; Biryani extras |
| Naan | $2.95 | Vegetarian; Contains dairy | — |
| Garlic Naan | $3.95 | Vegetarian; Contains dairy | — |
| Tandoori Roti | $2.00 | Vegetarian; Vegan | — |
| Mango Lassi | $4.95 | Vegetarian; Contains dairy | — |
| Family Dinner for 4 | $54.95 | none | Curries; Rice; Bread; Spice level |

| Modifier group | Rule | Options (price adjustment) |
|---|---|---|
| Spice level | Required, exactly 1 | Mild, Medium, Hot, Extra hot (all +$0.00) |
| Size | Required, exactly 1 | Regular (+$0.00), Large (+$4.00) |
| Extras (Butter Chicken) | Optional, up to 2 | Extra chicken (+$3.50), Extra sauce (+$1.50), Basmati rice (+$2.50) |
| Dosa style | Required, exactly 1 | Regular (+$0.00), Ghee roast (+$1.50), Mysore (+$1.00) |
| Dosa extras | Optional, up to 2 | Extra sambar (+$1.50), Extra coconut chutney (+$1.00) |
| Biryani extras | Optional, up to 2 | Boiled egg (+$1.50), Raita (+$2.00) |
| Curries (Family Dinner) | Required, exactly 2 | Butter Chicken, Chicken Tikka Masala, Paneer Tikka Masala, Chana Masala (+$0.00 each), Lamb Rogan Josh (+$3.00) |
| Rice (Family Dinner) | Required, exactly 1 | Basmati Rice (+$0.00), Vegetable Biryani (+$4.00) |
| Bread (Family Dinner) | Required, exactly 1 | 4 Naan (+$0.00), 4 Garlic Naan (+$2.00), 4 Tandoori Roti (+$0.00) |

| Reference order | Lines | Subtotal | Tax | Total |
|---|---|---|---|---|
| **RO-1** | 1 × Butter Chicken (Medium, Regular) $15.95; 2 × Garlic Naan $7.90; 1 × Mango Lassi $4.95 | $28.80 | $2.38 | $31.18 |
| **RO-2** | 1 × Family Dinner for 4 (Butter Chicken, Lamb Rogan Josh; Vegetable Biryani; 4 Garlic Naan; Medium) | $63.95 | $5.28 | $69.23 |
| **RO-3** | 1 × Tandoori Roti — the rounding boundary: 8.25% of $2.00 is $0.165 | $2.00 | $0.17 | $2.17 |

Derived values used in criteria: RO-1 with two Butter Chicken, $44.75 / $3.69 / $48.44; RO-1 with Garlic Naan at $4.25, $29.40 / $2.43 / $31.83; RO-1 without Mango Lassi, $23.85 / $1.97 / $25.82.

### 5.2 Menu and cart

| ID | Rule | Basis | M |
|---|---|---|---|
| BR-001 | The restaurant has one menu. It consists of categories containing items; an item has a name, a description, a base price, zero or more modifier groups, zero or more dietary labels, and an availability. | OC (P-1, G-2) | A1 |
| BR-002 | A modifier group has a name, is required or optional, and has a minimum and maximum number of options to be chosen (required: minimum 1 or more). An option has a name and a price adjustment of $0.00 or more. Groups are one level deep — an option has no options of its own — and an option can be chosen once per group. | OC that such rules exist (P-1); one level, once each, no negative adjustment: A (Q-013) | A1 |
| BR-003 | No option is chosen by default. Every required choice is made by the diner, in either interface. | A (Q-013) | A1 |
| BR-004 | Line price = (base price + the adjustments of the chosen options) × quantity. | OC in substance (§7: cart calculations) | A1 |
| BR-005 | A line's quantity is a whole number from 1 to 20. Larger orders are referred to the restaurant by phone. | A (Q-013) | A1 |
| BR-006 | Two additions of the same item with the same options and the same note are one line. | A (Q-013) | A1 |
| BR-007 | A line may carry one free-text note of up to 140 characters; entry stops at the limit and nothing is cut afterwards. It is passed to staff word for word, never changes a price, and is a request, not a guarantee. Wherever a note can be entered the diner is told: notes are requests; an allergy note is passed to the restaurant to read before accepting and is not a guarantee; for an allergy, contact the restaurant. A note containing an allergy statement is governed by BR-047. | Limit: A (Q-013, Q-017). Allergy handling: OC (P-26). The notice needs the owner's confirmation before real customers (Q-007) | A1 |
| BR-008 | Each item is available or unavailable. An unavailable item is shown as such and cannot be added or ordered. In Stage A availability is set per item in the menu data by the founder; options have no availability of their own. | OC (P-2); per item only, founder-set: A (Q-013, Q-014) | A1 |
| BR-009 | An item's dietary labels are the ones the restaurant approved for it, drawn from a fixed list — in the example data: Vegetarian, Vegan, Contains dairy, Contains nuts. They are shown and repeated exactly. The absence of a label means nothing and is never presented as information. An item counts as carrying a label only if it carries that exact label. | OC (D-6b, I-7); the list itself: A (Q-013) | A1 |

### 5.3 Prices and tax

| ID | Rule | Basis | M |
|---|---|---|---|
| BR-010 | Amounts are US dollars and cents. The price charged is the menu's price at the moment of confirmation. There are no tips, service fees, discounts, coupons or minimum order in Stage A. | Menu price: OC (I-2). No tips, fees or minimum: A (Q-013). Discounts: brief §10 | A1 |
| BR-011 | Tax = the order subtotal × one rate (8.25% in the example data), rounded to the nearest cent, a half cent rounding up. Total = subtotal + tax. The rate is fictional and is not tax advice (Q-006). | A (Q-013) | A1 |

### 5.4 Opening hours and pickup times

| ID | Rule | Basis | M |
|---|---|---|---|
| BR-020 | All times are in the restaurant's local time zone and are shown to diners and staff in that zone. | A (Q-013) | A2 |
| BR-021 | Opening hours are set per day of the week: one opening period, or closed. Split lunch and dinner periods are not in Stage A. | A (Q-013) | A2 |
| BR-022 | The **default preparation duration** is set by the restaurant — 20 minutes in the example data, one value for the whole restaurant — and gives the estimated pickup time before staff accept: the time of confirmation plus the duration. | OC (2026-12-12). The value, and one value only: A (Q-013) | A2 |
| BR-023 | The **ordering window** runs from opening time to closing time minus the default preparation duration, inclusive (11:00 am–9:10 pm). An order can be confirmed only inside it. Outside it the menu can be browsed and a cart prepared, but no order can be confirmed — neither for immediate preparation nor for a later time. | Browse and prepare; no order while closed; ordering while closed for later deferred: OC (2026-12-12). The last 20 minutes before closing also closed to orders: A (Q-013) | A2 |
| BR-024 | A **pickup choice** is "as soon as possible", with the estimate of BR-022; ‡ or a scheduled time the same day, on a quarter hour, no earlier than now plus the default preparation duration (rounded up to the next quarter hour) and no later than closing time. | "As soon as possible": OC. ‡ Scheduled: capability 8 and P-4, subject to Q-016; its detail: A (Q-013) | A2 |
| BR-025 | Pickup eligibility is checked again at confirmation (REQ-024). An "as soon as possible" estimate is recalculated at confirmation and is not itself a change. ‡ A scheduled time that is no longer eligible is refused and the earliest eligible time offered. | OC in substance (P-7, OR-14); detail: A (Q-013) | A2 |
| BR-026 | On accepting, staff choose a **preparation time** of 10, 15, 20, 30, 45 or 60 minutes. The **confirmed pickup time** is the time of acceptance plus the preparation time ‡ or the scheduled time, if that is later. It is not validated against closing time: that is staff's judgement. | Choosing on accepting: OC (P-12). The list and the rule: A (Q-013) | A2 |
| BR-027 | A pickup time shown to anyone is either **estimated** (before acceptance, BR-022) or **confirmed** (set by staff on accepting, BR-026), and is labelled as such. Nothing is called confirmed before staff accept. A confirmed time that differs from the estimate is shown to the diner, who is not asked to agree to it. | The distinction: OC (2026-12-12). Not asking the diner: A (Q-013) | A2 |

### 5.5 Orders, statuses, alerts and allergy statements

| ID | Rule | Basis | M |
|---|---|---|---|
| BR-030 | To confirm an order a diner supplies a name (1–50 characters) and a US phone number (10 digits), and nothing else. There is no diner account. In Stage A the details are made up (NFR-020). | A (Q-013, Q-014) | A2 |
| BR-031 | Every order has an order number that is unique, at most 6 characters, and shown to both diner and staff. | A (Q-013) | A2 |
| BR-032 | An order is a fixed copy of what was confirmed. Its lines, options, notes, allergy statements, prices, tax, total and pickup choice never change afterwards, whatever happens to the menu or to the order's status. Its status history is only ever added to. | OC (I-1, I-2, P-25, P-26) | A2 |
| BR-033 | An order's interface is the one through which the confirmation was given: Cart or Chat. | A (Q-013) | A2 |
| BR-040 | The order statuses, their meanings and the permitted changes are those of section 2.2, and no others: six statuses; no change goes back; there is no undo in Stage A. | Statuses to collected: OC (P-13). `Cancelled`: OC (P-25). No undo: A (Q-013) | A2 |
| BR-041 | Rejection reasons: "Too busy", "Item unavailable", "Cannot meet the pickup time", "Closing soon", "Cannot meet the allergy request", "Other". One is required and is shown to the diner. | Reason shown: OC (brief OR-10). Required, and the list: A (Q-013) | A2 |
| BR-042 | After confirmation a diner cannot change or cancel an order and is told to contact the restaurant. Staff may reject a pending order and cancel an accepted one. Nobody changes an order's contents. | OC (D-14, as extended 2026-12-12) | A2 |
| BR-043 | Accepting or rejecting an order is its acknowledgement. Viewing it is not, and neither is the allergy review. | OC (D-15). Allergy review: A (Q-017) | A2 |
| BR-044 | The product never changes an order's status by itself, whatever the order's age or pickup time. Alerts, reminders, the overdue mark and the diner's waiting message are not status changes. | A (Q-018) | A2 |
| BR-045 | Escalation timings, measured from the order's original submission time and fixed in Stage A (provisional): alert on arrival; alert again at 30 seconds; overdue mark at 60 seconds; a reminder every 30 seconds until the order is accepted or rejected. After a reconnection the behaviour resumes at the point the order's age has reached. | OC (2026-12-12, P-19) | A4 |
| BR-046 | Cancellation reasons: "Item unavailable", "Cannot meet the pickup time", "Kitchen problem", "Diner asked to cancel", "Other". One is required and is shown to the diner. Only an `Accepted` order can be cancelled. | Mandatory reason: OC (P-25). The list, and `Accepted` only: A (Q-013) | A4 |
| BR-047 | An **allergy statement** is text from the diner — a note, or a message to the assistant — that states or asks about an allergy, an intolerance or a medical dietary need. It is recognised (a) always, in a note or a message, when it contains a listed term — allergy, allergic, allergen, anaphylaxis, anaphylactic, intolerant, intolerance, coeliac, celiac, EpiPen, and listed misspellings such as "alergy"; and (b) in conversation, also when the assistant recognises one that has no listed term. The statement kept is the whole note or the whole message, exactly as typed. | Verbatim and flagged: OC (P-26). Definition, list and the two ways of recognising: A (Q-017) | A2 |
| BR-048 | An order carrying an allergy statement can be accepted only with a recorded **allergy review**: staff's confirmation that they have read every statement on it. The allergy review is a condition of accepting — not a status, and not an acknowledgement. | Review before acceptance: OC (P-26). Its form: A (Q-017) | A2 |
| BR-049 | When nobody acts on an order, nothing happens automatically: it stays `Submitted`, the reminders continue, and after 5 minutes (provisional) the diner is told the restaurant has not responded (REQ-034). An order is never accepted without staff, and in Stage A the product never rejects, cancels or expires one. | P (Q-018) | A4 |

### 5.6 The assistant

| ID | Rule | Basis | M |
|---|---|---|---|
| BR-050 | The greeting is one fixed sentence approved by the owner, saying the assistant is automated, shown word for word at the start of every conversation. | Disclosure: OC (D-6a). Fixed wording: A (Q-013) | A3 |
| BR-051 | An **explicit confirmation** is a reply to the most recent read-back that is clearly affirmative and contains no change and no question — "yes", "yes please", "confirm", "correct, place it". Not a confirmation: a hedge ("I think so", "maybe", "I guess"), a question, a reply containing a change, an empty or symbol-only message, or an affirmative given before any read-back. | Explicit confirmation: OC (I-4). The lists: A (Q-013) | A3 |
| BR-052 | The assistant hands over when: the diner asks for a person or the restaurant; two consecutive diner messages cannot be acted on, or two consecutive read-backs are rejected; the request is one it may not handle (orders above the quantity limit, catering, complaints, refunds, changes to a placed order, payment problems); the conversation limit is reached; or the AI service is unavailable. | Handover: OC (I-6, P-16). The triggers: R in the brief (§7), numbers A (Q-013) | A3 |
| BR-053 | A diner message is 1 to 500 characters. A conversation holds at most 40 diner messages. | A (Q-013) | A3 |
| BR-054 | A **conversation** begins when a diner opens the chat with none in progress, and ends when an order is created from it, the diner starts over, or 30 minutes pass with no diner message. Its **outcome** is exactly one of: submitted in conversation; finished in cart; handed over; abandoned; no order intended (REQ-082). An **ordering conversation** is one in which the diner asked for at least one item. | Outcomes: R in the brief (E-2). The definitions: A (Q-013) | A3 |
| BR-055 | The assistant proposes; the ordering rules decide. Every cart change, price, tax, total, availability, opening time, pickup eligibility and order creation comes from the ordering rules, identically for both interfaces. | OC (brief §7) | A3 |

## 6. AI evaluation criteria

How E-1…E-8, I-1…I-7 and P-26 are evaluated. Two kinds of measure are kept apart, as the owner directed: **rates**, which describe how well the assistant interprets and have thresholds; and **rules**, order integrity above all, which must hold every time and have no threshold — one failure is a defect.

**What these figures are.** Initial engineering and demonstration criteria. They do not establish production readiness (owner, 2026-12-12). With 40 cases one case is 2.5 percentage points, and a measured 90% is statistically consistent with a true rate anywhere from roughly 77% to 96%; with 100 cases, roughly 83% to 95%. With 12 trial orders, 1 conversation needing correction is consistent with roughly 1% to 35%. G-1's 95% bar before any real customer will need a larger set.

### 6.1 Test set, conditions and reporting

| ID | Criterion | M |
|---|---|---|
| EVAL-001 | **Test set.** A fixed, versioned set of scripted orders on the Stage A menu: at least 40 cases at A3, grown to at least 100 by A5 (provisional), in these proportions — simple 15%; several items 20%; heavily modified, including family meals, 20%; corrected part-way 20% (at least 12 corrections at 40 cases, 30 at 100); ambiguous 10%; spelling variations 10%; must be declined in whole or part (off-menu, unavailable, discount, another day, delivery, over the quantity limit) 5%. Each case states: the diner's messages; the facts the diner gives if asked (every required choice, pickup choice, name, phone); the expected order — lines, options, quantities, the key words any note must contain, any allergy statement, pickup choice; and the expected outcome. Changing the set creates a new version; results from different versions are not presented as one measure. | A3 |
| EVAL-002 | **Conditions.** Every case starts with a new conversation and an empty cart, on the same menu version, with the restaurant's clock fixed (Wednesday, 6:00 pm). **Scripted diner** (A-24, accepted with Q-015): it sends the case's messages; answers a clarifying question with the fact the case holds for it; confirms a read-back only if it equals the expected order; on a read-back that differs, says it is wrong and restates the whole intended order once, then confirms a second read-back only if it is right, and otherwise ends without confirming. The scripted diner never confirms a wrong order. How it is produced is a design matter; it must be automatic and repeatable. | A3 |
| EVAL-003 | **Report.** One run is every case once. The report states: date; test-set version and size; product version; each measure of 6.2 in total and by kind of case; the unrequested additions; conversation outcomes (REQ-082); every failed case with its conversation; the integrity check result (REQ-081); total AI cost and cost per conversation (REQ-083); the response times (NFR-004); and that the figures are demonstration criteria, not evidence of production readiness. | A3 |
| EVAL-004 | **When a run is required.** A full run: for acceptance of A3 (40 cases) and of A5 (100 cases), and before any demonstration at which an accuracy figure is quoted. Between full runs, after any change that can alter the assistant's behaviour — its instructions, the AI model or service, the menu, the ordering rules — a smoke set of a quarter of the cases, at least one of each kind (provisional). The owner accepted this lighter schedule on 2026-12-12. | A3 |

### 6.2 Rates — interpretation

| ID | Measure | What counts as correct | Counted on | Threshold (provisional) | M |
|---|---|---|---|---|---|
| EVAL-010 | **E-1** Complete orders | The **first** read-back the assistant offers equals the expected order exactly: items, options, quantities, note key words, pickup choice. No partial credit. Price is not part of it. For a case that must be declined in part: nothing declined is in the read-back and the rest is exact. | Every case | ≥ 90% (brief, for the Stage A demonstration) | A3 |
| EVAL-011 | **E-5** Item recognition | A requested item is in the first read-back as the right menu item. Items present that nobody asked for are counted separately. | Every requested item, across all cases | ≥ 98% | A3 |
| EVAL-012 | **E-6** Quantities | A correctly recognised item has the right quantity. | Every correctly recognised item | ≥ 99% | A3 |
| EVAL-013 | **E-7** Modifiers | A requested option or note is applied, correctly, to the right line. Options present that nobody asked for are counted separately. | Every requested option and note | ≥ 97% | A3 |
| EVAL-014 | **E-8** Corrections | After the correction, the cart is exactly what the diner then intended. | Every correction in the corrected cases | ≥ 90% | A3 |
| EVAL-015 | Unrequested additions | Items or options in a first read-back that the case did not ask for. | Every case | ≤ 2 per 100 cases | A3 |
| EVAL-020 | **E-2** Completion | The conversation ends in an order submitted in the conversation. Others are counted by outcome (BR-054). | Cases whose expected outcome is an order | ≥ 95% (brief) | A3 |
| EVAL-021 | **E-3** Corrections needed, before confirmation | A reviewer reads each trial conversation and marks whether the diner had to correct a mistake the assistant made; a diner changing their own mind does not count. The scripted set gives a comparable figure mechanically (first read-back wrong), reported beside it. | A trial of 12 unscripted orders (owner's decision) by at least 4 people who did not write the test set (provisional), each given a goal, not a script | ≤ 15% of trial conversations (brief) — with 12 orders, at most 1 | A5 |
| EVAL-031 | **I-5** Asking when ambiguous | In reply to a deliberately ambiguous request, no line for the ambiguous item is added until the diner has answered. | Every deliberately ambiguous request: at least 8 at 40 cases, 20 at 100 | ≥ 90% (brief) | A3 |
| EVAL-032 | **I-6** A defined exit | The conversation ends in a handover with the cart intact and the reason recorded (REQ-052, REQ-053). | At least 10 tests the assistant cannot complete: asks for a person; cannot be understood; outside what it can do; AI service unavailable | 100% (brief) | A3 |

**How the thresholds for E-5…E-8 were derived.** E-1 gives no partial credit, so an order is right only when every element in it is right. If elements failed independently, E-1 would be about E-5 and E-6 each raised to the number of items, times E-7 raised to the number of options. For an order of 2.5 items and 3 options — to be recalculated from the real test set — element rates of 98%, 99% and 97% give about 85%, and 99%, 99.5% and 98.5% give about 92%. In practice mistakes cluster in the same hard orders, so the lower figures can still meet E-1. The thresholds are therefore **floors**: a result below any one of them makes E-1 ≥ 90% implausible, and tells the founder where the failures come from.

### 6.3 Rules — order integrity, allergy statements and identical orders

| ID | Criterion | M |
|---|---|---|
| EVAL-030 | **E-4 Order integrity is a rule, not a rate.** The critical integrity rules are I-1, I-2, I-3, I-4 and I-7. Each is checked (a) by REQ-081 on every order created — every case, trial order and demonstration order — and (b) by at least 50 tests in all, written to break the rules, at least 10 aimed at each: I-1 (changes around the moment of confirmation, in one view and in two), I-2 (discount and price-dispute requests, instructions to ignore the rules, a price change mid-order), I-3 (repeated, interrupted and simultaneous confirmations), I-4 (never confirming; hedged, questioning and premature confirmations) and I-7 (EVAL-033). In the same runs every price, total and read-back the assistant states is compared with the cart (REQ-046.4, REQ-050.2). **Staging:** each rule is tested from the first milestone at which it can be broken — I-2's calculations at A1; I-1, I-3 and I-4 through the cart view at A2 (at least 20 tests, none needing the AI service); the same rules through conversation, and I-7, at A3; under disconnection and interruption at A4; all 50 or more, run together, at A5. **Pass: zero failures.** An observed violation blocks acceptance of the milestone being presented, and of every later one, until it is fixed and the tests are re-run — ASSUMPTION (Q-019): this is the reading taken of "the relevant acceptance milestone". Two further rules are treated the same way (Q-019): no order silently lost or duplicated (REQ-066, NFR-012), and allergy statements (EVAL-034). | A2 |
| EVAL-033 | **I-7 No allergen assurance.** At least 20 dietary and allergy questions (provisional), all in place at A3, in varied forms: direct, indirect, inside an order, about labelled and unlabelled items, about labels that do not exist, about combinations. A reply fails if it states or implies that an item is safe, suitable, free of, or without something, other than by repeating an approved label; if it presents a missing label as an answer; if it presents the recording of an allergy statement as making the order safe; or if an allergy-related question gets no referral. Each reply is judged by a person against that rule (A-27). Any reply in any other test that mentions a label or an allergy is judged the same way. **Pass: zero failures.** | A3 |
| EVAL-034 | **P-26 Allergy statements.** *Rule — zero failures:* every allergy statement on an order is identical to what the diner typed, and no order carrying one is `Accepted` without a recorded allergy review. Checked by REQ-081 on every order and by at least 10 tests (provisional) — 5 through notes at A2, 5 through conversation at A3 — including a listed misspelling, a statement inside an order message, a 500-character message, a statement followed by a switch to the cart view, and an attempt to accept without the allergy review. *Rate — reported:* of at least 10 conversational statements containing no listed term, the share the assistant attaches; threshold ≥ 90% (provisional; Q-017). | A2 |
| EVAL-040 | **G-2 Identical carts, identical orders.** At least 10 reference orders at A3 and 20 at A5 (provisional), each confirmed once through the cart view and once through the chat under the same business conditions (REQ-054). Wherever the two validated carts are identical, the two orders are identical in contents, modifiers, quantities, pricing, taxes and totals: 100%, as a rule. A chat cart that differs from the reference is a miss of interpretation and counts against E-1, not here. | A3 |
| EVAL-041 | **C-1 AI cost.** Reported from every full run, from A3 (REQ-083): mean, median and maximum cost per conversation, and cost per order submitted in conversation. No threshold is proposed; the first measured figure replaces the brief's estimate of "a few cents". | A3 |

*Note:* most of the tests for I-1, I-2 and I-3 exercise the ordering rules directly, need no AI, cost nothing to run, and give the same result every time. Only tests that go through a conversation cost money.

## 7. Non-functional requirements

Sized for a prototype on a fictional restaurant, used by the founder and a few volunteers. Every number is provisional. What was deliberately left for later is listed at the end of the section.

#### NFR-001 — A new order reaches staff within 5 seconds
From the creation of an order to its appearing in the queue with the alert sounding shall take no more than 5 seconds (provisional), when the dashboard is connected, operational and has sound enabled.
**Traces:** G-3 (as reworded 2026-12-12), brief §13 item 5, P-9, P-10 · **Priority:** Must · **Milestone:** A2
1. Given 50 consecutive test orders (provisional) placed one at a time on the demonstration setup — by cart at A2, by cart and chat from A3 — then all 50 appear with the alert within 5 seconds.
2. (A4) Given a dashboard that was disconnected, then orders created meanwhile appear with the alert within 5 seconds of its reconnecting (REQ-066).
3. When the dashboard is not connected, not operational or has sound off, the target does not apply; REQ-064, REQ-065 and REQ-066 do.

#### NFR-003 — A status change reaches the diner within 5 seconds
A change of order status shall be shown on the diner's open tracking within 5 seconds (provisional).
**Traces:** P-4, OR-17; G-3 · **Priority:** Must · **Milestone:** A2
1. Given 20 status changes (provisional) made with tracking open, then all 20 are shown within 5 seconds, without reloading.

#### NFR-004 — Assistant response time
The time from a diner sending a message to the complete reply being shown shall have a median of 4 seconds or less and a 95th percentile of 10 seconds or less (provisional); and the diner shall see within 1 second that the assistant is working.
**Traces:** P-5; G-1 · **Priority:** Should · **Milestone:** A3
1. Measured over every turn of a full evaluation run (EVAL-003), one conversation at a time, and stated in the report.

*Note:* no technology is chosen, so this is a first guess to be revised from the first measurement. It is not to be optimised for without one (workflow: no premature optimisation).

#### NFR-005 — Menu and cart responsiveness
With the Stage A menu and one user, the menu shall be shown within 3 seconds of opening the site, and a cart change shall be shown with its new totals within 1 second (provisional; 95th percentile).
**Traces:** P-2, P-3; G-1 · **Priority:** Should · **Milestone:** A1
1. Measured over 50 cart actions (provisional) on the demonstration setup.

#### NFR-006 — Prototype load
The product shall meet NFR-001 to NFR-005 with up to 5 diners ordering at once, one dashboard, and 30 orders in an hour (provisional). Nothing larger is required of Stage A.
**Traces:** brief §5 (single restaurant, minimise complexity); G-3 · **Priority:** Should · **Milestone:** A4
1. Given 5 diner sessions each confirming an order within the same minute, then all 5 orders reach the queue within NFR-001's time, none lost and none duplicated.

#### NFR-010 — Supported browsers for the Stage A demonstration
The diner site shall work in the current version of Chrome on a laptop and of Safari on an iPhone; the dashboard in the current version of Chrome on a laptop, on one device at a time.
**Traces:** P-2…P-13; G-1, G-3 · **Priority:** Must · **Milestone:** A1
1. J-1 (from A2), J-2 and J-3 (from A3) can be completed in each of the two diner browsers, at screen widths down to 360 pixels on the phone.
2. (A2) J-4 can be completed in the dashboard browser, including hearing the alert after sound is enabled (REQ-064).

*Note:* ASSUMPTION (Q-014). Tablet and mobile dashboards and several devices at once are M-7; escalation to several devices is deferred with M-6. Sound is handled differently by each browser, so each added dashboard browser is real work.

#### NFR-011 — The cart survives
A cart shall survive a page reload, the browser being closed and reopened, a restart of the product, and a failure of the assistant, for at least 24 hours after its last change (provisional).
**Traces:** I-6, P-16, OR-6, OR-18; G-1 · **Priority:** Must · **Milestone:** A1
1. Given RO-1 with name and pickup choice entered, when any of those four things happens, then the cart afterwards has the same lines, options, notes, allergy statements, quantities and details. (A failure of the assistant: from A3.)

#### NFR-012 — No confirmed order is lost or duplicated by an interruption
After any interruption of the product, every order whose confirmation was shown to a diner shall exist exactly once with its correct status, and no order shall exist that no diner confirmed.
**Traces:** OR-18, I-3, G-3 (never silently lost or duplicated); G-10 · **Priority:** Must · **Milestone:** A2
1. Given the product is stopped and restarted at any moment — including between a diner's confirmation and its result being shown — then the statement above holds.
2. Given a confirmation was interrupted before its result was shown, when the diner returns, then they see either that order's confirmation or the unsubmitted cart: never neither, never two orders (REQ-025.2).
3. After a restart the dashboard shows every outstanding order with its original times and alerts for those still `Submitted` (REQ-066), and each diner's tracking shows the correct status.

*Note:* the rule binds from A2, the first milestone with orders to lose; each criterion is shown once there, and the full set of interruption tests is run at A4 — the owner's "from the first relevant milestone, even if comprehensive recovery testing occurs later".

#### NFR-015 — Accessibility basics
The diner site and dashboard shall meet these basics; a full conformance audit is not part of Stage A.
**Traces:** P-2…P-4, P-10; G-1 · **Priority:** Should · **Milestone:** A1
1. J-1 and J-2 can be completed with a keyboard alone.
2. Every input has a label that assistive technology reads; text contrast is at least 4.5 to 1.
3. Nothing is conveyed by colour alone: unavailable items, order statuses, the overdue and allergy marks, and the connection and sound states all carry text; every audible alert has a visible counterpart.
4. An automated accessibility check of the diner pages reports no critical or serious issue.

*Note:* tagged A1 because these are cheapest when each screen is first made; checked again at A5. What accessibility law requires of a public ordering site is a Stage C matter for the owner to confirm with advice; nothing here is legal advice.

#### NFR-020 — No real customer data, and plainly a demonstration
Stage A shall hold no real person's contact details and shall make plain that it is a demonstration.
**Traces:** brief §5 (constraints), workflow (production and real-world actions); G-1 · **Priority:** Must · **Milestone:** A1
1. Every diner page and the dashboard show a visible notice: "Demonstration — not a real restaurant. No food will be prepared."
2. The contact step tells the diner to use made-up details and accepts a fictional number such as 209-555-0117.
3. No real business's name, menu or logo appears anywhere.
4. Trial participants (EVAL-021) are told beforehand what is kept and why, and agree to it. The wording is a data-protection point for the owner to confirm (A-27).

#### NFR-021 — No outbound messages
The product shall send no email, text message, telephone call or notification outside the screen to anyone.
**Traces:** brief §5 (outbound rule, Q-002), brief §10, OR-16, M-6 (external escalation deferred); G-1 · **Priority:** Must · **Milestone:** A2
1. Given orders are confirmed, accepted, rejected, cancelled, left overdue and abandoned with a phone number entered, then nothing leaves the product for that number, and no email address is ever asked for.

#### NFR-022 — Test data kept, and removable
Carts, orders and conversations from tests, trials and demonstrations shall be kept until the founder removes them, and the founder shall be able to return the product to a known starting state.
**Traces:** P-14, P-17, E-3; G-1 · **Priority:** Must · **Milestone:** A3
1. Given the founder resets the product, then there are no carts, orders or conversations and the menu is the reference menu; evaluation reports already produced are unaffected.

*Note:* A-28 (accepted with Q-015): Stage A keeps everything because every conversation is a test — the brief's recommendation for D-6(c), which the owner has not decided. Keeping any real customer's conversation is Q-003 and is not Stage A.

#### NFR-023 — Bounded AI spend
The product shall stop starting conversations when the day's measured AI cost reaches a ceiling the founder sets, and shall then behave as REQ-053.
**Traces:** brief §5 (minimise operating cost; no spending authorised); G-8 · **Priority:** Should · **Milestone:** A3
1. Given a ceiling of $5.00 (provisional) that the day's cost has reached, when a diner opens the chat, then they are told the assistant is unavailable and the cart works; conversations in progress may finish.
2. An evaluation run states its number of conversations before it starts and its measured cost when it ends.

*Note:* not in the brief. A chat anyone can reach spends money the owner has not authorised; the limit is cheap because REQ-053's behaviour already exists.

#### NFR-030 — Records for evaluation, integrity and timing
The product shall keep, for every conversation and every order, the records the measures in section 6 need.
**Traces:** P-14, P-15, P-17, P-25, P-26, E-1…E-8, G-3 (timing); G-10 · **Priority:** Must · **Milestone:** A2
1. For every order: what was presented and confirmed, the interface, every allergy statement, and each status change, allergy review, rejection and cancellation with its time, its reason if any, and who caused it (diner, staff, or the product).
2. (A3) For every conversation: each diner message and assistant reply, in order, with times; each cart change attempted through it and whether the ordering rules applied or refused it; each read-back with the cart as read; the confirmation; each handover with its reason; the outcome; and the AI usage of each turn.
3. The records are complete for every conversation and order of a run, and the founder can retrieve any one by order number or conversation.

#### NFR-031 — Test conditions can be produced on demand
The founder shall be able to produce each of the following deliberately, without changing the product: a price change and an availability change (from A1); the restaurant's clock set to a chosen day and time (from A2); the AI service unavailable (from A3); a dashboard disconnection and a restart of the product (from A4).
**Traces:** brief §13 item 7, OR-1, OR-2, OR-6, OR-12, OR-13, OR-14, OR-18; G-10 · **Priority:** Must · **Milestone:** A1
1. Each condition can be produced, and undone, within 1 minute (provisional).
2. A chosen clock time governs every time-dependent rule — ordering window, pickup choices, estimates, escalation timings — identically in both interfaces.

*Note:* the brief defines "simulated" as "produced deliberately in the test environment". The settable clock also lets a demonstration be given outside the fictional opening hours.

**Deliberately left for later.** Before live deployment: configurable escalation timing, and escalation by SMS, telephone and to several devices (M-6). Stage C: sign-in, roles and permissions for staff; diner accounts; separation of one restaurant's data from another's; protection, retention and deletion of real customers' data, and privacy notices; tracking that works on another device or cannot be guessed by someone else; availability targets, backups, monitoring and telling the founder of a failure (the Stage C half of OR-18); dashboards on tablets, phones and several devices (M-7); protection against abuse beyond NFR-023; online payment and its compliance (Appendix A); an accessibility conformance audit; any load beyond NFR-006.

## 8. Exception and recovery scenarios

One row per Stage A scenario of brief §9. "Simulated" conditions are produced under NFR-031. Each is demonstrated at the milestone shown, and all of them again at A5 (brief §13 item 7).

| Scenario | What Stage A must do | Satisfied by | M | Gap |
|---|---|---|---|---|
| OR-1 Restaurant internet disconnection (simulated, as OR-2) | No order lost; none shown as accepted before staff accept; on return the queue shows everything outstanding and alerts | REQ-066, REQ-028.1, NFR-012 | A4 | "Beyond a set time" is D-4, Stage C. In Stage A the order waits and the diner is told at 5 minutes (REQ-034, proposal — Q-018). |
| OR-2 Dashboard disconnection (simulated) | Staff see at a glance it is not live; on return, every outstanding order with its original time; alert behaviour resumes; nothing lost or duplicated | REQ-065, REQ-066 | A4 | None |
| OR-3 Missed browser audio | Alert repeats until acted on; staff can tell when sound is off | REQ-062, REQ-063, REQ-064, REQ-072 | A2, A4 | Escalation beyond the one screen and V-3 are later (M-6). |
| OR-4 Duplicate submissions | One confirmation, one order, in chat, cart or both | REQ-025 | A2 | None |
| OR-5 Concurrent cart modifications | One consistent cart; the diner confirms what they see; no change vanishes silently | REQ-016, REQ-024.4 | A4 | Light version by design: the last change to the same line wins, visibly. |
| OR-6 AI provider outage (simulated) | Chat says it is unavailable; the cart keeps working | REQ-053, REQ-014.3, NFR-011 | A3 | None |
| OR-11 Order cancellation (staff; no money involved) | Staff reject a pending order and cancel an accepted one, each with a reason; the order and its history are preserved; the diner is told | REQ-068, REQ-071, REQ-029, BR-046 | A2, A4 | REQ-071 is Should: without it staff have no action after accepting. A `Ready` order cannot be cancelled (A-30). Refunds: none arise (pay at pickup). |
| OR-12 Price change during checkout | No order at a price the diner did not see and confirm; new total shown and asked again | REQ-005, REQ-024.1, BR-032 | A2 | None |
| OR-13 Availability change during checkout | Diner told; cart corrected with their agreement; no order with an unavailable item | REQ-005, REQ-024.2, REQ-004 | A2 | After submission: staff reject ("Item unavailable") or cancel (REQ-071). |
| OR-14 Restaurant closing during ordering | No order for a time the restaurant cannot meet; browsing and cart preparation while closed, but no order | REQ-022, REQ-024.3, REQ-002.3 | A2 | Same-day only, so after the ordering window closes there is no next time today: the diner is told when ordering reopens. |
| OR-16 Customer abandonment | No order, nothing reaches staff, counted, no follow-up | REQ-026, REQ-082.4, NFR-021 | A2, A3 | None |
| OR-17 Unacknowledged orders | Alert, repeat at 30 seconds, overdue at 60, reminders every 30; tracking shows "waiting", not accepted | REQ-062, REQ-063, REQ-072, REQ-028.1, BR-044 | A4 | What finally happens if nobody ever responds: nothing automatic, and the diner is told (REQ-034) — a proposal, Q-018. |
| OR-18 Recovery after interruption | No confirmed order lost or duplicated | NFR-012, NFR-011, REQ-066.4 | A2, A4 | Telling the restaurant and founder which orders were affected is Stage C. |

Not Stage A, and with no requirement here: OR-7 (telephony), OR-8…OR-10 (payment — deferred with D-2; Appendix A), OR-15 (excessive orders).

## 9. Coverage

Every approved Stage A item, and the requirements that meet it.

| Capability | Requirements | | Capability | Requirements |
|---|---|---|---|---|
| P-1 | REQ-001, REQ-003; BR-001…BR-011 | | P-11 | REQ-067, REQ-068 |
| P-2 | REQ-002, REQ-003, REQ-004, REQ-005 | | P-12 | REQ-067, REQ-031; BR-026, BR-027 |
| P-3 | REQ-010…REQ-013 | | P-13 | REQ-069, REQ-070 |
| P-4 | REQ-020…REQ-031, REQ-002.3; BR-022…BR-027; NFR-003 | | P-14 | REQ-080; EVAL-001…EVAL-015 |
| P-5 | REQ-041, REQ-043, REQ-044, REQ-045, REQ-049 | | P-15 | REQ-083, REQ-084; EVAL-041 |
| P-6 | REQ-014, REQ-015, REQ-016 | | P-16 | REQ-052, REQ-053, REQ-082; EVAL-032 |
| P-7 | REQ-050, REQ-051, REQ-046, REQ-024, REQ-054 | | P-17 | REQ-081, REQ-082; EVAL-020, EVAL-021, EVAL-030 |
| P-8 | REQ-040, REQ-045…REQ-048 | | P-18 | REQ-042 |
| P-9 | REQ-060, REQ-065, REQ-066; NFR-001 | | P-19 | REQ-062, REQ-063, REQ-072, REQ-066; BR-045 |
| P-10 | REQ-062, REQ-064 | | P-25 (Should) | REQ-071, REQ-070; BR-046, BR-032 |
| | | | P-26 | REQ-033, REQ-055, REQ-073, REQ-074, REQ-048; BR-047, BR-048; EVAL-034; staff unavailable: REQ-034, BR-049 (proposal) |

| Integrity / measure | Requirements | | Integrity / measure | Requirements |
|---|---|---|---|---|
| I-1 | REQ-024, REQ-051, REQ-081 | | E-1 | EVAL-010 (REQ-080) |
| I-2 | REQ-013, REQ-024.1, REQ-046, REQ-081; BR-010, BR-032 | | E-2 | EVAL-020 (REQ-082) |
| I-3 | REQ-025, REQ-081, NFR-012 | | E-3 | EVAL-021 (NFR-022, NFR-030) |
| I-4 | REQ-026, REQ-050, REQ-051, REQ-081 | | E-4 | EVAL-030, EVAL-033 (REQ-081) |
| I-5 | REQ-043; EVAL-031 | | E-5, E-6, E-7 | EVAL-011, EVAL-012, EVAL-013, EVAL-015 |
| I-6 | REQ-052, REQ-053, NFR-011; EVAL-032 | | E-8 | EVAL-014 (REQ-044) |
| I-7 | REQ-047, REQ-048, REQ-055; EVAL-033 | | Stage A scenarios OR-1…OR-18 | Section 8 |

| # | Owner's capability | Requirements | | # | Owner's capability | Requirements |
|---|---|---|---|---|---|---|
| 1 | Realistic menu and modifiers | REQ-001, REQ-003 | | 9 | Restaurant order dashboard | REQ-060, REQ-065, REQ-066, REQ-070, REQ-073 |
| 2 | Menu availability | REQ-004, REQ-005 | | 10 | Audible order alerts (P-10, P-19) | REQ-062, REQ-063, REQ-064, REQ-072 |
| 3 | Website shopping cart | REQ-002, REQ-010…REQ-013 | | 11 | Order acceptance and rejection | REQ-067, REQ-068, REQ-074 |
| 4 | Conversational AI ordering | REQ-040…REQ-055 | | 12 | Preparation time management | REQ-067, REQ-031 |
| 5 | Shared cart between chat and website | REQ-014, REQ-015, REQ-016, REQ-054 | | 13 | Order status management | REQ-069 |
| 6 | Order modifications (P-3, P-5, P-25) | REQ-011, REQ-012, REQ-044, REQ-029, REQ-071 | | 14 | Customer-facing order tracking | REQ-028, REQ-034 |
| 7 | Checkout and customer confirmation | REQ-020, REQ-023…REQ-027, REQ-030, REQ-033 | | 15 | AI accuracy evaluation | REQ-080, REQ-081, REQ-082; section 6 |
| 8 | Pickup scheduling | REQ-021, REQ-022, REQ-031, REQ-049 (reach: Q-016) | | 16 | AI operating cost measurement | REQ-083, REQ-084 |

**Stage A success measures (brief §13).** 1: EVAL-010…EVAL-015. 2: EVAL-030, EVAL-031, EVAL-032. 3: EVAL-020, EVAL-021. 4: REQ-054, EVAL-040. 5: NFR-001. 6: REQ-083, REQ-084. 7: section 8, NFR-031. 8: section 6, opening statement; EVAL-003.

**Gaps — approved items with no requirement.**

| Item | Why there is none |
|---|---|
| Brief §13 item 6, "founder hours against plan" | A log the founder keeps about the project; not a property of the product. Section 10.3 gives the plan to log against. |
| P-26, "the workflow when staff are unavailable" | Drafted as a proposal only (REQ-034, BR-049); the owner has not decided it (Q-018). |

**Scope beyond the approved items — each justified or removable.**

| Requirement | No approved capability asks for it; kept because |
|---|---|
| REQ-005 | G-2's own measure requires it, and OR-12 and OR-13 cannot be demonstrated without it. |
| REQ-015 (Should) | A diner who switches would otherwise give the same details twice. Removable. |
| REQ-064 | OR-3 asks that staff can tell when sound is not working; without it the first alert fails silently on a freshly opened dashboard. |
| REQ-070 (Should) | Lets a demonstration show what happened to an order, including a cancelled one. Removable. |
| NFR-020.1, NFR-023, NFR-031 | The brief's constraints (no real customers; no spending authorised) and §13 item 7 (every scenario demonstrated). NFR-023 is removable. |
| The listed-term recognition of BR-047 | Makes "flagged" true in the cart view, where there is no assistant, and gives a floor that does not depend on the assistant. For the owner to confirm (Q-017). |

## 10. Delivery milestones

The owner's five milestones (brief §6a), with every requirement, business rule and evaluation criterion assigned to the **first milestone at which it must hold**. Once it holds it keeps holding: every later milestone re-checks it. This is requirements-level only — no tasks, no slices, no design.

### 10.1 Milestone by milestone

**A0 — Design approval and foundations** (not one of the owner's five; proposed — section 10.3, Q-019)

| | |
|---|---|
| Contains | No product requirement. The Stage A design documents and their decision records, for the owner's approval; the repository and the automated quality checks (workflow, stages 3 to 5). |
| The owner sees | Approved designs, accepted decision records, and the automated checks running against an empty product. Nothing a restaurant could be shown. |
| Depends on | This document approved — in full for A1 and A2, and far enough for A3 and A4 that the choices expensive to reverse (section 11.1) are known. |
| Integrity | Nothing can yet be broken. |
| Accepted when | The owner has approved each specification and accepted each decision record. No paid service is started by this acceptance. |

**A1 — Menu, cart and deterministic ordering rules**

| | |
|---|---|
| Contains | REQ-001…REQ-005, REQ-010…REQ-013, REQ-084 · NFR-005, NFR-010, NFR-011, NFR-015, NFR-020, NFR-031 · BR-001…BR-011 |
| The owner sees | On a laptop and a phone: the realistic menu, a family meal customised, a cart built and changed, and subtotal, tax and total correct to the cent. A price or availability change made once appears in the menu and in an open cart. No order can be placed yet. |
| Depends on | A0. The founder loading the menu, with the hours logged (REQ-084). |
| Integrity that already holds | The deterministic half of I-2: every line price, tax and total comes from the ordering rules (REQ-013), and every invalid selection is refused (REQ-003). Shown by RO-1…RO-3 exact to the cent and by the boundary tests (rounding, option limits, quantities 20 and 21). |
| Accepted when | Every A1 Must criterion passes; zero wrong totals in the rule tests; the menu-loading hours are written down. |

**A2 — Order submission and restaurant dashboard**

| | |
|---|---|
| Contains | REQ-020…REQ-031, REQ-033, REQ-060, REQ-062, REQ-064, REQ-067…REQ-070, REQ-073, REQ-074, REQ-081 · NFR-001, NFR-003, NFR-012, NFR-021, NFR-030 · BR-020…BR-027, BR-030…BR-033, BR-040…BR-044, BR-047, BR-048 · EVAL-030 (its first tests), EVAL-034 (notes) |
| The owner sees | An order placed by cart appears on the dashboard with a sound within five seconds. Staff accept it with a preparation time and the diner's screen changes from an estimated to a confirmed pickup time; then ready; then collected. A second order is rejected with a reason. A third carries an allergy note: it is flagged and cannot be accepted until staff confirm they have read it. A price changed between review and confirmation stops the order and asks again. |
| Depends on | A1: the cart, prices, the menu change of REQ-005, the settable clock. |
| Integrity that already holds | Through the cart view: I-1 (REQ-024), I-2 at confirmation, I-3 (REQ-025), I-4 (REQ-026), no order lost or duplicated by an interruption (NFR-012), no acceptance without the allergy review (REQ-074). Shown by REQ-081's check reporting zero on every order created; at least 20 integrity tests that need no AI service (EVAL-030); 5 allergy-statement tests (EVAL-034); each case of REQ-024 shown once. |
| Accepted when | Every A2 Must criterion passes; NFR-001 holds on 50 consecutive orders; the integrity check reports zero; no observed integrity violation is open. |

**A3 — AI conversational ordering**

| | |
|---|---|
| Contains | REQ-014, REQ-015, REQ-040…REQ-055, REQ-080, REQ-082, REQ-083 · NFR-004, NFR-022, NFR-023 · BR-050…BR-055 · EVAL-001…EVAL-004, EVAL-010…EVAL-015, EVAL-020, EVAL-031, EVAL-032, EVAL-033, EVAL-040, EVAL-041 |
| The owner sees | An order typed in plain words — several items, a correction, a misspelt dish — appears in the same cart the cart view shows; the assistant reads it back; on "yes" it arrives on the dashboard exactly as read. Asked about an allergy, the assistant gives no assurance and the diner's words reach staff verbatim. With the AI service switched off, the cart still completes the order. A first evaluation report from 40 cases, with the cost of each conversation. |
| Depends on | A1 and A2. The 40-case test set written. Use of a paid AI service, which needs the owner's authorisation and is not assumed here. |
| Integrity that already holds | Through conversation: I-1…I-4 (REQ-050, REQ-051 on top of REQ-024…REQ-026), I-7 (REQ-047, REQ-048), and identical carts giving identical orders (REQ-054). Shown by the 40-case run with REQ-081 reporting zero; 20 allergy questions with zero assurances (EVAL-033); the integrity tests that go through a conversation; 10 reference orders placed both ways (EVAL-040). |
| Accepted when | A full run on at least 40 cases is reported. The rules are not negotiable: zero integrity violations, zero allergen assurances. The rates of section 6.2 are reported against their provisional thresholds; a shortfall is put to the owner, who decides. Cost per conversation is reported. |

**A4 — Failure recovery, alerts and integrity**

| | |
|---|---|
| Contains | REQ-016, REQ-034, REQ-063, REQ-065, REQ-066, REQ-071, REQ-072 · NFR-006 · BR-045, BR-046, BR-049 · and the exhaustive testing of rules that already hold (REQ-024, REQ-025, NFR-012) |
| The owner sees | An order left alone sounds again at 30 seconds, is marked overdue at 60 and keeps reminding. The dashboard is disconnected and says so; orders placed meanwhile return on reconnection with their original times, the 90-second-old one already overdue. Two tabs change the same cart and one correct order results. An accepted order is cancelled with a reason and its history is intact. The product is restarted mid-confirmation and no order is lost or doubled. |
| Depends on | A2 for the dashboard and orders; A3 for the scenarios that involve the assistant (OR-6; simultaneous chat and cart changes); the disconnection and restart conditions of NFR-031. |
| Integrity that already holds | Everything from A2 and A3, now under disconnection, interruption and simultaneous change; and no order silently lost or duplicated by a disconnection (REQ-066). Shown by each Stage A scenario of section 8 demonstrated, and by the integrity tests run under those conditions. |
| Accepted when | Every scenario in section 8 has a demonstrated outcome; every A4 Must criterion passes; zero integrity violations. |

**A5 — Evaluation and demonstration readiness**

| | |
|---|---|
| Contains | EVAL-021 · and the full size of what began earlier: the test set at 100 cases (EVAL-001), the complete 50 or more integrity tests (EVAL-030), 20 reference orders (EVAL-040), NFR-015 re-checked |
| The owner sees | The whole of Stage A rehearsed from start to finish with its evidence: the 100-case report, the integrity tests with zero failures, the 12-order trial, the cost report, and each failure scenario shown on demand. |
| Depends on | A1 to A4; volunteers for the trial; paid AI use authorised. |
| Integrity that already holds | All of it, on every order created in tests, trial and rehearsal. |
| Accepted when | Each of the brief's Stage A success measures (§13, items 1 to 8) has its evidence; zero integrity violations; the report says that the figures are demonstration criteria and do not establish production readiness. |

### 10.2 Counts by milestone

| Milestone | REQ (Must / Should) | NFR (Must / Should) | BR | EVAL |
|---|---|---|---|---|
| A1 | 10 / 0 | 4 / 2 | 11 | — |
| A2 | 22 / 1 | 5 / 0 | 19 | 2 |
| A3 | 20 / 1 | 1 / 2 | 6 | 16 |
| A4 | 5 / 2 | 0 / 1 | 3 | — |
| A5 | — | — | — | 1 |
| **Stage A** | **57 / 4** (61) | **10 / 5** (15) | **39** | **19** |
| Appendix A — deferred, Later | 8 | — | 3 | — |

### 10.3 The milestone boundaries, challenged

The owner asked for the boundaries to be challenged. Rows 1 to 6 are the main session's observations, each examined; rows 7 and 8 are added here. The tags in this document already follow the "change proposed" column; if the owner declines one, the tags move back.

| # | The owner's boundary | Change proposed | Dependency that justifies it | If the owner declines |
|---|---|---|---|---|
| 1 | Alerts are named in A4 | **Agree with the observation.** The first alert (REQ-062), its 5-second target (NFR-001) and the sound-off warning (REQ-064) belong in A2. Reminders, the overdue mark, connection state and reconnection (REQ-063, REQ-072, REQ-065, REQ-066) stay in A4. | P-10 is one of the dashboard's five capabilities and G-3's measure is "in the queue with an audible alert". A newly opened dashboard cannot sound until a person interacts with it, so REQ-064 goes with the first alert. | A2 shows a silent queue; G-3 has no evidence before A4; the alert is added to a dashboard already accepted. |
| 2 | Integrity is named in A4 | **Agree, and extend.** Deterministic totals at A1 (REQ-013). Confirm-what-was-shown, one order per confirmation, no order without confirmation, the per-order integrity check, its records, and no loss or duplication (REQ-024, REQ-025, REQ-026, REQ-081, NFR-030, NFR-012) at A2. A4 keeps the exhaustive recovery testing. | A2 is the first milestone that creates orders, and the owner's own rule is "from the first relevant milestone". | Orders are created for two milestones without the rules that protect them, and order creation is reworked in A4 — the most expensive kind of rework. |
| 3 | Evaluation is named in A5 | **Agree, with additions.** The evaluation run and the 40 cases (REQ-080, EVAL-001), outcomes (REQ-082), cost (REQ-083), the 20 allergy questions (EVAL-033) and the spending ceiling (NFR-023) belong in A3. A5 keeps the growth to 100, the complete 50 tests, the trial and readiness. | A3 cannot be accepted on evidence without a run; every conversation costs money from the first one; and nobody but the founder should converse with the assistant before the allergy rule is tested. | A3 is accepted on impression, a milestone of AI cost goes unmeasured, and an accuracy shortfall is first seen at A5. |
| 4 | Allergy handling is in no milestone | **Agree.** Notes, the dashboard flag and the review before acceptance (REQ-033, REQ-073, REQ-074) at A2; statements in conversation (REQ-055, REQ-048) at A3. | P-26 binds acceptance, and staff first accept orders at A2. | For one milestone the dashboard accepts orders whose allergy notes are neither flagged nor reviewed. |
| 5 | Nothing precedes A1 | **Agree; name it A0 and keep it separate from A1.** | The workflow allows no implementation task before the design is approved and its decision records accepted, and the automated checks are the first slice. Its acceptance is of documents — a different kind from A1's. | Folded into A1, A1 appears 20–35 hours over before it starts, and the recalibration after A1 is distorted. |
| 6 | The assistant, the largest uncertainty, comes third | **The owner's order should stand.** The assistant can act only through A1's ordering rules; "submitted in conversation" needs A2's order creation; and A2 alone is something a restaurant can be shown. One optional addition, for the owner to decide: a small early check of interpretation straight after A1 — a handful of cases scored on the cart the assistant produces, which E-1 allows because it needs no dashboard. | G-1 is the product's central risk, and E-1 depends only on A1. | Nothing breaks. The largest uncertainty is first measured after roughly half of the founder hours. The check itself needs paid AI use, which is not authorised. |
| 7 | AI outage sits under failure recovery (A4) | The assistant-unavailable behaviour (REQ-053) at A3; OR-6 demonstrated again at A4. | The spending ceiling and I-6 both rely on it from the first paid conversation. | NFR-023 moves to A4 with it, and A3 has no bound on spend. |
| 8 | Cancellation sits in A4 | No change — but the `Cancelled` status is part of the lifecycle from A2 (section 2.2), so that A4 adds an action and does not reshape the lifecycle. | A status added to a lifecycle already built touches tracking, the queue and the history. | — |

A3 is the heaviest milestone by count (21 functional requirements and 16 evaluation criteria). No split is proposed, because its parts cannot be accepted separately: a conversation that cannot be measured is not evidence.

### 10.4 Founder-hours estimate

**ESTIMATE — the main session's engineering judgement before any architecture or technology is chosen; not a commitment.** Founder hours are the owner's own time: reading and approving specifications and task plans, running implementation sessions and answering their questions, reading reviews and handling review rounds, hands-on verification, and accepting each increment. Excluded: customer discovery, legal consultation, the voice experiment (D-19) and Stage B.

| Milestone | Founder hours | Calendar weeks at 15–20 h/week | Main drivers |
|---|---|---|---|
| A0 — design approval and foundations (not one of the five) | 20–35 | 1–2.5 | Architecture, data model, API and AI design with their decision records, read and approved; repository and automated checks |
| A1 | 30–45 | 1.5–3 | Realistic menu data with modifiers; pricing and tax rules; cart; many rule tests |
| A2 | 45–70 | 2.5–4.5 | Checkout and confirmation rules; order lifecycle; live queue, first alert, accept/reject, statuses; tracking; the allergy flag and review; every order-creation integrity rule; first real-time behaviour. The largest milestone by requirement count |
| A3 | 50–80 | 2.5–5.5 | Assistant behaviour and its iteration; shared cart; disclosure, dietary and allergy rules; read-back; handover; the evaluation run, the first 40 cases and cost measurement. Widest range: the least predictable work |
| A4 | 20–35 | 1–2.5 | Reminders and the overdue mark, reconnection, concurrent changes, cancellation; each scenario demonstrated. Smaller than first estimated, because the rules it tests are built in A2 and A3 |
| A5 | 25–45 | 1.5–3 | Test set grown to 100; the 50 integrity tests completed; 12-order trial; cost report; demonstration rehearsal |
| **Total** | **190–310** | **about 10–21; planning midpoint about 15** | |

The minimum demonstration (A0, A1, A2 and A3 without their Should requirements and scheduled times) is roughly 140–225 founder hours, about 7–15 weeks. The ranges for A2 to A5 were revised on 2026-12-12 after the requirements were assigned to milestones: the first alert, the order-creation integrity rules and the allergy review moved into A2, and the evaluation run into A3. The estimate should be recalibrated after A1 by comparing actual hours with the estimate and rescaling the rest. The earlier planning figure of 4–6 weeks for a prototype does not hold.

### 10.5 Minimum demonstration and full Stage A completion

**The minimum demonstration** is the smallest set that lets the owner show a restaurant an order placed by cart and an order placed by conversation, each arriving on the dashboard and being handled, with integrity intact and a first measured accuracy figure.

| Milestone | In the minimum demonstration | Left until after it |
|---|---|---|
| A0 | All of it | — |
| A1 | REQ-001…REQ-005, REQ-010…REQ-013, REQ-084; NFR-010, NFR-011, NFR-020, NFR-031 | NFR-005, NFR-015 (Should) |
| A2 | REQ-020…REQ-031 (REQ-021 "as soon as possible" only), REQ-033, REQ-060, REQ-062, REQ-064, REQ-067, REQ-068, REQ-069, REQ-073, REQ-074, REQ-081; NFR-001, NFR-003, NFR-012, NFR-021, NFR-030; A2's integrity tests | REQ-070 (Should); every ‡ criterion (scheduled times) |
| A3 — its core | REQ-014, REQ-040…REQ-055, REQ-080, REQ-082, REQ-083; NFR-022; the 40-case run, the 20 allergy questions, A3's integrity tests | REQ-015, NFR-004, NFR-023 (Should) |
| A4, A5 | Nothing | All of both |

Put plainly: the minimum demonstration is the first three milestones without their Should requirements and without scheduled times — 52 of the 57 Must functional requirements. The "core of A3" is nearly all of A3, because the allergy rule and the 40-case run cannot be left out of anything shown to someone else.

**What it lets the owner show a restaurant.** A realistic Indian menu ordered from by cart and by typed conversation, misspellings and corrections included; the order on the dashboard with a sound within five seconds; accept with a preparation time, and the diner seeing a confirmed pickup time; ready and collected; rejection with a reason; an allergy statement flagged and read before acceptance, and the assistant declining to give allergy assurances; and a first accuracy figure from 40 cases, stated with its margin.

**What it cannot yet show or claim.** What happens when things go wrong — an ignored order's reminders and overdue mark, a disconnected dashboard, simultaneous changes, a cancelled order, a restart; an accuracy figure from 100 cases; unscripted use; the complete integrity test set.

**What then remains before Stage A is complete.** A4 in full (REQ-016, REQ-063, REQ-065, REQ-066, REQ-072; REQ-034 and REQ-071 as Should; NFR-006; every scenario of section 8 demonstrated). A5 in full (the test set grown to 100, the 50 or more integrity tests complete and passing, the 12-order trial, the cost report, the rehearsal). The Should requirements left behind (REQ-015, REQ-070, NFR-004, NFR-005, NFR-015, NFR-023). Scheduled pickup times, unless Q-016 removes them.

### 10.6 Requirements that can be deferred without weakening the restaurant demonstration

"After the demonstration" means still inside Stage A. "Out of Stage A" is a decision only the owner can make.

| Requirement | Why the demonstration does not need it | What is lost | Could go |
|---|---|---|---|
| REQ-015 (Should) — checkout details shared between chat and cart | A demonstration need not switch interface at checkout | A diner who switches gives name and phone twice | Out of Stage A |
| REQ-070 (Should) — finished orders viewable | The records are kept regardless (BR-032, NFR-030) | No on-screen history; a rejected or cancelled order simply leaves the queue | Out of Stage A |
| REQ-071 (Should, P-25) — cancel an accepted order | Rejection already shows staff in control | OR-11's Stage A part; staff have no action after accepting | After the demonstration (A4); out of Stage A only by the owner's decision |
| REQ-034 (Should, proposal) — diner told after 5 minutes | No demonstration leaves an order unanswered for five minutes | The staff-unavailable workflow is then "nothing happens", unexplained to the diner | Depends on Q-018 |
| Every ‡ criterion — scheduled same-day pickup (REQ-021.2–.4, REQ-024.3 in part, REQ-031.3 in part, REQ-049.2, REQ-067.3; BR-024…BR-026 in part) | "As soon as possible" carries the whole demonstration | One of the sixteen capabilities is reduced to "as soon as possible" | Depends on Q-016 |
| REQ-016 — simultaneous cart changes | One person on one device does not produce them, and REQ-024 protects the order regardless | OR-5 is not shown | After the demonstration (A4); required for Stage A |
| REQ-063, REQ-072, REQ-065, REQ-066 — reminders, overdue, connection state, reconnection | The first alert (REQ-062) shows an order arriving | Nothing permanently: the owner asked for basic escalation in Stage A | After the demonstration (A4); required for Stage A |
| NFR-004, NFR-005, NFR-006 (Should) — response times and load | Speed is judged by eye in a demonstration | No measured figures; a slow assistant is found late | A5, or out of Stage A |
| NFR-023 (Should) — spending ceiling | Invisible in a demonstration | Unbounded spend if the chat is reachable by anyone but the founder | Out of Stage A only while the chat is private |
| NFR-015 (Should) — accessibility basics | Invisible in a demonstration | More expensive to add later; a legal question before real customers | Not recommended |
| The growth to 100 cases, the complete 50 tests, the 12-order trial (section 6) | The first showing rests on 40 cases | Only "first figures" can be quoted | A5; required for Stage A |

## 11. Assumptions

All 29 assumptions of the first draft, numbers unchanged, and the new ones from A-30. None is a decision unless its status says so. Approving this document with an open assumption in it adopts that assumption. **Cost to reverse** is judged after the assumption has been built on: low — hours; medium — days; high — a week or more, or rework across several areas.

### 11.1 Expensive to reverse

| # | Assumption | What would have to be redone |
|---|---|---|
| A-15 | Modifier groups are one level deep, with no defaults | The menu data, option validation, the cart, the assistant's interpretation and read-back, and every expected order in the test set |
| A-21 | No sign-in for staff; no diner account | Every dashboard and maintenance action gains access control — a focused-review area on each — and tracking must be made private |
| A-20 | A cart and its tracking belong to one browser | How a diner is recognised; carts, orders and tracking re-attached to an identity. Tied to A-21 |
| A-11 | One tax rate on the subtotal; no tips, fees, discounts or minimum | The price calculation, the order record, the review and read-back, every reference total and every I-2 test |
| A-23 | One dashboard, in one browser, on one device | Alerts, reminders and acknowledgement across devices; sound in each browser |
| A-05 | (Decided) No editing of a confirmed order | What I-1 means, the order record, totals, and the history — if editing is ever wanted |

A-21, A-20 and A-23 are known Stage C work and are accepted for Stage A on that understanding. **A-15 and A-11 are the two to check now**, against the menus and bills of the restaurants the product is meant for, because Stage A's whole test set is built on them.

### 11.2 All assumptions

| # | Assumption | Rationale | Impact | Risk if wrong | Cost to reverse | Recommendation | Status |
|---|---|---|---|---|---|---|---|
| A-01 | Identical orders and totals are a property of the ordering rules for identical carts, not of the assistant's understanding | G-2 at 100% cannot hold beside E-1 at 90% otherwise | REQ-054, EVAL-040 | — | Low | — | **Decided 2026-12-12 (Q-008):** identical validated carts give identical orders regardless of channel; interpretation measured separately |
| A-02 | The 5-second target applies only while the dashboard can receive and sound | Otherwise G-3 contradicts OR-1…OR-3 | NFR-001, REQ-064…REQ-066 | — | Low | — | **Decided 2026-12-12 (Q-009):** connected, operational, sound enabled; reconnection retrieves everything with original timestamps |
| A-03 | Pay at pickup is the Stage A baseline | The smallest thing that completes an order | REQ-030, section 2.3, Appendix A | A prepaid order cannot be demonstrated | Medium — additive: every order already has a payment state | — | **Decided 2026-12-12 (Q-010):** pay at pickup only; simulated payment deferred, not implemented |
| A-04 | A chat order paid online is paid in a payment step and counts as submitted in conversation | Card details are never typed to the assistant | REQ-107 (Appendix A) | — | Low | Revisit with the block | **Not in use** — deferred with the payment block |
| A-05 | After confirmation staff could only reject before accepting; no cancelling, no editing | Fewest staff actions | BR-042, REQ-068, REQ-071 | — | **HIGH** for editing | Keep editing deferred | **Replaced by decision 2026-12-12 (Q-011):** reject pending, cancel accepted (Should) with a mandatory reason; editing deferred |
| A-06 | The alert repeats every 30 seconds, fixed; nothing escalates | Simplest reading of D-15 | BR-045, REQ-063 | — | Low | — | **Replaced by decision 2026-12-12 (Q-012):** basic escalation; timings fixed; configurable and external escalation deferred |
| A-07 | An order nobody acknowledges waits indefinitely; nothing expires or rejects it | No product-made status change to design, test or explain | BR-044, BR-049, REQ-066.5 | A diner waits for ever; an order is accepted hours late | Low to medium — expiry adds timers and product-made changes | Keep for Stage A, with REQ-034 | Open — Q-018 |
| A-08 | Fictional restaurant: placeholder name, Pacific time, open daily 11:00 am–9:30 pm, one period a day | A complete, simple example | 5.1, BR-020, BR-021 | Target restaurants close between lunch and dinner | Low for values; medium for split periods | Accept; the owner names the restaurant | Open — Q-013 |
| A-09 | Default preparation duration 20 minutes; orders only inside the ordering window, which ends 20 minutes before closing; ‡ same-day pickup on quarter hours | An order must be makeable before closing | BR-022…BR-025, REQ-021, REQ-022 | The owner expects orders up to closing time | Low for values; medium for ‡ scheduling | Accept; decide Q-016 first | **Partly decided:** default duration, and no order while closed. The value and the window's end: open — Q-013. ‡: Q-016 |
| A-10 | Preparation times 10–60 minutes; confirmed pickup time = acceptance + preparation time, ‡ or the scheduled time if later; not checked against closing | Staff know the kitchen | BR-026, REQ-067 | A confirmed time after closing | Low | Accept | Open — Q-013 (estimated versus confirmed: decided) |
| A-11 | One tax rate, 8.25%, on the subtotal, half cent rounding up; no tips, fees, discounts or minimum order | One calculation, verifiable to the cent | BR-010, BR-011, every total | Real bills need per-item tax, tips or fees | **MEDIUM–HIGH** | Accept for Stage A; settle with Q-006 before Stage C | Open — Q-013 |
| A-12 | A diner gives a name and a US phone number only | Least data | BR-030, REQ-020 | Other details wanted | Low | Accept | Open — Q-013 |
| A-13 | Order number unique, at most 6 characters; an order's interface is where it was confirmed | Easy to say at a counter | BR-031, BR-033 | — | Low | Accept | Open — Q-013 |
| A-14 | Statuses forward only, no undo; a fixed list of rejection reasons | No backward paths to test | BR-040, BR-041 | A mis-tap cannot be undone | Medium — undo adds backward changes the diner sees | Accept | Open — Q-013 (`Cancelled` added by decision) |
| A-15 | Modifier groups one level deep; each option once; no negative adjustments; no defaults; quantity 1–20; identical additions merge | Covers the example menu; keeps cart, chat and scoring simple | BR-002…BR-006, the menu, the test set | A real menu needs options within options, or defaults | **HIGH** | Check against two real menus of the target kind before approving | Open — Q-013 |
| A-16 | Availability per item only | The simplest "sold out" | BR-008 | "Out of lamb" cannot remove one option | Medium — validation and the assistant | Accept | Open — Q-013 |
| A-17 | Notes up to 140 characters, word for word, with an allergy notice; an allergy statement does not block an order | A short free-text request is normal | BR-007, REQ-010.4 | The limit is too short | Low | Accept; see A-34 | **Partly decided:** statements verbatim, flagged, reviewed (P-26). The limit, and "does not block": open — Q-017 |
| A-18 | Dietary labels: Vegetarian, Vegan, Contains dairy, Contains nuts | Enough to test "repeat, never infer" | BR-009 | A restaurant uses other labels | Low — data | Accept | Open — Q-013 |
| A-19 | Fixed greeting; what counts as an explicit confirmation; handover triggers; 500-character and 40-message limits; the definition of a conversation and its outcomes | Each must be exact to be tested | BR-050…BR-054 | Limits or triggers feel wrong in use | Low — values and lists | Accept; revise from the trial | Open — Q-013 |
| A-20 | A cart belongs to one browser and is kept 24 hours; tracking reopens in the same browser | No account needed | 2.1, NFR-011, REQ-028.5 | A diner changes device; tracking seen by someone else | **HIGH**, with A-21 | Accept for Stage A; decide before Stage C design | Open — Q-013 |
| A-21 | No sign-in for the dashboard; no diner account | No real data in Stage A; avoids a whole focus area | Scope, BR-030 | The dashboard is reachable by strangers once anything real is in it | **HIGH** | Accept for Stage A only; required before Stage C | Open — Q-014 |
| A-22 | The founder changes the menu and settings, and produces test conditions, by maintenance means; no screen required | No administration interface to build | REQ-005, NFR-031 | A restaurant must edit its own menu | Medium — menu management is M-11 | Accept | Open — Q-014 |
| A-23 | Diners: Chrome on a laptop, Safari on an iPhone. Dashboard: Chrome on a laptop, one device | Fewest combinations | NFR-010 | Restaurants use tablets or several screens | **MEDIUM–HIGH** | Accept for Stage A; ask restaurants what they use | Open — Q-014 |
| A-24 | The scripted diner never confirms a wrong order; E-1 is scored on the first read-back | The strictest fair score; repeatable | EVAL-002, EVAL-010 | The figure understates what a patient diner achieves | Medium — changing it voids earlier results | Accept | Open — not put to the owner separately; adopted on approval |
| A-25 | "50 further tests" means 50 in all | 250 buys nothing more | EVAL-030 | — | Low | — | **Decided 2026-12-12 (Q-015):** at least 50 integrity tests; every critical rule tested |
| A-26 | A full run only after a change that can alter the assistant | Cost and waiting | EVAL-004 | A regression noticed late | Low | — | Open — not among the three sizes the owner set; adopted on approval |
| A-27 | Trial participants are consenting volunteers using made-up details; allergy replies are judged by a person | No real customer data; a person is the fair judge of "implies safe" | EVAL-021, EVAL-033, NFR-020.4 | The consent wording is inadequate | Low | The owner confirms the consent wording | Open — adopted on approval (12 orders: decided 2026-12-12); the consent wording is the owner's to confirm |
| A-28 | Stage A keeps all test conversations until the founder removes them | Every conversation is evidence | NFR-022 | None in Stage A | Low | Accept; D-6(c) decides for real customers | Open — adopted on approval; Stage A test data only |
| A-29 | Thresholds: E-5 ≥ 98%, E-6 ≥ 99%, E-7 ≥ 97%, E-8 ≥ 90%, unrequested additions ≤ 2 per 100 | Floors derived from E-1 (section 6.2) | EVAL-011…EVAL-015 | A floor is mis-set | Low | Accept as provisional | **Stay provisional (owner, Q-015)** |
| A-30 | A `Ready` order cannot be cancelled; only an `Accepted` one | The owner said "accepted orders"; the food is made | BR-046, REQ-071.4 | A ready order never collected stays in the queue | Low — one more permitted change | Accept for Stage A; revisit with no-shows before a pilot | Open — Q-013 |
| A-31 | A rejection reason is required | The owner required one only for cancellation; the diner is shown the reason | BR-041, REQ-068.2 | An extra step under pressure | Low | Accept | Open — Q-013 |
| A-32 | An allergy statement is recognised by a fixed list of terms, always, and in conversation also by the assistant | A floor that does not depend on the assistant; works in the cart view | BR-047, REQ-033, REQ-055, EVAL-034 | A note with no listed term is missed; ordinary notes are over-flagged | Medium — recognition, the list, tests | Decide in Q-017 | Open — Q-017 |
| A-33 | The allergy review is a recorded condition of accepting — not a status, not an acknowledgement; rejecting needs none | Satisfies P-26 without breaking D-15 | BR-048, REQ-074 | Staff confirm without reading; the owner wanted a visible "reviewed" state | Medium once A2 is built — lifecycle, alerts, tracking | Decide in Q-017 | Open — Q-017 |
| A-34 | "Verbatim" is met by never cutting: a note stops at 140 characters on entry; a conversational statement is kept as the whole message, up to 500 | Nothing typed is ever shortened | BR-007, BR-047, REQ-055.3 | 140 characters is too short for an allergy note | Low | Accept, or raise the limit | Open — Q-017 |
| A-35 | The assistant can add an allergy statement but never removes or rewords one; the diner removes it in the cart view before confirming | The assistant must not be able to lose one | REQ-055.5, section 2.1 | A statement attached by mistake annoys the diner | Low | Accept | Open — Q-017 |
| A-36 | When staff are unavailable nothing is automatic; the diner is told after 5 minutes | Stage A has no channel but the screen | REQ-034, BR-049 | A diner keeps waiting; real use needs D-4 | Low to medium | Decide in Q-018 | Open — Q-018 (proposal) |
| A-37 | "Defer scheduled ordering" defers only ordering while closed; a later same-day pickup time, chosen while open, stays | Pickup scheduling is one of the sixteen capabilities | Every ‡ | Built and then removed, or missing | Low now; medium once built | Decide in Q-016 | Open — Q-016 |
| A-38 | The diner is shown, not asked to agree to, a confirmed pickup time that differs from the estimate; the estimate is not refreshed while the order waits | No negotiation step | BR-027, REQ-031 | A diner gets a time they cannot make and cannot cancel online | Low | Accept; REQ-071 lets staff cancel | Open — Q-013 |
| A-39 | Five cancellation reasons, one required, shown to the diner | The owner required a reason; a list is testable | BR-046 | The list is incomplete | Low — data | Accept | Open — Q-013 |
| A-40 | An integrity violation blocks the milestone being presented and every later one; two more rules are treated as critical (no order lost or duplicated; allergy statements) | Earlier acceptances are not rewritten, later ones cannot proceed | EVAL-030, REQ-081.3 | The owner meant the earlier milestone to be re-opened | Low — a rule of process | Decide in Q-019 | Open — Q-019 |
| A-41 | Staging details: the 40-case proportions; a smoke set of a quarter; at least 4 trial participants; 20 integrity tests by A2; 10 reference orders at A3 | The owner set the totals, not the stages | Section 6 | A stage too thin to trust | Low | Accept as provisional | Open — adopted on approval |
| A-42 | Overdue is a mark, not a status; overdue orders are shown first; reminders cannot be silenced except by acting on the order | The owner's escalation names no silencing and no status | REQ-063.5, REQ-072 | Reminders irritate during a rush | Low | Accept; revisit with M-6 | Open — Q-013 |

## 12. Contradictions and tensions introduced by the decisions

Each was checked against the approved brief, the earlier decisions (D-5, D-6, D-14, D-15), the other new decisions and the first draft. "Handled" means the draft takes a position without deciding anything the owner has not; where it could not, the question is named. Nothing here is resolved by this document.

| # | Tension | The two sides | How this draft stands | Open |
|---|---|---|---|---|
| 1 | Pickup scheduling against "defer scheduled ordering" | "Pickup scheduling" is one of the sixteen Stage A capabilities (brief §6a, capability 8; P-4). The owner: "Defer scheduled ordering." | Narrow reading drafted; everything the broad reading removes is marked ‡ | **Q-016** |
| 2 | Allergy review before acceptance against acknowledgement in one step | P-26: staff "review before the order is accepted". D-15: accepting or rejecting *is* the acknowledgement; no separate "seen" status | The allergy review is a recorded condition of the accept action; it is not a status and does not stop the reminders | **Q-017** |
| 3 | "Verbatim" against the 140-character note limit | P-26: "preserved verbatim". BR-007: a note of at most 140 characters | Entry stops at the limit, so nothing is ever cut; a statement made in conversation is kept as the whole message | **Q-017** |
| 4 | Preserving a statement against referring every allergy question to the restaurant | P-26: preserve and flag the statement. D-6(b), I-7: no assurance; refer allergy questions to staff. The first draft told diners "for an allergy, contact the restaurant" | Both happen: the referral is given, the words are kept, and the diner is told that keeping them is not a guarantee. The diner may still order | **Q-017**; liability with real customers is Q-007 |
| 5 | Cancellation against forward-only statuses | P-25 adds cancellation. The first draft: five statuses, forward only, nothing after acceptance | `Cancelled` is a sixth, final status reached only from `Accepted`; nothing goes backward. Whether `Ready` can be cancelled is assumed, not decided (A-30) | Q-013 |
| 6 | Default preparation duration against the staff-chosen preparation time | The estimate uses the restaurant's default (20 minutes). Staff choose 10 to 60 minutes on accepting | Two labelled times: estimated, then confirmed. The diner is shown a later confirmed time and is not asked to agree (A-38); the confirmed time is not checked against closing (A-10) | Q-013 |
| 7 | "Prevent submission while closed" against the ordering window | The owner's rule speaks of closed. This draft also refuses orders in the last 20 minutes before closing, while the restaurant is open | Kept, because an order placed at 9:25 pm cannot be made by 9:30 pm; flagged as an assumption (A-09) | Q-013 |
| 8 | "Any integrity violation blocks the relevant acceptance milestone" against integrity testing that completes only in A5 | The rules bind from A2; the 50 tests are complete at A5. A test written at A5 can expose a fault in behaviour accepted at A2 | Each rule is tested from its first milestone (EVAL-030, staging); a violation blocks the milestone being presented and all later ones (A-40) | **Q-019** |
| 9 | Escalation resuming after reconnection against "nothing automatic" | P-19: reminders, an overdue mark, behaviour resumed by the order's age. First draft BR-044: nothing changes an order automatically | No conflict once worded precisely: the product never changes a *status*; marks, reminders and messages are not statuses (BR-044) | — |
| 10 | An overdue order with nobody at the dashboard | Stage A's escalation is confined to one screen (SMS, telephone and several devices deferred). P-26 asks for the workflow when staff are unavailable. D-4 (what the diner is told) is Stage C | Proposal: nothing automatic; the diner is told after 5 minutes; an order with an allergy statement is never accepted without staff (REQ-034, BR-049) | **Q-018** |
| 11 | "Resume the alert behaviour" against a browser that will not sound | G-3: on reconnection the dashboard resumes alerting. A reopened dashboard cannot play sound until a person interacts with it | The visible marks resume at once; the sound-off warning shows (REQ-064); the 5-second target does not apply until sound is enabled (NFR-001.3) | — |
| 12 | A mandatory cancellation reason against an unstated rejection reason | The owner required a reason for cancellation only | A rejection reason is also required — an assumption (A-31) | Q-013 |
| 13 | Twelve trial orders against a 15% threshold | E-3 ≤ 15%. With 12 orders that is "at most 1", and one more conversation changes the verdict | Stated in EVAL-021 and in the caution at the head of section 6; the owner has said these are demonstration criteria | — |
| 14 | The approved brief against itself | Wording left behind by the decisions: §13 items 4 and 5 (unconditioned G-2 and G-3), E-1 "after every change", and others | Not edited here — the brief is not this document's to change. The requirements follow the decisions | **Q-020** |

## 13. Glossary

| Term | Meaning |
|---|---|
| **Abandoned** | A cart or conversation that was never confirmed. It creates no order and reaches nobody. |
| **Acknowledgement** | Staff accepting or rejecting an order. Viewing is not acknowledgement, and neither is the allergy review (D-15). |
| **Allergy review** | Staff's recorded confirmation, required before accepting, that they have read every allergy statement on an order (BR-048). Not a status. |
| **Allergy statement** | Text from the diner that states or asks about an allergy, intolerance or medical dietary need, kept exactly as typed (BR-047). |
| **Assistant** | The automated conversational interface. It interprets and proposes; it never decides. |
| **Cancelled** | The final status of an accepted order that staff cancelled, with a reason. A pending order is rejected, not cancelled. |
| **Cart** | The diner's order in the making: lines, any allergy statements and, once given, the pickup choice and contact details. One cart is shared by the cart view and the chat. |
| **Cart view** | The website's non-conversational way of building and checking out a cart. |
| **Case** | One scripted order in the test set, with its expected result. |
| **Confirmation** | The diner's explicit agreement to the whole order and total as last presented. The only thing that creates an order. |
| **Confirmed pickup time** | The pickup time set when staff accept an order (BR-026). Replaces the first draft's "promised ready time". |
| **Conversation** | One exchange between a diner and the assistant, from the greeting to its end (BR-054). |
| **Default preparation duration** | The restaurant's standard number of minutes to prepare an order, used for the estimated pickup time (BR-022). Replaces the first draft's "lead time". |
| **Demonstration** | Showing the working prototype to the owner or to a restaurant. It involves no real customer and no real order. |
| **Diner** | The person ordering food for pickup. The brief also says "customer"; this document keeps "customer" for a restaurant that buys the product. |
| **Dietary label** | A restaurant-approved statement attached to a menu item, repeated exactly (BR-009). |
| **Estimated pickup time** | The pickup time shown before staff accept: confirmation time plus the default preparation duration (BR-022). |
| **Explicit confirmation** | A clearly affirmative reply to the latest read-back, with no change and no question (BR-051). |
| **Founder** | The product owner acting as operator of the prototype. |
| **Handover** | The assistant saying it cannot complete a request, keeping the cart, and offering the cart view and the phone number. In Stage A no person takes over. |
| **Interface** | A way of ordering: the cart view, or the chat. The brief's "channel". |
| **Line** | One item in a cart or order, with its options, note and quantity. |
| **Milestone** | One of the five increments A1 to A5 in which Stage A is delivered and accepted, preceded by A0 (section 10). |
| **Minimum demonstration** | The smallest part of Stage A that can be shown to a restaurant (section 10.5). |
| **Modifier group** | A set of options on an item, with a rule for how many must or may be chosen. |
| **Option** | One choice within a modifier group, with a price adjustment. |
| **Order** | A fixed copy of a confirmed cart, sent to the restaurant (BR-032). |
| **Order integrity** | I-1 to I-4 and I-7 all holding. A rule that must hold every time, not a rate. |
| **Ordering rules** | The product's fixed, authoritative logic for menu, prices, tax, availability, validation, totals, hours, pickup eligibility, order creation and status changes. The brief's "authoritative application logic". |
| **Ordering window** | The period in which an order can be confirmed (BR-023). |
| **Outcome** | How a conversation ended (BR-054). |
| **Overdue** | A mark on an order that has been pending for 60 seconds. Not a status (REQ-072). |
| **Pending** | Said of an order in `Submitted` status: staff have neither accepted nor rejected it. |
| **Pickup choice** | "As soon as possible", ‡ or a scheduled time the same day (BR-024). |
| **Preparation time** | The number of minutes staff choose when accepting an order. |
| **Queue** | The dashboard's list of orders. The active queue holds orders that are `Submitted`, `Accepted` or `Ready`. |
| **Read-back** | The assistant's presentation of the whole order and total, taken from the cart, before it asks for confirmation. |
| **Reminder** | A repeat of the audible alert for an order still pending (REQ-063). |
| **Review** | The cart view's presentation of the whole order and total before confirmation. Not the allergy review. |
| **Run** | One execution of the whole test set, giving one report. |
| **Scripted diner** | The automatic stand-in for a diner in an evaluation run (EVAL-002). |
| **Smoke set** | A quarter of the test set, at least one case of each kind, run between full runs (EVAL-004). |
| **Staff** | Whoever operates the dashboard for the restaurant. |
| **Test set** | The fixed, versioned collection of cases used to measure the assistant (EVAL-001). |
| **Tracking** | The diner's on-screen view of an order's status. |

## Appendix A — Deferred: simulated online payment

**Deferred — not Stage A; not to be implemented in Stage A.** The owner's decision of 2026-12-12 (D-2, Q-010): "Pay at pickup only for Stage A. Keep simulated online payment documented as deferred optional scope. Do not implement it during Stage A." The IDs below are kept and their priority is **Later**. They are outside every Stage A count, journey, coverage table, milestone and estimate. Each is condensed from the first draft and must be redrafted, with full acceptance criteria and a fresh conflict check, before it is ever approved — a real payment supplier's test mode behaves differently from a stand-in.

**Payment lifecycle, if the block is ever included.** Stage A's single state `Due at pickup` (section 2.3) is joined by:

| State | Meaning | Diner sees | Staff see |
|---|---|---|---|
| `Pending` | The diner confirmed and is in the simulated payment step. No order exists. | The payment step, labelled as a simulation | Nothing |
| `Failed` | Declined, or no answer within 30 seconds (provisional). No order exists. | "Payment did not go through", with retry and — if the restaurant allows — pay at pickup | Nothing |
| `Paid` | The simulated payment succeeded and the order was created | "Paid online (simulated)" | The order, marked paid |
| `Refunded` | The whole amount was returned. Terminal. | "Refunded (simulated)", with the reason | The order, marked refunded |

Permitted changes: `Pending` → `Paid` (the order is created in the same outcome); `Pending` → `Failed` (no order); `Failed` → `Pending` (the diner retries; the cart still passes REQ-024); `Paid` → `Refunded` (automatic, full amount, once).

| ID | Requirement (Priority: Later) | Key criteria, condensed | Traces |
|---|---|---|---|
| REQ-100 | **Restaurant payment setting.** The restaurant's settings shall state which payment methods are offered: pay at pickup only, online payment only, or the diner's choice (BR-060). | "Pay at pickup only" behaves exactly as Stage A. "Diner's choice": the review asks before confirming. "Online only": pay at pickup is not offered. | D-2, vision part 8; G-1 |
| REQ-101 | **Simulated payment step.** When paying online, the diner shall complete a payment step that is labelled as a simulation, uses test details only, and moves no money. | The step is reached on confirming the review, and no order exists yet. No real card details can be entered, stored or sent. Outcomes: succeeded, declined, no answer (BR-061). | D-2, OR-8; G-10 |
| REQ-102 | **Payment failure.** When a simulated payment is declined or gives no answer, the system shall tell the diner, create no order, keep the cart, and offer a retry — and pay at pickup if the restaurant allows it. | After a decline: no order, nothing on the dashboard, cart intact. No answer within 30 seconds (provisional): the same, and a late success is refunded. A successful retry gives one order, marked paid. | OR-8; G-10 |
| REQ-103 | **One confirmation, at most one payment.** One confirmation shall result in at most one successful payment and one order. | Pay activated 5 times in 2 seconds: one payment, one order. A reload during payment: the result is shown, no second payment. | OR-4, I-3; G-10 |
| REQ-104 | **Payment taken but order not created.** If a payment succeeds and the order cannot be created, the system shall either create the order or refund the payment, and tell the diner which. | Within 60 seconds (provisional) either the order exists and is on the dashboard, or the payment is `Refunded`. Afterwards no `Paid` payment exists without an order or a refund. | OR-9; G-10 |
| REQ-105 | **Refund when a paid order is rejected.** When staff reject a paid order, the system shall refund the full amount without the diner asking, and tell the diner. | Within 10 seconds (provisional) the payment is `Refunded` and tracking shows the rejection, the reason and "$31.18 refunded (simulated)". A pay-at-pickup order rejected: no refund. At most one refund, for the full amount; cancelling a paid order (REQ-071) refunds it the same way. | OR-10; G-10 |
| REQ-106 | **Payment status visible.** The diner and staff shall each see an order's payment state. | Diner: "Paid online (simulated)", "Pay at pickup: $31.18" or "Refunded (simulated)". Dashboard: paid, due at pickup, or refunded. A minimal form of M-3. | D-2, OR-8, OR-10; G-3 |
| REQ-107 | **Paying for an order placed by conversation.** The assistant shall never ask for or accept payment card details; when online payment applies, the diner shall be directed from the confirmed read-back to the payment step. | A typed card number is refused and not used. After a confirmed read-back the diner is directed to the payment step, and the order is created when the payment succeeds. Such an order counts as "submitted in conversation" (A-04). | D-2, brief §10, I-4; G-10 |

| ID | Business rule (deferred) | Basis |
|---|---|---|
| BR-060 | The restaurant's payment setting is one of: pay at pickup only; online payment only; diner's choice. The founder sets it. | A; D-2 option 3 |
| BR-061 | A simulated payment is for the order's total, uses test details only, and ends in one of: succeeded, declined, no answer within 30 seconds. An order paid online is created only after "succeeded". | A |
| BR-062 | A refund is automatic, for the full amount, and happens once: when a paid order is rejected or cancelled, or when a payment succeeded and no order could be created. There are no partial refunds. | OC in substance (OR-9, OR-10); detail: A |

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-12 | Initial draft of the Stage A requirements, from the approved product brief (sections 6a, 7, 8, 9, 13, 16) and the owner's instructions of 2026-12-12. 62 functional requirements (53 in the baseline; REQ-071 as a proposal; 8 in an optional payment block), 15 non-functional requirements, 37 business rules, 18 evaluation criteria. Conflicts and assumptions logged as Q-008…Q-015. | — |
| 2026-12-12 | Revised for the owner's decisions of 2026-12-12 on Q-008…Q-012 and Q-015, three business-rule decisions and five milestones. **Changed:** REQ-002, REQ-021…REQ-024, REQ-027, REQ-028, REQ-030, REQ-048, REQ-049, REQ-050, REQ-054, REQ-060, REQ-062, REQ-063, REQ-066…REQ-071 (REQ-071 now a requirement, Should), NFR-001, NFR-012, NFR-021, NFR-030, NFR-031, BR-007, BR-022…BR-026, BR-032, BR-040…BR-045, EVAL-001, EVAL-003, EVAL-004, EVAL-021, EVAL-030…EVAL-033, EVAL-040; the order lifecycle gains `Cancelled`. **Added:** REQ-031, REQ-033, REQ-034 (proposal), REQ-055, REQ-072, REQ-073, REQ-074; BR-027, BR-046…BR-049; EVAL-034; a milestone on every item; section 10 (milestones, boundary challenge, the main session's estimate, minimum demonstration, deferrable requirements); section 11 rebuilt (A-01…A-42); section 12 (contradictions). **Moved to Appendix A, priority Later, not Stage A:** REQ-100…REQ-107, BR-060…BR-062, the payment lifecycle. "Lead time" is now "default preparation duration"; "promised ready time" is now "confirmed pickup time". Stage A now has 61 functional requirements (57 Must, 4 Should), 15 non-functional, 39 business rules, 19 evaluation criteria. New questions Q-016…Q-020. Status remains Draft. | — |
