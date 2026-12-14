# API contract — first slice

| | |
|---|---|
| **Status** | Approved |
| **Owner** | Claude (main session) |
| **Approved by / on** | Product owner, 2026-12-13 |
| **Last changed** | 2026-12-13 |

The exact requests and replies between the browser screens and the backend for the first
slice — menu, cart, review, confirmation, dashboard, staff acknowledgement
(`docs/architecture.md` section 5). The **style** is decided in ADR-0011 and is not
argued again here; browser identity is ADR-0009's, live updates ADR-0010's, what is
stored `docs/data-model.md`'s, and the protections `docs/security.md`'s. This document
fixes names, fields, outcome codes and status codes.

Later slices add to it: the note, allergy declaration and contact details (next slice);
hours, rejection, finished orders, the tax-rate change (widening); the chat group (A3);
cancellation and scheduled pickup (A4). Section 9 lists what each will add, so that
nothing here has to be reshaped.

Founder commands — a price or availability change, the reset, the integrity check — are
run from the terminal (NFR-031; A-22) and are **not** part of this API.

## 1. Conventions

**Addresses.** Everything is under `/api`, in groups that match the adapters (ADR-0011
rule 1): `/api/diner`, `/api/staff`, `/api/stream`. The restaurant never appears in an
address (ADR-0007).

**Identifiers.** A cart, a line and a review are named by the identifier the server gave
them. An order is named by its order number, resolved within the configured restaurant
(ADR-0011 rule 3). All are integers in JSON. No identifier grants anything: every diner
request is checked against the browser's cookie (section 2).

**Reads and changes.** A read is a `GET` and changes nothing — except the first read of a
cart, which starts one (ADR-0009 rule 4). A change is a `POST` with the header
`Content-Type: application/json` and a JSON object as its body, `{}` when the command
takes no arguments (ADR-0011 rule 9).

**Money** is an integer number of cents in a field ending `_cents`. No request contains
an amount (ADR-0011 rule 6). The page formats cents for display (1595 → "$15.95") and
does no other arithmetic.

**Times.** Every time is an object with the exact moment and the restaurant's own
rendering, so a device set to another time zone cannot show a wrong one (REQ-021.5):

```json
{ "at": "2026-12-12T18:20:00-08:00", "local": "6:20 pm" }
```

**The change stamp.** Every read and every outcome carries `"stamp"`, an opaque string; a
problem (section 3) carries none. A page never interprets a stamp.

- *What the page keeps.* For each thing it shows — the menu, the cart, an order, the
  queue — the page keeps the stamp of the reply that last supplied that whole thing, and
  re-reads each one whose stamp differs from a tick's (ADR-0010 rule 3, made exact for a
  page that shows more than one read; section 7).
- *What a change reply replaces.* Only the stamp of what it carries whole: a cart
  command's reply, the cart; a confirmation, the order (the cart is read again); a staff
  action carries one order, so the queue's stamp stays and the next tick causes the
  re-read. Otherwise a reply could carry a stamp that already counts an order the page
  has not been shown.
- *Order on the server.* For a read: the stamp, then the data. For a change, and for the
  cart read when it starts a cart: the write, then the stamp, then the data in the
  reply, sent only after the commit. A stamp is never computed after the data it travels
  with (`docs/data-model.md` section 6.7).
- *Format.* A hash of the ingredients of data model section 6.7 joined in a fixed order,
  so that a diner's browser cannot read the restaurant's count of order events from it.
  A diner with no open cart has no cart part; the diner stream never starts a cart.

**Lines** of a cart, a review and an order are listed in the order they were added.

**Field names** are `snake_case`. A field that does not apply is absent, not `null`,
unless stated.

## 2. The browser cookie

ADR-0009 decides the mechanism; `docs/data-model.md` section 10.2 the fingerprint. Fixed
here:

| | |
|---|---|
| Name | `diner_token` |
| Value | 32 bytes from the operating system's secure source, written as 43 characters of URL-safe base64 without padding |
| Attributes | `HttpOnly; SameSite=Lax; Path=/; Max-Age=604800` (7 days, sent again on every diner reply so it renews); no `Domain`; no `Secure` in Stage A (ADR-0009 rule 2). **Omitting `Secure` is permitted only in the isolated local and iPhone-check environment of NFR-033; any deployment beyond it uses HTTPS and `Secure` cookies** (`docs/security.md` section 5, T2) |
| Holder key | The SHA-256 of the cookie value's 43 ASCII bytes, as 64 lowercase hexadecimal characters |
| Set by | Any `/api/diner` request and the diner stream, when the request carries no valid cookie. A value that is not 43 characters of that alphabet is treated as absent |

Staff requests neither read nor set it (ADR-0009 rule 7).

**On the phone check.** The attributes work over plain HTTP at the phone-link address,
which is why `Secure` is absent (ADR-0009 rule 2). A cookie belongs to the exact host, so
the Mac's browser at the loopback address and the iPhone at the phone-link address are
two browsers with two carts — as intended. **Foundations verification item:** that Safari on the iPhone keeps a server-set,
`HttpOnly` cookie for the stated lifetime — confirmed in the foundations task with the
rest of the phone check, not assumed.

**When the cookie is gone** — expired after seven days without a visit, cleared, or a
private window closed. The next request is a new browser: a new token and a new empty
cart. Nothing on the server expires or is deleted (ADR-0009 rule 1): the earlier cart
and every order made from that browser stay in the database, stay on the dashboard,
keep moving through their statuses, and remain retrievable by the founder by order
number (NFR-030.3). What is lost is only that browser's own view of them — REQ-028.5
asks for 24 hours. Tracking an order from anywhere else is not in Stage A
(`docs/security.md` section 6).

## 3. Outcomes, errors and status codes

ADR-0011 separates an *expected outcome* (the ordering rules working) from an *error*
(what should not happen), and the owner's direction on accepting it was to preserve
"meaningful HTTP status codes and structured error responses". The mapping:

| Kind | HTTP status | Body |
|---|---|---|
| A read succeeded | 200 | The thing read |
| A change was applied; a selection was priced | 200 | An outcome |
| An order was created | 201 | An outcome |
| **Refused by an ordering rule** — the request was understood and the rules say no | 422 | An outcome |
| **No longer what you were shown** — the target has moved on since the page last read it | 409 | An outcome, carrying the current state |
| Malformed request — a defect in the page | 400 | A problem |
| The body is larger than the limit | 413 | A problem |
| The body is not declared as JSON | 415 | A problem |
| No such cart, line, review or order — or not this browser's (indistinguishable); no such address | 404 | A problem |
| The address exists but not with that method | 405 | A problem |
| The `Host` header is not the product's address | 400 | A problem |
| A fault — anything unexpected, including a database error that signals a defect: a refused constraint, the status trigger refusing, a detected deadlock | 500 | A problem |
| The database cannot be reached; a database timeout | 503 | A problem |

**An outcome** is the same object the conversation adapter will receive from the same
engine command (BR-055):

```json
{
  "outcome": "refused",
  "code": "required_choice_missing",
  "message": "Choose a spice level for Butter Chicken.",
  "details": { "group_id": 3, "group_name": "Spice level" },
  "stamp": "…"
}
```

`outcome` is one of the values listed with each command. `code` is present whenever
`outcome` is not a success, is stable, and is what page code tests; `message` is a plain
sentence for the person and is never parsed. The page decides what to do from `outcome`
and `code` alone — the HTTP status agrees with them and adds nothing.

**A problem** follows RFC 9457, served as `application/problem+json`:

```json
{
  "type": "about:blank",
  "title": "Not found",
  "status": 404,
  "code": "not_found",
  "request_id": "f3b1c2d4"
}
```

It carries no stack trace, SQL, constraint detail or path (`docs/security.md` section 8,
item 5). `request_id` is also returned in the header `X-Request-Id` on every reply and is
the value the founder searches the log for. Problem codes: `malformed_request`,
`request_too_large`, `unsupported_media_type`, `not_found`, `method_not_allowed`,
`host_not_allowed`, `fault`, `unavailable`.

**Every error has this one shape** — including an unknown address, a wrong method and an
unhandled exception, for which the framework's own replies are replaced. The streams
answer with a problem when they refuse to open.

**Sign-in errors.** Stage A has no sign-in, so no reply is 401 or 403. "Not yours" is
answered 404 `not_found`, deliberately indistinguishable from "does not exist" (ADR-0009
rule 5). The codes `unauthenticated` (401) and `forbidden` (403) are reserved for the
staff sign-in that external deployment requires (NFR-033; `docs/security.md` T2) and
will use this same shape; nothing is built for them.

**When no outcome arrives.** A 500, a 503 or no reply at all to a change means the page
does not know whether the change was saved. The page never sends a change again by
itself — an add above all, which is not idempotent (accepted for Stage A, consistent with ADR-0008). It reads again — the cart after a cart command, the orders list after a
confirmation, the queue after a staff action — shows the result, and enables its
controls only once that read has succeeded. The person then decides (section 5, "A
repeated command").

*A note for the implementer.* FastAPI answers a body that fails its model with 422 by
default. Here that case is `malformed_request`, 400 — 422 is kept for the ordering rules —
so the default handler is replaced. A malformed-request problem names the field and
never repeats what was sent (`docs/security.md`, rule A-3).

**Limits.** A request body larger than 16 KB is refused as `request_too_large` before it
is read. The first slice has no text field. *Recorded for the next slice:* over-limit
allergy text has a ceiling of 10,000 characters (`docs/data-model.md`, DM-5).

## 4. Diner — reads

### `GET /api/diner/menu` — REQ-002, REQ-004.1, REQ-005; BR-001, BR-008, BR-009

```json
{
  "restaurant": { "name": "…", "phone": "2095550100", "time_zone": "America/Los_Angeles" },
  "categories": [
    { "id": 1, "name": "Curries",
      "items": [
        { "id": 12, "name": "Butter Chicken", "description": "…",
          "base_price_cents": 1595, "available": true,
          "dietary_labels": ["Contains dairy", "Contains nuts"],
          "modifier_groups": [
            { "id": 3, "name": "Spice level", "min_choices": 1, "max_choices": 1,
              "options": [ { "id": 31, "name": "Mild", "price_adjustment_cents": 0 } ] }
          ] }
      ] }
  ],
  "stamp": "…"
}
```

Categories, items, groups and options are in presentation order (data model DM-9). An
unavailable item is present with `"available": false` — shown, never hidden (REQ-004.1).
`dietary_labels` holds the approved wording exactly, and is an empty list for an item
with none; the page adds no wording of its own (REQ-002.2; BR-009). `min_choices` of 1 or
more means required (BR-002). The page may use the minimum and maximum to guide a
selection, but only a quote or an add decides (ADR-0011 rule 6).

### `GET /api/diner/cart` — REQ-013, REQ-005.1–.2, REQ-025.5; NFR-011

Returns the browser's open cart, starting an empty one if there is none.

```json
{
  "cart_id": 81,
  "lines": [
    { "line_id": 501, "item_id": 12, "item_name": "Butter Chicken", "quantity": 1,
      "options": [ { "option_id": 32, "group_name": "Spice level", "option_name": "Medium", "price_adjustment_cents": 0 } ],
      "unit_price_cents": 1595, "line_total_cents": 1595, "available": true }
  ],
  "subtotal_cents": 2880, "tax_cents": 238, "total_cents": 3118,
  "pickup": { "kind": "asap" },
  "pickup_options": [ { "kind": "asap", "estimated": { "at": "…", "local": "6:20 pm" } } ],
  "limits": { "max_quantity_per_line": 20 },
  "stamp": "…"
}
```

Every amount is priced by the engine from the menu as it is now, so a price change shows
the next time the cart is read (REQ-005.1). A line whose item has become unavailable has
`"available": false` (REQ-005.2). An empty cart has no lines and totals of 0
(REQ-012.2). `pickup` is absent until the diner has chosen; `pickup_options` lists what
may be chosen now — in the first slice always the one entry (REQ-021.1). No tip, fee or
discount field exists (REQ-013.4).

### `GET /api/diner/orders` and `GET /api/diner/orders/{number}` — REQ-027, REQ-028, REQ-031; BR-031, BR-032

The list holds this browser's orders, newest first, each as `{ "number", "status",
"submitted", "total_cents" }`. It is how a page reloaded after confirming finds its order
(REQ-025.2). One order:

```json
{
  "number": 1042, "status": "submitted", "interface": "cart",
  "submitted": { "at": "…", "local": "6:00 pm" },
  "lines": [ { "item_name": "Garlic Naan", "quantity": 2, "options": [],
               "unit_price_cents": 395, "line_total_cents": 790 } ],
  "subtotal_cents": 2880, "tax_cents": 238, "total_cents": 3118,
  "payment": "due_at_pickup",
  "pickup": { "kind": "asap", "label": "estimated", "time": { "at": "…", "local": "6:20 pm" } },
  "restaurant_phone": "2095550100",
  "stamp": "…"
}
```

`status` is one of `submitted`, `accepted`, `ready`, `collected`, `rejected`,
`cancelled` (BR-040); the page maps each to the approved wording of the requirements
(REQ-027.1: "Order sent — waiting for the restaurant to accept"). `pickup.label` is
`estimated` until staff accept and `confirmed` from then (REQ-031.1–.3); on a confirmed
order `pickup.estimate` also carries the earlier estimate, so the page can say when the
confirmed time is later (REQ-031.7, arriving with tracking detail). The amounts are the
order's own fixed copy and never change (BR-032). An order of another browser, or a
number that does not exist, is `not_found` (ADR-0009 rule 5).

## 5. Diner — changes

Every address below that names a cart, line or review is `not_found` unless the browser
holds it: the cart must be held by this browser's key, a line must belong to the cart
named with it, and a review must be of a cart this browser holds. A cart command —
building a review included — on a cart that has already become an order answers 409,
`"outcome": "stale"`, `"code": "cart_submitted"`, with `details.order_number`. The
refused command is not applied to the new cart; the page reads the cart again and gets
the new empty one (ADR-0009 rule 6; REQ-025.5).

On success every cart command returns `"outcome": "applied"` and the whole cart as
`GET /api/diner/cart` returns it, under `"cart"`, so the page shows the new totals from
one reply (NFR-005).

| Command | Body | Requirements |
|---|---|---|
| `POST /api/diner/quotes` | `{ "item_id", "option_ids": [], "quantity" }` | REQ-003.2; ADR-0011 rule 6 |
| `POST /api/diner/carts/{cart}/lines` | `{ "item_id", "option_ids": [], "quantity" }` | REQ-003, REQ-004.1, REQ-010.1–.3; BR-002…BR-006 |
| `POST /api/diner/carts/{cart}/lines/{line}/change` | `{ "option_ids": [], "quantity" }` — either or both | REQ-011 |
| `POST /api/diner/carts/{cart}/lines/{line}/remove` | `{}` | REQ-012.1 |
| `POST /api/diner/carts/{cart}/empty` | `{}` | REQ-012 |
| `POST /api/diner/carts/{cart}/pickup` | `{ "kind": "asap" }` | REQ-021.1; BR-024 |
| `POST /api/diner/carts/{cart}/reviews` | `{}` | REQ-023; ADR-0008 rule 3 |
| `POST /api/diner/reviews/{review}/confirm` | `{}` | REQ-024, REQ-025, REQ-026; ADR-0008 rules 4 to 6 |

**A quote** stores nothing. It answers `"outcome": "priced"` with `unit_price_cents` and
`line_total_cents`, or a refusal from the table below.

**Adding** an item identical to an existing line raises that line's quantity (BR-006);
**changing** a line so that it equals another merges the two, and a quantity of 0 removes
the line (REQ-011.2, .4). A refused change leaves the line as it was (REQ-011.3).

**Refusals** — 422, `"outcome": "refused"`:

| `code` | When | `details` |
|---|---|---|
| `required_choice_missing` | A group's minimum is not met (REQ-003.1, .4) | `group_id`, `group_name`, `min_choices` |
| `too_many_choices` | A group's maximum is exceeded (REQ-003.3) | `group_id`, `group_name`, `max_choices` |
| `option_repeated` | The same option twice (REQ-003.5) | `option_id` |
| `option_not_offered` | An option the item does not offer | `option_id` |
| `item_unavailable` | The item is unavailable (REQ-004.1) | `item_id`, `item_name` |
| `item_not_on_menu` | No such item — for example a page left open across a reset | `item_id` |
| `quantity_out_of_range` | Below 1 on an add or a quote, or above the limit — counted after merging with an identical line; the message tells the diner to phone for larger orders (REQ-010.3; BR-005) | `max_quantity`, `restaurant_phone` |
| `pickup_not_available` | A pickup kind not in `pickup_options` | — |

### Building a review

Returns `"outcome": "reviewed"` and the stored review. When nothing has changed since
the latest review, that one is returned and no new one is stored (ADR-0008 rule 3) — so
a reloaded review page simply asks again.

```json
{
  "outcome": "reviewed",
  "review": {
    "review_id": 9001,
    "lines": [ "… as a cart's lines, each with \"available\" …" ],
    "subtotal_cents": 2880, "tax_cents": 238, "total_cents": 3118,
    "payment": "due_at_pickup",
    "pickup": { "kind": "asap", "label": "estimated", "time": { "at": "…", "local": "6:20 pm" } },
    "confirmable": true,
    "blocking_reasons": []
  },
  "stamp": "…"
}
```

A review that cannot be confirmed is still a success (200): `"confirmable": false` and
the reasons (ADR-0011 rule 6; REQ-023.2). The page offers the confirm control only when
`confirmable` is true.

| Blocking reason | Meaning | Slice |
|---|---|---|
| `cart_empty` | No lines (REQ-012.2) | First |
| `pickup_choice_missing` | No pickup choice made (REQ-021) | First |
| `line_unavailable` | A line's item is unavailable (REQ-005.2); the review's lines show which | First |
| `contact_missing`, `ordering_closed`, `pickup_not_eligible`, `allergy_text_unresolved` | Reserved spellings for REQ-020, REQ-022, BR-025 and REQ-036 | Later; confirmed with their slice |

These spellings are the ones `docs/data-model.md` section 4.6 waits for. The first
slice's constraint admits the three first-slice spellings only; each later slice adds
its own. Reasons are listed in this table's order, each at most once.

`line_id` in a review is the *cart's* line identifier, supplied from the cart the engine
has just read under the cart lock; the stored review does not hold it, and its own row
identifiers are never sent. `pickup` is absent from a review with
`pickup_choice_missing`.

### Confirming a review — nothing about the order is sent

| HTTP | `outcome` | `code` | Meaning | Carries |
|---|---|---|---|---|
| 201 | `created` | — | One order now exists for this review's cart (REQ-024.5) | `order`, as `GET /api/diner/orders/{number}` |
| 200 | `created` | — | A repeat: the cart had already become this order — whichever of its reviews is named. The same shape, so a retry or a fifth press shows the same confirmation (REQ-025.1–.2). `order` is the order as it now stands; the page shows it, not the review it held | `order` |
| 409 | `changed` | `review_changed` | The named review is not the cart's latest, or the cart or anything presented has changed since it was built; no order was created (REQ-024.1, .2, .4) | `review` — the cart's latest review, stored by this call if it is new — and `differences` |
| 422 | `refused` | `review_not_confirmable` | Nothing has changed, but the named review was not confirmable when it was built — a request the page never offers. No order; nothing stored | `review` — the named review |

409 takes precedence: 422 is answered only when nothing differs. The review a 409
carries may itself be not confirmable (for example `line_unavailable`). The submitted
check comes first of all, so `superseded` is reachable only while the cart is open.

`differences` compares the review named in the request with the one returned, has at
least one entry, and is not stored; a repeat therefore reports the same differences plus
`superseded`. Each entry is one of:

| `kind` | Fields | Example |
|---|---|---|
| `price_changed` | `item_name`, `option_name` (when an option's price changed), `from_cents`, `to_cents` | Garlic Naan 395 → 425 (REQ-024.1) |
| `line_unavailable` | `line_id`, `item_name` | Mango Lassi (REQ-024.2). The line stays until the diner removes it |
| `cart_changed` | — | Changed in another tab since the review (REQ-024.4) |
| `superseded` | — | A newer review of this cart exists |

After `changed`, the page shows the new review and its differences; confirming *that*
review, if it is confirmable, is the second confirmation of REQ-024.1. A cart changed
from 2 Garlic Naan to 3 and back to 2 since the review answers `cart_changed` with a new
review of identical content — correct: the diner confirms what the engine has just
presented.

### A repeated command

Idempotency rests on the database and the cart lock (ADR-0008 rules 4 and 6), never on
the request: there is no idempotency key, and the page keeps no lock. What a repeat does
when the first attempt was in fact saved:

| Command | A repeat |
|---|---|
| Confirm | 200 `created`, the same order. Safe |
| A staff action | 409 `not_applied`, the order as it stands. Safe |
| Build a review | The same review. Safe |
| Pickup; empty | The same result; at worst a later confirmation answers `cart_changed` |
| Change a line | The same result, or `not_found` if the first merged or removed the line |
| Remove a line | `not_found`; read the cart |
| **Add a line** | **Adds again** — the quantity doubles, or the add is refused over the limit. Never repeated before the cart has been read again (section 3, "When no outcome arrives") |
| `GET /api/diner/cart` | Safe: one open cart per browser, by constraint |

After an unknown outcome on a confirmation, an empty cart does not mean "nothing was
ordered": the page reads `GET /api/diner/orders` (REQ-025.2). The diner always reviews
what the cart actually holds before confirming, so a doubled add can make a cart wrong
but not an order that differs from what was confirmed.

## 6. Staff

No cookie, no sign-in: isolation is the protection in Stage A (`docs/security.md`
sections 1 and 15), and this group is never served on the phone link.

### `GET /api/staff/orders` — REQ-060.1–.3, .5; REQ-031; BR-032

Every active order — `submitted`, `accepted` or `ready` — with its lines, `submitted`
orders first, oldest first (REQ-060.3). Each order is as `GET /api/diner/orders/{number}`
returns it, plus:

```json
{ "actions": ["accept"], "accept_options": { "preparation_minutes": [10, 15, 20, 30, 45, 60] } }
```

`actions` lists what the order's status permits now — `accept` for `submitted`, `ready`
for `accepted`, `collected` for `ready` — and the page offers nothing else (ADR-0011
rule 6; REQ-069.3). How long an order has waited is worked out by the page from
`submitted.at` and the clock in the latest tick, never from the device's clock (ADR-0010
rule 4). In the first slice an order carries no name and no phone number (AS-1). A cart
that was never confirmed is never here (REQ-060.5).

### Staff actions — REQ-067.1, .2, .4, .5; REQ-069; BR-026, BR-040

| Command | Body |
|---|---|
| `POST /api/staff/orders/{number}/accept` | `{ "preparation_minutes": 20 }` |
| `POST /api/staff/orders/{number}/ready` | `{}` |
| `POST /api/staff/orders/{number}/collected` | `{}` |

| HTTP | `outcome` | `code` | Meaning |
|---|---|---|---|
| 200 | `applied` | — | The status changed; `order` is the order now. After accepting, `pickup.label` is `confirmed` (REQ-067.1) |
| 409 | `not_applied` | `status_moved_on` | The order was not in the status this action starts from — a second press, or another tab acted first. Nothing changed and nothing was recorded; `order` is the order as it stands (REQ-067.4, REQ-069.5; ADR-0008 rule 7) |

A `preparation_minutes` value outside the list is `malformed_request`: the page offers
only the list (REQ-067.2). An unknown order number is `not_found`.

## 7. Live updates — `GET /api/stream/diner` and `GET /api/stream/staff`

ADR-0010 decides the mechanism. Each is a `text/event-stream` reply held open, sending
one event a second:

```
event: tick
data: {"clock": {"at": "2026-12-12T18:00:07-08:00", "local": "6:00 pm"}, "stamp": "…", "build": "a1b2c3d"}
```

- `stamp` is the tab's change stamp, read from committed data on every tick. The diner
  stream finds its browser by the cookie; the staff stream is the restaurant's queue.
- `clock` is the engine's clock, so a clock set by the founder governs every timing the
  page works out (NFR-031.2).
- `build` identifies the running build. A page whose own build differs reloads itself
  (ADR-0011 rule 8).

**The stream carries no state.** A tick says only "ask again"; what is true is always
what the ordinary `GET`s return. A missed tick, a dropped connection or a restarted
server therefore loses nothing: there is nothing to replay.

**The page's obligations** (ADR-0010 rules 3 and 6): re-read each thing it shows with the
ordinary `GET`s when a tick's stamp differs from that thing's stamp (section 1),
whenever the connection opens or reopens, and whenever the tab becomes visible; show
"Not connected" when no tick has arrived for 5 seconds, and until ticks return. If the
browser stops retrying the connection, the page opens a new one. A change attempted
while disconnected gets no reply and is handled as section 3's "When no outcome
arrives". The dashboard sounds its alert when a re-read shows a `submitted` order it had
not seen (REQ-062); the sound and the "Sound is off" warning (REQ-064) are page
behaviour and need nothing from this API.

The one-second tick and the five-second limit are the figures ADR-0010 leaves to this
document. The five-second targets of NFR-001 and NFR-003 are to be measured, including in
a hidden tab, not assumed (ADR-0010's Acceptance).

## 8. RO-1 through the contract

| Step | Call | Reply |
|---|---|---|
| Open the site | `GET /api/diner/menu`; `GET /api/diner/cart` | The menu; an empty cart 81 |
| Price Butter Chicken, Medium, Regular | `POST /api/diner/quotes` | `priced`, 1595 |
| Add it, then 2 Garlic Naan and 1 Mango Lassi | `POST /api/diner/carts/81/lines` × 3 | `applied`; totals 2880 + 238 = 3118 |
| Choose pickup | `POST /api/diner/carts/81/pickup` | `applied` |
| Review | `POST /api/diner/carts/81/reviews` | `reviewed`, review 9001, confirmable |
| Confirm | `POST /api/diner/reviews/9001/confirm` | 201 `created`, order 1042, `submitted` |
| — had Garlic Naan become $4.25 first | the same call | 409 `changed`, review 9002, total 3183, `price_changed` 395 → 425 |
| The dashboard's next tick | `GET /api/staff/orders` | Order 1042 at the head of the queue, `actions: ["accept"]` |
| Accept, 20 minutes, at 6:05 pm | `POST /api/staff/orders/1042/accept` | `applied`; pickup `confirmed`, 6:25 pm |
| The diner's next tick | `GET /api/diner/orders/1042` | `accepted`, pickup confirmed 6:25 pm |
| Ready, then collected | `POST …/ready`, `POST …/collected` | `applied` each; a second press: 409 `not_applied` |

## 9. What later slices add — nothing above is reshaped

| Slice | Adds |
|---|---|
| Next slice (free text, contact, allergy) | `note` on line commands and lines; cart commands for the contact details and the allergy declaration; the allergy flag and review on staff orders and on `accept`; blocking reasons `contact_missing` and `allergy_text_unresolved`; name and phone on orders |
| Widening (A1–A2) | Opening state on the menu read and `ordering_closed`; `reject` with its reasons list; a finished-orders read; a `tax_changed` difference |
| A3 | The `/api/chat` group — `docs/ai-design.md` |
| A4 | `cancel`; scheduled pickup as further `pickup_options`; `pickup_not_eligible` |

A new outcome code, blocking reason or difference kind is an addition a page built
earlier does not know. The page's rule from the first slice: an unknown `code` is shown
by its `message`, and an unknown `kind` is shown as "your order changed" with the new
review.

## 10. What belongs to the web adapter, and what to the engine

The contract above is the *web adapter's*. The ordering engine underneath knows nothing
of HTTP, cookies or browsers (ADR-0002; ADR-0009 rule 4), and that is what lets a later
adapter reuse it.

| The web adapter owns | The engine owns |
|---|---|
| Addresses, methods, headers, JSON field names | Commands: start or read a cart, add, change, remove, empty, set pickup, build a review, confirm, accept, mark ready, mark collected |
| The cookie, and deriving the holder key from it | A holder key it stores as given, and the question "is this cart held by this key" |
| The table that turns an outcome into an HTTP status | The outcome itself: `outcome`, `code`, `message`, `details` — the same object for every adapter (BR-055) |
| Problems, request identifiers, the size limit, the `Host` check | The ordering rules, prices, tax, the review, the order, its status |
| Carrying the stamp and the tick | Computing the stamp and the clock |
| The value `cart` for an order's interface | Recording the interface it is told |

No engine command takes a cookie, a status code or a request. A later messaging or voice
adapter would supply its own holder key and call the same commands, receiving the same
outcomes (NFR-032; `docs/data-model.md` section 12). Nothing is built for one.

## 11. Assumptions and points for the owner

| ID | Point | Options | Recommendation |
|---|---|---|---|
| AP-1 *(approved 2026-12-13)* | **The pickup choice is an explicit step in the first slice**, although only "as soon as possible" exists | (a) The diner chooses it; the review is not confirmable without it. (b) The engine assumes it in the first slice | **(a)** — REQ-023.2 says confirmation is not offered until REQ-021 is satisfied, and the scheduled choice then arrives as a second option, not a new step |
| AP-2 *(approved 2026-12-13)* | **The status codes of section 3**, including 400 for a malformed request so that 422 means only "refused by an ordering rule" | (a) As stated. (b) FastAPI's default — 422 for both | **(a)**; one replaced handler |
| AP-3 *(approved 2026-12-13)* | **Staff reads return every active order whole**, with no separate "one order" read | (a) As stated. (b) A list of summaries and a detail read | **(a)** at NFR-006's volumes (about 10 active orders); (b) arrives with the finished-orders view if needed |

Routine values, accepted by the owner on 2026-12-13, each changeable in one place: the cookie's
name and seven-day lifetime (ADR-0009 proposed the figure); the one-second tick and
five-second limit (ADR-0010 proposed them); the 16 KB request limit; the field names.

**Not verified.** Nothing here has been run. That browsers accept the cookie attributes
as written over plain HTTP on the phone link, and that the framework's default
validation reply can be replaced as section 3 needs, are confirmed in the foundations
task.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft for the first slice, written by the main session. | — |
| 2026-12-13 | After the owner's decisions (AP-1 to AP-3 and the routine values approved) and the focused review: the stamp rule made exact per thing shown, with its order and format; the confirm outcomes made exclusive (409 before 422; a repeat on any review of a submitted cart); "when no outcome arrives" and the table of repeated commands; 413 for an oversized body, one error shape for every error, sign-in codes reserved; what happens when the cookie is gone; the phone-check note; ownership of lines and reviews spelled out; the stream carries no state; new section 10 on adapter and engine. Status unchanged: Draft. | — |
| 2026-12-13 | **Approved**, with the owner's safeguards stated: no automatic retry after a lost or ambiguous reply, the authoritative state is read and shown (section 3); `Secure` omitted only in the isolated environment (section 2); Safari cookie persistence a foundations verification item (section 2). One stamp per thing shown accepted as a clarification of ADR-0010 rule 3. | Product owner, 2026-12-13 |
