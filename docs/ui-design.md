# UI/UX design — first slice

| | |
|---|---|
| **Status** | Approved |
| **Owner** | `ux-designer` (first written by the main session) |
| **Approved by / on** | Product owner, 2026-12-13 |
| **Last changed** | 2026-12-13 |

The screens and interaction flows for the first slice: menu, cart, pickup choice, review,
confirmation, tracking, and the staff dashboard with its three actions
(`docs/architecture.md` section 5). It says what each screen shows, what each control
does, and how every state looks — loading, empty, error, changed, disconnected.

It decides nothing about data or rules. Every amount, time, choice and refusal comes from
the API (`docs/api.md`, approved); the screens show what they are given (ADR-0011 rule
6). Each screen cites the call that feeds it and the requirement it meets. Visual style —
colours, typeface, spacing — is the implementer's within the rules of section 9, and is
not specified here.

**Wording.** Text quoted from the requirements is used exactly and is marked ●. All
other wording here is a proposal the owner may change without changing the design.

**The first slice is for isolated development, demonstration and verification only.**
Until the connection indicator of A4 exists (REQ-065), a dashboard that has lost its
connection looks the same as a quiet one. A dashboard in that state must not be used to
receive real customer orders; connection visibility is a mandatory acceptance criterion
before any live restaurant pilot (UX-2; `docs/security.md` section 15).

**Nothing here has been built or tried on a device.** The layouts are reasoned from the
requirements and from general knowledge of Safari and Chrome; section 8 lists what the
foundations task and the first slice must confirm on the iPhone.

## 1. Screens and how they connect

```mermaid
flowchart LR
    M[Menu] -->|tap a dish| I[Item sheet]
    I -->|Add to order| M
    M -->|View order| C[Cart and pickup]
    C -->|Review order| R[Review]
    R -->|Confirm| O[Order: confirmation and tracking]
    R -->|changed or blocked| R
    R -->|Edit order| C
    O -->|Start a new order| M
    D[Dashboard: queue and order]
```

| Screen | Address | Who |
|---|---|---|
| Menu, with the item sheet | `/` | Diner |
| Cart and pickup | `/cart` | Diner |
| Review | `/review` | Diner |
| Order — confirmation, then tracking | `/orders/{number}` | Diner |
| Dashboard | `/staff` | Staff; never served on the phone link (`docs/security.md` section 15) |

Each screen has a real address, so the browser's back button and a reload do what a
person expects, and a reload of any screen re-reads its data (NFR-011, REQ-025.2). No
address contains a cart, a review or the cookie (ADR-0009 rule 3).

**On every screen:** the notice ● "Demonstration — not a real restaurant. No food will be
prepared." (NFR-020.1), as a fixed band at the top that does not scroll away on the
diner site.

## 2. Menu and item selection

*Feeds:* `GET /api/diner/menu`, `GET /api/diner/cart`. *Meets:* REQ-002.1–.2, REQ-003,
REQ-004.1, REQ-005.1; BR-009.

```
┌──────────────────────────────────────┐
│ Demonstration — not a real restaurant│
├──────────────────────────────────────┤
│ [Restaurant name]                    │
│ Curries · Breads · Drinks   ← jump   │
├──────────────────────────────────────┤
│ CURRIES                              │
│ Butter Chicken               $15.95  │
│ Tender chicken in a tomato…          │
│ Contains dairy · Contains nuts       │
│                                      │
│ Medu Vada                     $6.95  │
│ Unavailable                          │
├──────────────────────────────────────┤
│ View order · 3 items · $28.80     ▸  │  ← fixed bar; absent when the cart is empty
└──────────────────────────────────────┘
```

- One scrolling list, grouped by category, in the order the API gives. Category names at
  the top jump to their section.
- Each dish is one large tap target showing name, price, description and its dietary
  labels exactly as supplied. A dish with no labels shows none — no "free from" wording
  of any kind (REQ-002.2).
- An unavailable dish is shown, with the word ● "Unavailable" as text, and opens nothing
  (REQ-004.1). It is not hidden and not merely greyed (NFR-015.3).
- The bar at the bottom shows the cart's item count and subtotal from the latest cart
  read. It is how the diner reaches the cart.

**The item sheet** opens over the menu for the dish tapped.

```
┌──────────────────────────────────────┐
│ Butter Chicken                    ✕  │
│ Contains dairy · Contains nuts       │
│                                      │
│ Spice level — choose 1 (required)    │
│ ( ) Mild  ( ) Medium  ( ) Hot        │
│                                      │
│ Size — choose 1 (required)           │
│ ( ) Regular   ( ) Large  +$4.00      │
│                                      │
│ Extras — choose up to 2              │
│ [ ] Extra sauce +$1.50  [ ] …        │
│                                      │
│ Quantity   [ − ]  1  [ + ]           │
│                                      │
│ [ Add to order · $15.95 ]            │
└──────────────────────────────────────┘
```

- Each modifier group states its rule in words built from the API's `min_choices` and
  `max_choices`: "choose 1 (required)", "choose up to 2", "choose exactly 2". A
  single-choice group is radio buttons; a multiple-choice group is checkboxes.
- **Nothing is pre-selected.** There is no default spice level (BR-003).
- The price on the button comes from `POST /api/diner/quotes`, asked each time the
  selection changes and is complete enough to price. Until a required choice is made
  the button reads "Add to order" with no price — the page does not add up prices
  itself. A quote that arrives for a selection the diner has since changed is
  discarded: only the reply to the latest selection is shown.
- The sheet scrolls inside itself, with "Add to order" always visible at its foot.
- The category names wrap onto further lines at narrow widths; they never scroll
  sideways.
- Pressing "Add to order" sends `POST …/lines`. On `applied` the sheet closes and the
  bar updates. If no outcome arrives, the sheet closes and the cart is read and shown
  with "We couldn't tell whether Butter Chicken was added — check your order."; the add
  is not sent again (section 7). On `refused` the sheet stays open, the server's `message` is shown
  beside the group it names (`details.group_id`), and focus moves there — for example
  "Choose a spice level for Butter Chicken." (REQ-003.1).
- The quantity control is two buttons, not a typed field: no keyboard appears on the
  phone and nothing invalid can be typed. "+" stops at the limit the API supplies; the
  refusal `quantity_out_of_range` and its message (to phone for larger orders, REQ-010.3)
  is still handled, because another tab may have added the same dish.

## 3. Cart and the pickup choice

*Feeds:* `GET /api/diner/cart`; line, empty and pickup commands. *Meets:* REQ-011,
REQ-012, REQ-013.1–.5, REQ-021.1, REQ-005.1–.2.

```
┌──────────────────────────────────────┐
│ ‹ Menu            Your order         │
├──────────────────────────────────────┤
│ Butter Chicken               $15.95  │
│ Medium · Regular                     │
│ [ − ] 1 [ + ]     Change   Remove    │
│                                      │
│ Mango Lassi                   $4.95  │
│ No longer available                  │
│                   Remove             │
├──────────────────────────────────────┤
│ Subtotal                     $28.80  │
│ Tax                           $2.38  │
│ Total                        $31.18  │
├──────────────────────────────────────┤
│ Pickup time                          │
│ ( ) As soon as possible              │
│     Estimated pickup: about 6:20 pm  │
├──────────────────────────────────────┤
│ [ Review order ]                     │
│ Remove everything                    │
└──────────────────────────────────────┘
```

- Lines appear in the order they were added. "−" at quantity 1 removes the line
  (REQ-011.4). "Change" reopens the item sheet with the line's options, and saves with
  the change command; if the result merges with another line the cart simply shows the
  merged line (REQ-011.2).
- Every total is the server's. After each change the page shows the cart from that
  change's reply — one round trip (NFR-005).
- A line whose dish has become unavailable is marked in words ● "no longer available"
  and offers only "Remove" (REQ-005.2). The page does not remove it by itself
  (REQ-024.2: "only with the diner's agreement").
- **The pickup choice is explicit** (AP-1, approved). The one option, "As soon as
  possible", is shown **not selected**, with the estimate the API supplies. Choosing it
  sends the pickup command. It is a radio group even with one member, so that the
  scheduled times of A4 arrive as more options and not as a new step.
- "Review order" is always enabled while the cart has lines. Pressed with no pickup
  chosen, it does not navigate: it moves focus to the pickup group and shows "Choose a
  pickup time to continue." A disabled button would give no reason, to a sighted diner
  or to a screen reader.
- "Remove everything" asks once, inline — "Remove all items?" with "Remove all" and
  "Cancel" — because it cannot be undone. It follows the confirmation pattern of
  section 9.
- **Empty cart:** "Your order is empty." and a "Browse the menu" button; no totals
  block, no pickup block, no review button (REQ-012.2).

## 4. Review and confirmation

*Feeds:* `POST …/carts/{cart}/reviews` on arrival and on reload; `POST
…/reviews/{review}/confirm`. *Meets:* REQ-023, REQ-024.1, .2, .4, .5, REQ-025, REQ-026,
REQ-030.1, REQ-031.1.

```
┌──────────────────────────────────────┐
│ ‹ Edit order      Review your order  │
├──────────────────────────────────────┤
│ 1 × Butter Chicken           $15.95  │
│     Medium · Regular                 │
│ 2 × Garlic Naan               $7.90  │
│ 1 × Mango Lassi               $4.95  │
├──────────────────────────────────────┤
│ Subtotal $28.80 · Tax $2.38          │
│ Total                        $31.18  │
│ Estimated pickup: about 6:20 pm      │
│ Pay at pickup: $31.18                │
├──────────────────────────────────────┤
│ [ Confirm order · $31.18 ]           │
└──────────────────────────────────────┘
```

- The screen shows the stored review exactly as returned: nothing on it is recalculated
  or re-read from the cart. It has no controls that change the order; "Edit order"
  goes back to the cart.
- ● "Estimated pickup: about 6:20 pm" and ● "Pay at pickup: $31.18" (REQ-023.1,
  REQ-030.1). No name or phone number in the first slice (AS-1).
- The confirm button exists only when the review says `confirmable`. Otherwise the
  screen shows, in its place, what is in the way, one line per blocking reason, each
  with the way to fix it:

| Blocking reason | Shown | Control |
|---|---|---|
| `cart_empty` | "Your order is empty." | Browse the menu |
| `pickup_choice_missing` | "Choose a pickup time." | Back to your order |
| `line_unavailable` | "Mango Lassi is no longer available." — the line is marked | Remove Mango Lassi |

**After pressing Confirm** the button is replaced at once by "Sending your order…" and
cannot be pressed again (section 7). Then, by outcome:

| Outcome | What the diner sees |
|---|---|
| `created` (first time or a repeat) | The order screen (section 5). The review screen is replaced in the browser's history, so "back" does not return to a confirm button |
| `changed` | The same screen, now showing the **new** review, with a panel at the top: "Your order changed since you reviewed it — nothing has been sent yet." and one line per difference (below). The button reads "Confirm order · $31.83" |
| `refused`, `review_not_confirmable` | The same screen with the blocking reasons, as above |
| `stale`, `cart_submitted` | The order screen for that order: it was already sent |
| No outcome — a fault, a timeout, no reply | "We couldn't tell whether your order was sent. Checking…" — the page reads the orders list; if the order is there it shows it, otherwise it returns to this review with "Your order was not sent. Please try again." It never resends by itself (`docs/api.md` section 3) |

| Difference | Line shown in the panel |
|---|---|
| `price_changed` | "Garlic Naan is now $4.25 (was $3.95)." |
| `line_unavailable` | "Mango Lassi is no longer available." with "Remove Mango Lassi"; no confirm button until it is removed |
| `cart_changed` | "Your order was changed in another window." |
| `superseded` | No line of its own; the newer review is simply what is shown |
| A kind this page does not know | "Your order changed." (`docs/api.md` section 9) |

The panel is announced to a screen reader and receives focus. The diner must press
Confirm again on the new review: a changed total is never confirmed by an earlier press
(REQ-024.1). "Remove Mango Lassi" sends the remove command and then builds a new review,
which shows $25.82 (REQ-024.2).

## 5. Order confirmation and tracking

*Feeds:* `GET /api/diner/orders/{number}`, re-read on each stamp change. *Meets:*
REQ-027, REQ-028.2, .4, .5, REQ-031.1–.3, REQ-025.2, .5.

One screen serves as the confirmation and, from then on, as tracking: reloading it or
returning to the site shows the order as it now stands.

```
┌──────────────────────────────────────┐
│ Order 1042                           │
│ Order sent — waiting for the         │
│ restaurant to accept.                │
│ Estimated pickup: about 6:20 pm      │
│                                      │
│ ● Sent  ○ Accepted  ○ Ready  ○ Collected
├──────────────────────────────────────┤
│ 1 × Butter Chicken  …        $15.95  │
│ …                                    │
│ Total                        $31.18  │
│ Pay at pickup: $31.18                │
├──────────────────────────────────────┤
│ [ Start a new order ]                │
└──────────────────────────────────────┘
```

| Status | Headline ● (requirements §2.2) | Pickup line |
|---|---|---|
| `submitted` | "Order sent — waiting for the restaurant to accept." | ● "Estimated pickup: about 6:20 pm" |
| `accepted` | "Accepted — pickup confirmed for 6:25 pm" | The time is in the headline; no second line |
| `ready` | "Ready for pickup" | "Pickup confirmed for 6:25 pm" (proposed wording) |
| `collected` | "Collected" | — |
| `rejected`, `cancelled` | Not reachable in the first slice. If one arrives, the status word and the restaurant's phone number are shown plainly; the full wording comes with REQ-068 | — |

- The word "confirmed" appears nowhere before the status is `accepted`, and the first
  screen never says the restaurant has accepted (REQ-027.2, REQ-031.3).
- The four steps are words with a marker, not colour alone, stacked one above another
  when they do not fit on one line; the current one is also
  stated in the headline (NFR-015.3).
- A status change arrives without reloading: the headline changes and is announced
  politely to a screen reader (NFR-003).
- "Start a new order" goes to the menu; the cart is already a new, empty one
  (REQ-025.5). The menu shows a "Your orders" link whenever this browser has an order,
  so a diner who leaves the screen can find it again (REQ-028.5).
- An order number that is not this browser's shows "We can't find that order." — the
  same for one that does not exist (ADR-0009 rule 5).

## 6. Staff dashboard

*Feeds:* `GET /api/staff/orders`, re-read on each stamp change; the three staff actions.
*Meets:* REQ-060.1–.3, .5, REQ-062, REQ-064, REQ-067.1, .2, .4, REQ-069, REQ-031;
NFR-010.3.

Designed for a laptop and to work in a 1024 × 768 window with no sideways scrolling.

```
┌───────────────────────────────────────────────────────────────────────┐
│ Demonstration — not a real restaurant        Sound: on · Test sound   │
├──────────────────────────────┬────────────────────────────────────────┤
│ NEW — needs action (1)       │ Order 1042 · Cart · sent 6:00 pm       │
│ ▌1042  6:00 pm  waiting 0:42 │ NEW — waiting 0:42                     │
│   $31.18 · Est. 6:20 pm      │ Estimated pickup: about 6:20 pm        │
│                              │                                        │
│ IN PROGRESS (2)              │ 1 × Butter Chicken — Medium, Regular   │
│  1041  Accepted  6:15 pm     │ 2 × Garlic Naan                        │
│  1039  Ready     6:05 pm     │ 1 × Mango Lassi                        │
│                              │ Subtotal $28.80 · Tax $2.38            │
│                              │ Pay at pickup — $31.18 due             │
│                              │                                        │
│                              │ Ready in: [10][15][20][30][45][60] min │
│                              │ [ Accept order ]                       │
└──────────────────────────────┴────────────────────────────────────────┘
```

- **Left: the queue.** `submitted` orders first, oldest first, under the heading "New —
  needs action"; then the rest (REQ-060.3). Each row: order number, interface, time
  sent, how long it has waited, total, and the pickup time with its label — "Est." or
  "Confirmed" in words (REQ-031). The waiting time is counted from the order's sent
  time and the clock in the latest tick, never the laptop's own clock (ADR-0010 rule 4).
- **Right: the selected order**, with every line, options and quantities, the amounts
  and ● "Pay at pickup — $31.18 due" (REQ-060.2). When nothing is selected, the oldest
  new order is shown. A new order arriving never changes which order is open: staff
  may be reading another.
- **Only the actions the API lists are offered** — one per status.

| Status | Control | Behaviour |
|---|---|---|
| `submitted` | The preparation times the API supplies, as six buttons, then "Accept order" | Nothing is pre-selected. "Accept order" pressed with no time chosen moves focus to the times and says "Choose a preparation time." (REQ-067.2). Choosing a time and pressing Accept is the two-step that prevents an accidental accept |
| `accepted` | "Mark ready" | Pressing it shows, in its place, "Mark order 1041 ready? The customer will be told to come." with "Confirm ready" and "Cancel". Nothing is sent until "Confirm ready" is pressed (UX-1) |
| `ready` | "Mark collected" | The same, with "Mark order 1039 collected?", "Confirm collected" and "Cancel". The order then leaves the queue (REQ-069.2) |

- **An inline confirmation has no countdown.** It stays until staff press Confirm or
  Cancel, select another order, or the order itself changes. If a re-read shows the
  order's status has moved on while a confirmation — or a chosen preparation time — is
  displayed, it is dismissed, the actions are redrawn from the API's list, and the pane
  says "This order was already updated."
- **If the open order leaves the queue** — collected from another window — the pane says
  "Order 1039 was collected." and then shows what it shows when nothing is selected.
- After `applied` the open order shows its new status and the confirmed time, "Pickup confirmed for 6:25 pm".
  After `not_applied` it shows the order as it now stands and "This order was already
  updated." — no error styling: nothing went wrong (REQ-067.4, REQ-069.5).
- **A new order** is marked in words, "New — needs action", with a bar at the row's
  edge, and the alert sounds once (REQ-062.1, .3). The mark stays until staff accept.
- **Sound.** A browser will not play sound until the person has pressed something on
  the page. So the dashboard opens with a prominent warning ● "Sound is off: alerts
  will not be heard" and a button "Turn sound on"; pressing it plays the alert once as
  proof and changes the header to "Sound: on · Test sound" (REQ-064.1, .2). If an alert
  later fails to play, the warning returns and the order is still marked (REQ-064.3).
  If the proof sound itself cannot be played, the warning stays. **Sound is off again
  after every reload of the page**, including the reload a new build causes (section
  7): the warning is shown again and must be answered again. In the first slice nothing
  else draws attention to it.
- Reminders, the overdue mark and the "Not connected" indicator are A4's (REQ-063,
  REQ-072, REQ-065) and are not on this screen yet; section 7 says what the first slice
  does when the connection drops.

**Empty queue:** "No active orders. New orders appear here and sound an alert."

## 7. States every screen handles

| State | Diner screens | Dashboard |
|---|---|---|
| **Loading** — the first read has not returned | The page frame and notice at once; a plain "Loading the menu…" in the content area. No blank screen (NFR-005: the menu within 3 seconds) | The frame and the sound warning at once; "Loading orders…" |
| **Empty** | Cart: section 3. No orders: the "Your orders" link is absent | Section 6 |
| **Refused by a rule** (422) | The server's message, in place, beside what it concerns; the screen stays as it was | Not reachable for the three actions |
| **No longer what you were shown** (409) | Review: section 4. Cart command on a submitted cart: go to that order | "This order was already updated." |
| **Not found** (404) | "We can't find that." with a link to the menu | The order is dropped from the queue on the next read |
| **A fault, a timeout, or no reply to a change** | "Something went wrong and we couldn't tell whether that was saved. Checking…" — then the authoritative cart or order is read and shown. **The change is never sent again automatically**; an add above all, which would double the quantity (`docs/api.md` section 3). If the read also fails: "We can't reach the restaurant's ordering system. Check your connection and try again." with a "Try again" button that repeats the *read* | The same rule: the queue is read again and shown; the action is not resent |
| **A read fails** | The last data stays on screen, marked "This may be out of date." with "Try again" | The same, in the header |
| **Disconnected** — no tick for 5 seconds | First slice: nothing is announced; controls keep working and each reply is authoritative. See UX-2 | First slice: see UX-2 |
| **Reconnected, or the tab shown again** | Everything on screen is read again, silently; a status that changed meanwhile is announced as any change is | The queue is read again; an order not seen before is marked new and the alert sounds once, however many arrived |
| **A new build is running** | The page reloads itself at a moment when no change is in flight | The same; the sound warning then shows again (section 6) |
| **A restored page** — reached by "back" or "forward", in either browser | Its data is read again before any control is enabled, and any "Sending…" state it was left in is cleared | The same |

**One press, one action.** From the press until its outcome, the control that was pressed
is replaced by a "Sending…" state that cannot be pressed, and no other change control on
the screen is enabled. This is for the person's benefit only — the server already makes
a second confirmation or a second accept harmless (ADR-0008 rules 4 and 7); it is what
stops a second *add*, which the server cannot tell from an intended one. The same applies
to the keyboard: holding Enter does not repeat a press. Presses made while a change is
in flight are discarded, not queued — two quick taps on "−" at quantity 2 leave one, and
do not remove the line.

**Messages for errors.** For an outcome, the page shows the server's `message`. For a
problem — a fault, a timeout, an unreachable server — the page shows its own wording
from the table above, never the problem's technical text, followed by the reference the
founder can search the log for: "Reference: f3b1c2d4" (`docs/api.md` section 3). Errors
are announced to a screen reader and do not disappear by themselves.

## 8. Mobile Safari — design rules, and what must be confirmed on the iPhone

| Rule | Why |
|---|---|
| Laid out for 360 pixels wide first; one column; no sideways scrolling | NFR-010.1 |
| Every tap target at least 44 × 44 points, with space between "Change" and "Remove" | Fingers; accidental removal |
| No behaviour depends on hover | A phone has none |
| No typed input in the first slice; quantity is two buttons | No on-screen keyboard to cover the page, and no automatic zoom on focus |
| The bottom bar and the confirm button sit above the phone's home indicator, using the browser's safe-area inset, and layouts use the viewport height that accounts for Safari's moving toolbars | Otherwise a fixed bar is covered or jumps |
| No feature that a browser offers only over HTTPS — clipboard, notifications, background workers | The phone reaches the site over plain HTTP (architecture §8.3) |
| A page restored from Safari's back-forward cache re-reads its data | Otherwise "back" from the order screen could show a stale cart with a live confirm button |
| The site is not offered as a home-screen app, and trial participants use a private window | A home-screen app keeps a separate cookie store; ADR-0009 rule 9 |

**To confirm on the iPhone, not assumed:** that the fixed bar and the sheet behave with
Safari's toolbars at 360 pixels; that the live-update connection survives the screen
locking and re-reads on unlock; that a page restored by "back" re-reads; and the cookie
persistence item already recorded in `docs/api.md` section 2.

## 9. Accessibility

NFR-015 applies to each screen as it is first built.

- **Keyboard alone** (NFR-015.1): every control is reachable in reading order and shows
  a visible focus ring. The item sheet takes focus when it opens, keeps it inside while
  open, closes on Escape, and returns focus to the dish that opened it.
- **Labels** (NFR-015.2): a modifier group is a labelled group whose label includes its
  rule ("Spice level, choose 1, required"); quantity buttons are named "Increase
  quantity of Butter Chicken"; "Remove" names its dish.
- **Not by colour alone** (NFR-015.3): unavailable, new, the order's status, the sound
  state and the pickup label are all words. Text contrast is at least 4.5 to 1.
- **Announcements:** a cart change announces the new total; a refusal is announced and
  focused; the review's "your order changed" panel is announced and focused; a status
  change on tracking is announced politely. The dashboard's audible alert always has
  its visible mark (REQ-062.3).
- **Inline confirmations** ("Remove all items?", "Mark order 1041 ready?"): the question
  replaces the button and is announced; focus moves to the confirming button; "Cancel"
  and the Escape key dismiss it and return focus to the original button; both buttons
  are full-size targets with space between them. The confirming button names the action
  ("Confirm ready"), never just "Yes" or "OK".
- **No time limits.** Nothing on either site expires while it is open — an inline
  confirmation included; a review that
  has gone stale is handled when Confirm is pressed, not by a countdown.
- An automated accessibility check runs on the diner pages with the slice (NFR-015.4).

## 10. Decisions, and assumptions

| ID | Decision | Options | Outcome |
|---|---|---|---|
| UX-1 | **Confirmation for "Mark ready" and "Mark collected".** | — | **Decided by the owner, 2026-12-13:** explicit inline confirmation with a clear Cancel; no countdown; a stale confirmation is dismissed and the actions refreshed when the order's state changes (section 6) |
| UX-2 | **What the first slice shows when live updates stop.** | — | **Decided by the owner, 2026-12-13:** the indicator stays in A4 (REQ-065). The first slice is suitable only for isolated development, demonstration and verification, and connection visibility is a mandatory acceptance criterion before a live restaurant pilot (stated at the head of this document; `docs/security.md` section 15). The indicator's design: a header band "Not connected — orders may be missing", in words, replacing "Sound: on" until ticks return |
| UX-3 | **Where the pickup choice sits** | — | **Decided by the owner, 2026-12-13:** on the cart screen. The review presents the authoritative review with no controls that change the order |

**Assumptions.**

- UA-1: wording not marked ● is provisional and the owner's to change (as A-69).
- UA-2: there is no separate "order confirmed" page; the order screen in its first state
  is the confirmation (REQ-027).
- UA-3: the dashboard shows one order at a time beside the queue. With about ten active
  orders (REQ-060.4) this fits 1024 × 768; it is revisited if a busy trial shows staff
  needing several open at once.
- UA-4: visual design is left to the implementer within sections 8 and 9. If the owner
  wants a designed look, that is a separate piece of work before the slice's task plan.

**For other documents once this is approved:** the first slice's task plan cites these
sections for each screen; `docs/architecture.md` section 8.4 takes the on-device checks
of section 8.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft for the first slice, written by the main session (no existing subagent covers interface design). | — |
| 2026-12-13 | **Approved**, with the owner's refinements: UX-1 inline confirmation with Cancel and no countdown, dismissed when the order's state changes; UX-2 first slice limited to isolated use, connection visibility mandatory before a pilot; UX-3 as drafted. Corrections from the focused consistency review: a late quote is discarded; presses during a change are discarded, not queued; what the item sheet does when an add's outcome is unknown; restored pages re-read and clear "Sending…" in both browsers; the confirmation pattern for assistive technology; category names and status steps wrap; the sheet scrolls with its button visible; sound is off after every reload; how a problem is worded, with its reference; the open order leaving the queue. No first-slice feature added. Ownership passes to `ux-designer`. | Product owner, 2026-12-13 |
