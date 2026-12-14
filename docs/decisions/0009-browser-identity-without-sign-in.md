# ADR-0009: Tying a browser to its cart and its orders without sign-in — an opaque token in a cookie the page cannot read

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-014, REQ-016, REQ-025, REQ-028; NFR-010, NFR-011, NFR-012, NFR-022, NFR-030, NFR-032, NFR-033; requirements §2.1 and §7 ("Deliberately left for later"); A-20, A-21 |
| **Review group** | 3 — data ownership, identity and integrity. Decided together with ADR-0008; ADR-0010 and ADR-0011 rely on it |

## Context — the decision and the problem it solves

**Decision needed:** how the product recognises that a request comes from the same browser as before, so that it can find that browser's cart, orders and conversation — in a stage with no accounts.

"A cart belongs to one browser (no account — A-20, A-21 …) and is the same cart in the cart view and in the chat" (requirements §2.1). The cart must "survive a page reload, the browser being closed and reopened, a restart of the product, and a failure of the assistant, for at least 24 hours after its last change" (NFR-011). A diner who "closes the site and reopens it in the same browser within 24 hours" sees the tracking for their order again (REQ-028.5), and one who lost the reply to a confirmation sees that order's confirmation on returning (REQ-025.2). "No diner page shows a conversation from another browser" (NFR-022.2).

What the requirements deliberately do *not* ask for matters as much. Left for Stage C: "diner accounts" and "tracking that works on another device or cannot be guessed by someone else". Left possible with nothing built: ordering by SMS, WhatsApp and voice, and staff sign-in (NFR-032). The requirements record assumption A-20 — "A cart belongs to one browser and is kept 24 hours; tracking reopens in the same browser" — as accepted with a constraint: "Accept browser-based tracking for Stage A. Preserve the ability to support future SMS, WhatsApp and voice channels."

Two facts about Stage A's setting shape the choice. During the iPhone check the phone reaches the site over plain HTTP at a network address (architecture AS-2), where browsers withhold some features. And trial participants order "on the founder's own equipment" (NFR-033.3), so several people will use one browser in turn.

Terms. A *cookie* is a small named value a server asks a browser to keep and send back with every later request to that server. *HttpOnly* is a cookie setting that hides it from the page's own scripts. A *token* is a long random value that means nothing in itself. A *bearer* token is one where simply holding it is the whole proof.

## Options considered

### Option A — An opaque random token in an HttpOnly cookie; the tie kept in PostgreSQL (recommended — and the simplest)

On first contact the server generates a long random token, sets it as a cookie, and from then on finds "the open cart held by this token" in the database. The token never appears in a page, an address or a log.

- **For:** the browser does all the work — it sends the cookie by itself with every request, including the held-open connection of ADR-0010, which cannot carry custom headers. No script can read it. Nothing is kept in the application's memory, so a restart loses nothing (NFR-011). It works over plain HTTP on the iPhone. The chat and the cart view resolve the same cookie to the same cart without knowing about each other.
- **Against:** it is a bearer token: over plain HTTP on the phone check it crosses the founder's own network unprotected (fictional data only). Cookies are sent automatically, so changes must be protected from requests forged by other sites (ADR-0011: same origin only, JSON bodies, `SameSite`). Two addresses for the same machine — `localhost` and `127.0.0.1` — are different sites to a browser and so get different carts.

### Option B — A token generated and kept by the page's own storage, sent as a header (the next simplest)

The page creates a random value, keeps it in the browser's local storage, and adds it to each request.

- **For:** no cookie rules to learn; nothing is sent unless the page sends it, so forged cross-site requests are not a concern.
- **Against:** any script on the page can read it. The browser's built-in held-open connection takes no custom headers, so the token would have to travel in an address — where it is logged. Every request helper must remember to add it. Safari deletes script-writable storage "after seven days of Safari use without user interaction on the site" (WebKit, 2020) — beyond the 24 hours required, but a difference in kind.
- **Cost to migrate later (B to A):** small — one adapter function and the page's request helper; open carts would be re-tied or abandoned. ESTIMATE: under one task.

### Option C — A signed cookie that itself holds the cart's identifier

The web framework's session middleware — its documentation: "Adds signed cookie-based HTTP sessions" — would let the cookie carry the cart's identifier, protected by a signature, with no lookup table.

- **For:** one line to switch on. **Against:** a signing secret to create, store and never lose (losing it orphans every cart); "Session information is readable but not modifiable", so the identifier is visible; and a second place — the cookie — where state lives.

### Option D — A server-side session store

- **Against:** if a cart lived in a web session, an SMS or voice adapter could not reach it — the one option here that would close off a capability NFR-032 keeps open. A session table that only pointed at a cart would be Option A with an extra layer.

### Option E — The cart's or order's identifier in the address (a link)

- **Against:** this *is* "tracking that works on another device", which the requirements place in Stage C, together with the guessing problem it creates. Not built.

### Comparison

| | A — opaque cookie | B — page storage + header | C — signed cookie | D — session store |
|---|---|---|---|---|
| Development complexity | Lowest: the browser sends it | Low; every request must add it | Low, plus a secret | Highest |
| Operational complexity (one person) | None | None | A secret to keep | A store to keep |
| Order integrity and privacy (NFR-022.2) | Token unreadable by scripts | Token readable by any script | Identifier readable | As A |
| The iPhone check (plain HTTP) | Works | Works | Works | Works |
| Later channels (NFR-032) | Untouched: the cookie never reaches the engine | Untouched | Untouched | Closed off, if the cart lives in the session |
| Cost to move away later | To accounts: add a tie from account to carts | To A: under a task (ESTIMATE) | To A: re-issue cookies | Rewrite |

## Decision — recommendation and justification

We propose **Option A**, under these rules:

1. **The token.** At a browser's first request the diner web adapter creates a token of at least 128 random bits from the operating system's secure source and sets it as a cookie: `HttpOnly`; `SameSite=Lax`; valid for the whole site; tied to the exact host — though not to the port: browsers do not separate cookies by port, so anything else served from the same host name on the founder's machine shares the cookie jar, one more reason the token means nothing by itself; and with a lifetime comfortably above 24 hours — proposed 7 days, renewed on each visit. `ASSUMPTION`: the exact figure is `docs/api.md`'s, and nothing on the server expires a cart in Stage A — carts are kept until the founder's reset (NFR-022).
2. **No `Secure` setting in Stage A, deliberately.** It tells a browser to send the cookie only over HTTPS, and "Insecure sites (`http:`) cannot set cookies with the `Secure` attribute" — so the iPhone, which reaches the site over plain HTTP, would get no cart at all. It becomes mandatory with the first HTTPS deployment (Group 5).
3. **The token means nothing and goes nowhere else.** It is not the cart's identifier and encodes nothing. It never appears in an address, in the page, or in a log line. Whether the database keeps the token or a one-way fingerprint of it is `docs/data-model.md`'s choice.
4. **The engine never sees a cookie** (ADR-0002). The web and conversation adapters hand the engine an opaque *holder key*; the engine stores it on the cart as given and answers "the open cart held by this key" — open meaning not yet `Submitted` — starting an empty one when there is none. That start happens on the browser's first read of its cart — proposed because every later change then has a cart to name (rule 6); the alternative, starting the cart on the first change, keeps every read free of writes at the price of a "no cart yet" case in each change command. The database allows at most one such cart per key (ADR-0008, rule 6) — so two tabs opening at once cannot produce two carts — and a new empty cart appears by the same route after an order is created (REQ-025.5).
5. **Everything a diner page shows is reached through the cookie:** my cart, my orders (through the carts they came from), my conversation. An address may name an order number so that the page can be reloaded; the adapter looks it up as that number *in the configured restaurant* (ADR-0007 — a number alone may not identify an order), and the order is served only if its cart is held by this browser; otherwise the answer is the same "not found" as for a number that does not exist.
6. **The cookie authorises; it never silently chooses the target of a change.** A change names what it changes — the cart it was shown, or the review it confirms (ADR-0008, rule 4) — and the adapter checks that this browser holds it. A stale tab therefore cannot quietly alter a new cart.
7. **The dashboard needs nothing.** There is one dashboard (A-23) and no accounts (NFR-033); staff requests are not tied to any browser, and the engine records who caused a change as the fixed value "staff" (NFR-030.1).
8. **Only requests addressed to the product's own name are served.** The application checks the `Host` header of every request — pages, API and stream — against one setting: the local address, plus the phone-check address while that mode is on (architecture AS-2). Anything else is refused. Without it, and with no sign-in, a website the founder happens to visit could point its own name at `127.0.0.1` and have the founder's browser read the dashboard as if it were that site's — reaching what NFR-033 says nobody else may reach. (That attack, known as DNS rebinding, and this defence are described from general knowledge and not verified against a source here.)
9. **One participant, one browser — as a rule of the trial, not a suggestion.** The trial procedure (EVAL-021, NFR-033.3) has the founder open a new private window for each participant and close every private window when that participant has finished. To the product that is a new browser, with its own cart and conversation, so no participant can be shown another's (NFR-022.2), and each one's records stay distinct for a later deletion request (NFR-022.4). The alternative — a founder command that replaces the browser's token — is something to build and is not proposed. (That closing all private windows discards their cookies is Chrome's documented behaviour as generally understood; not verified here, and confirmed in the first trial rehearsal.)

One thing follows that should be said plainly. Rule 5 means an order cannot be read from another browser by guessing its number — something the requirements defer. It is a by-product of having one lookup rule, not a feature: nothing limits guessing attempts, nothing expires, and on the phone check the token travels unprotected. It must not be described as tracking security.

It is recommended because it is the simplest option that satisfies every requirement, and the only one in which the browser's own behaviour — not the page's code — carries the identity to every kind of request.

## Estimated costs

- **Stage A:** $0. Founder time: no measurable difference between A and B (ESTIMATE; judgement).
- **Indicative, later:** none attributable to this choice.

## Learning value

Web security basics that every later stage builds on: what a cookie is, what each of its settings defends against, and the difference between recognising a browser and identifying a person. Learning value did not influence the recommendation.

## Vendor lock-in and reversibility

No vendor; cookies are a web standard. The decision is cheap to reverse while only fictional carts exist. With real diners, changing how a browser is recognised abandons open carts and breaks open tracking pages, so it would be timed with a release.

## Consequences

- **Gains:** NFR-011 and REQ-028.5 are met with no in-memory state; one cart for every tab, for the chat and for the cart view; no secret in any address — an address may show an order number, and knowing it opens nothing.
- **Costs:** the cookie's settings must be right and are a review point; private windows and second addresses behave as different browsers, which surprises people during demonstrations — the run instructions name one address to use.
- **Future voice and messaging channels:** there is no browser and no cookie, and none is needed: such an adapter would supply its own holder key — derived from the sender's phone number, or from the call — to the same engine query, and tracking would be the same engine query presented as a message. Carts, orders, the confirmation mechanism and the dashboard would not be redone. Handing an order from one channel to another (a link sent by text) is the deferred "another device" capability. Nothing is built for them now (NFR-032).
- **Staff sign-in later:** a separate matter with a separate credential — it must prove *who* someone is, which this token never does. It would be checked on the staff adapter and its live connection (architecture §10) and would replace the fixed value "staff"; nothing here is reused or in its way. Nothing is built for it now (NFR-032).
- **Follow-up:** `docs/data-model.md` records the holder key on the cart and the one-open-cart constraint; `docs/api.md` states the cookie's name, settings and lifetime; the foundations task fixes the one local address and the `Host` check of rule 8; the trial procedure carries rule 9; architecture §8.3 gains the cookie's settings and their reasons.

## Revisit when

- The product is first served over HTTPS: add `Secure` and the `__Host-` name prefix, which browsers honour only on secure pages.
- Diner accounts, or tracking on another device, are brought into scope (Stage C): a real identity is then tied to carts and orders, and this token becomes the fallback for diners who do not sign in.
- The ordering pages are to be embedded inside a restaurant's own website: browsers increasingly block cookies in embedded content, and the mechanism would need rethinking.

## Background for the owner

**What problem it solves.** The web has no memory: each request arrives as if from a stranger. Priya adds a Butter Chicken at 5:55 pm, closes her laptop, and opens the site again at 6:10 pm. Something must tell the product "this is the browser that owns cart 81" — and, after she has ordered, "this is the browser that may see order 1042". With accounts, signing in does that. Stage A has none.

**How it works.**

```
first visit    browser ──────────────── request ───────────────▶ application
               browser ◀── reply + "keep this: k9…x2 (hidden from scripts)" ──

every later    browser ── request + k9…x2 ──▶ diner web adapter ─┐
request                                       conversation adapter ┴▶ engine: "the open cart held by k9…x2"
                                                                          └▶ cart 81 ──(Confirm)──▶ order 1042
```

The browser stores the value and returns it unasked. The application looks the value up in PostgreSQL, so it remembers nothing itself and can be restarted freely. Because both adapters ask the same question with the same key, the chat and the cart view cannot disagree about which cart is Priya's.

**Why it is appropriate here.** It needs no code in the page, survives everything NFR-011 lists, and keeps "who is this browser?" entirely at the edge — the ordering engine deals only in carts, which is what lets a telephone call hold a cart later.

**What would happen without it.** If the cart lived only in the page, a restart or a second tab would lose or fork it. If the address carried the cart, a copied link would share it — a capability, and a risk, the requirements have put off.

**When we would outgrow the simpler solution.** At the first real diner who expects to check an order from a second device, or the first deployment on the public internet, where an anonymous bearer token over plain HTTP is no longer acceptable.

**Sources** (all checked 2026-12-13). MDN, "Set-Cookie" (`HttpOnly`, `Secure`, `SameSite`, session cookies, name prefixes; page last modified 2026-09-01) — <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie>. MDN, `EventSource()` constructor: the only option is `withCredentials` — <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/EventSource>. WebKit, "Full Third-Party Cookie Blocking and More", 2020-03-24 (the seven-day cap on script-writable storage) — <https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/>. Starlette, `SessionMiddleware` — <https://www.starlette.dev/middleware/>. Chrome for Developers, cookie lifetime capped at 400 days — <https://developer.chrome.com/blog/cookie-max-age-expires>. MDN, features restricted to secure contexts (neither cookies nor Web Storage is listed) — <https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts/features_restricted_to_secure_contexts>. Not verified: that cookies are shared across ports of one host (the long-standing rule, stated from general knowledge); the rebinding attack and the `Host` check of rule 8; Chrome's handling of cookies when private windows close; whether Safari caps the lifetime of a cookie set by the server on its own site; how Safari on an iPhone treats cookies for a site reached by network address over plain HTTP — to be confirmed in the iPhone check.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)":

> ADR-0008 and ADR-0009:
> Accept as proposed.

The owner also accepted the main session's remaining interpretations as stated (open-questions Q-024 and Q-025).
