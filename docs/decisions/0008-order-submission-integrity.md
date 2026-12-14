# ADR-0008: Order submission integrity — a stored review, one order per cart, and one lock per cart

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect (`database-architect` to confirm the constraints and locks when `docs/data-model.md` is drafted) |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-016, REQ-023, REQ-024, REQ-025, REQ-026, REQ-029, REQ-050, REQ-051, REQ-067, REQ-068, REQ-069, REQ-071, REQ-081; BR-010, BR-025, BR-032, BR-040, BR-042, BR-044, BR-055; NFR-012, NFR-030; EVAL-030; brief I-1…I-4, G-10 |
| **Review group** | 3 — data ownership, identity and integrity. Builds on ADR-0002, ADR-0004 and ADR-0005 (accepted); decided together with ADR-0009 |

## Context — the decision and the problem it solves

**Decision needed:** the mechanism by which an order is created exactly once, as exactly what the diner was shown, whatever is pressed twice, retried, interrupted or changed at the same moment.

Accepting ADR-0002, the owner required the design that follows to address: "Idempotent order submission. Database-enforced uniqueness. Transaction boundaries. Concurrent order modifications. Duplicate requests and retries. Confirmation tied to the exact cart version. Separation of AI interpretation from business decisions." The approved rules behind those words: an order is created "only if, at the moment of confirmation, everything the review or read-back presented … is exactly what the diner was last shown or read" (REQ-024); "One confirmation shall create exactly one order, however often it is pressed, repeated, retried or interrupted, in chat, cart or both" (REQ-025); only an explicit confirmation creates one (REQ-026); after an interruption the diner sees "either that order's confirmation or the unsubmitted cart: never neither, never two orders" (NFR-012.2); two views may change one cart at once (REQ-016); a staff action pressed twice "makes at most one change, recorded once" (BR-040). One failure of any of these is a defect, not a rate (EVAL-030).

Terms. A *transaction* is a group of changes saved entirely or not at all. A *row lock* makes other transactions that want the same row wait. An operation is *idempotent* if doing it twice has the same effect as doing it once. A *natural key* is something already in the business that identifies a thing uniquely — as opposed to an identifier invented for the purpose. A *race* is a defect that appears only when two things happen in a particular order at nearly the same moment.

**"Concurrent order modifications", read within the approved requirements.** After submission the diner and the assistant can change nothing (REQ-029); "Nobody changes an order's contents" (BR-042; BR-032), and "editing the contents of a confirmed order" is on the list of what Stage A is not. The only changes to an order are staff moving its status — accept, reject, ready, collected, cancel — and the product never does that by itself (BR-044). So this record covers two things: simultaneous changes to a *cart* before submission (OR-5, "Concurrent cart modifications", requirements §8), and simultaneous *status changes* to an order by staff. If the owner's phrase meant two parties editing a submitted order's contents, that is not in the approved requirements and nothing here provides it.

## Options considered

Three questions have to be answered together: how "what was shown" is identified, how "exactly once" is guaranteed, and how simultaneous changes take turns.

### Option A — A stored review compared inside one locked transaction, with the cart as the order's natural key (recommended)

- **What was shown** is a *review*: a record the engine builds and stores when the diner asks to review (REQ-023) or the assistant reads back (REQ-050), holding everything presented, with an identifier and the cart's *change count* — a number on the cart that every change to it advances — as it stood then. Confirmation names that identifier. Inside the confirming transaction the engine checks that the cart's change count is still the one recorded, builds the review again from the cart, menu, settings and clock as they now are, and compares. The count catches every change to the cart, including one that was later undone; the comparison catches every change outside it.
- **Exactly once** rests on a rule already in the requirements: a cart becomes at most one order ("a `Submitted` cart changes or produces a second order" is listed under *cannot happen*, §2.1). The cart is therefore the order's natural key, and the database is given the constraint "one order per cart". A repeat finds the order that exists.
- **Taking turns:** every command that changes or confirms a cart locks that cart's row before reading anything else, and then takes a *shared* lock on the restaurant's menu-and-settings record, which menu and settings commands take *exclusively* — so the menu cannot change underneath a command that is pricing a cart. Status changes are single conditional statements, as ADR-0005 illustrates.
- **For:** the stored review is required anyway — REQ-081.1 demands "a record … of exactly what was presented in the confirmed review or read-back" — so the mechanism adds no record of its own. The lock makes a second press *wait and then see the truth*, with no error path. The constraint holds even if some code path forgets the lock.
- **Against:** every writer to a cart must remember to take the two locks, in that order, and every menu or settings command its one — conventions, so each needs a test. Building a review is a write. A lock held too long makes others wait (not at Stage A's load, NFR-006).

### Option B — A cart version number, checked and advanced in one statement (the simpler alternative)

Every change to a cart adds one to its version; the review shows version 7; confirmation says "submit version 7", and one statement marks the cart submitted only if it is still open at version 7.

- **For:** one column and one statement; no lock to remember; a double press is handled, because the second statement finds nothing to change. It is the literal reading of "confirmation tied to the exact cart version".
- **Against:** it notices only changes *to the cart*. If Garlic Naan goes from $3.95 to $4.25, the tax rate changes, Mango Lassi becomes unavailable or the ordering window closes, the cart's version does not move, and the order would be created at a price or a time the diner never saw — exactly REQ-024.1, .2, .3 and .6. Closing that gap means either touching every open cart whenever the menu changes, or re-pricing and comparing at confirmation — which is Option A. It also leaves REQ-081.1's record still to be built. The two are not either/or, though: the number is exactly right for what it does notice. A comparison of content alone would let a change that was made and then undone go through — the other tab makes it three Garlic Naan and then two again — although REQ-024.4 says that when a cart "was changed in another view after the review … then no order is created", and REQ-051 requires that "the cart has not changed since that read-back". Option A therefore keeps the number, recorded in the review, beside the comparison: one column and one extra condition.
- **Cost to migrate later:** the confirm command and its tests are rewritten and every integrity test re-proved. ESTIMATE: 1–2 tasks, about 4–16 founder hours (requirements §10.4), plus the reassessment of accepted milestones that EVAL-030 requires.

### Option C — A client-generated idempotency key

The browser invents a random key for each press of Confirm and sends it; the server remembers keys and replays the first answer. (A draft internet standard describes such a header; it is not yet published.)

- **For:** the general tool for operations with no natural key — taking a payment, sending a message.
- **Against:** it cannot do the job here. A second tab, or the chat, generates a *different* key for the same cart (REQ-025.3), so "one order per cart" is needed regardless — and once it exists the key adds a table, an expiry rule and a "same key, different request" case for no further protection.

### Option D — A content hash as the thing confirmed

Confirmation carries a fingerprint of the order's content in place of a stored record's identifier.

- **Against:** the stored record is still required (REQ-081.1); saying *what* changed needs the content, not its fingerprint (REQ-024.1); and a fingerprint can be computed by anyone who knows the content, so it would not show that the engine ever produced a review (I-4).

### Option E — Stricter isolation in place of explicit locks

Run every transaction at PostgreSQL's *Serializable* level and let the database detect conflicts.

- **For:** no lock to remember. **Against:** the database then cancels one of two conflicting transactions, and its documentation is plain that "applications using this level must be prepared to retry transactions due to serialization failures" — a retry loop around every command, exercised only under rare timing. A lock that waits is easier to reason about and to test.

### Comparison

| | A — stored review with the cart's change count, locks, natural key | B — version number alone | C — idempotency key | E — Serializable |
|---|---|---|---|---|
| Development complexity | Moderate: two locks in a fixed order, one count, one comparison | Lowest | A key table and its rules, on top of A or B | Retry loops everywhere |
| Operational complexity (one person) | None added | None added | Keys to expire | Sporadic retries to diagnose |
| Order integrity (I-1…I-4) | All four, by construction and by constraint | I-3 only; I-1 and I-2 fail on any change outside the cart | I-3 for one tab only | As A, if every retry is right |
| Cost to move away later | — | To A: 4–16 founder hours and a re-proof (ESTIMATE) | Removable | To A: remove the loops |

## Decision — recommendation and justification

We propose **Option A**, as nine rules. It is the simplest mechanism that satisfies the approved rules: Option B is simpler and fails REQ-024 for every change that does not touch the cart. It also meets the owner's "confirmation tied to the exact cart version" literally — the review carries the cart's change count — and adds the comparison for everything a cart version cannot see.

1. **One command, one transaction, at PostgreSQL's default isolation level** (*Read Committed*). The boundaries:

   | Command | What the one transaction does |
   |---|---|
   | Read the menu, a cart, an order, the queue | Reads only; no lock. One exception: a browser's first read of its cart starts an empty one — a single insert that the constraint of rule 6 makes safe when two tabs do it at once |
   | Change a cart — a line, the pickup choice, contact details, the allergy declaration | Lock the cart → shared menu lock → check the change against the menu as it is now → save, advancing the cart's change count → commit |
   | Build a review | Lock the cart → shared menu lock → price and check everything now → store the review with the cart's change count, or return the latest if nothing differs → commit |
   | Confirm | Rule 4 |
   | A staff action | One conditional change of status → its history record → commit (rule 7) |
   | A menu or settings change (founder) | Exclusive menu lock → change the menu or settings → commit. Never locks or writes a cart |

2. **The cart's row is locked first.** Any command that changes or confirms a cart begins by locking that cart's row, and only then reads its lines. Every change advances the cart's change count. Changes are *intentions* — "set this line's quantity to 3", "remove that line" — applied to the cart as it then stands, so two changes to different lines both survive and the later change to the same line wins (REQ-016.2, REQ-016.3). No command locks two carts, and none locks an order before a cart, so two commands can never each hold what the other is waiting for (a *deadlock*).
3. **A review is the engine's own record of what it presented:** the lines with options, quantities and notes; every allergy statement; prices, subtotal, tax and total; the pickup choice; the contact details; and whether it can be confirmed and, if not, why (closed, an unavailable line, an unresolved allergy statement). It also records the cart's change count at that moment. It is never altered. A newer review of the same cart replaces it as the *latest*; building a review when nothing differs — by the same comparison that confirmation uses — returns the latest one, so two tabs reviewing the same cart hold the same review.
4. **Confirmation names a review — never "my cart", and never contents.** The engine finds the review, locks its cart, takes the shared menu lock (rule 9), and then: if the cart is already `Submitted`, returns the order that exists and writes nothing; if the review is not the cart's latest, or the cart's change count is no longer the one the review recorded, or the rebuilt review differs from it in anything REQ-024 lists, or it cannot be confirmed, creates no order, keeps the rebuilt review as the cart's latest (storing it if it is new), and answers with it and with what changed; otherwise creates the order. A moving "as soon as possible" estimate is not a difference; lost eligibility is (BR-025).
5. **The order is a copy of the stored review** — not of the request, the browser's state or anything a model wrote — written with its lines, its first history record (`Submitted`), the confirmation record and the cart's change to `Submitted`, all in that one transaction (NFR-012, NFR-030.1). One stated exception to "copy": an "as soon as possible" estimate is recalculated from the moment of confirmation, as BR-025 requires; the review keeps the estimate that was shown.
6. **The database refuses what the code must never do:** a second order for one cart; an order with no review; a second unsubmitted cart for one browser (ADR-0009). These are constraints, scoped as ADR-0007 decides.
7. **A staff action states the status it expects to leave.** If the order has moved on, nothing changes and nothing is recorded; the reply is the order as it now stands and whether this call changed it (BR-040).
8. **Open screens learn of a change only from committed data** (ADR-0010) — never from inside a transaction that might still fail.
9. **The menu holds still while a cart is priced.** After the cart lock, every cart command takes a shared lock on one record — the restaurant's row, which holds its settings (ADR-0007) — and every command that changes the menu, a price, availability, the tax rate, the hours, the cutoff or the preparation duration takes that same lock exclusively as its first act. Many cart commands share it at once; a menu command waits for those in flight, and cart commands arriving meanwhile wait for it. Two further rules make this safe: **a menu or settings command never locks or writes a cart** — open carts are re-priced when they are next read, not rewritten when the menu changes — so the order of locks is always cart, then menu, and no two commands can wait on each other; and the engine reads its clock once per command. *The alternative* is to read everything the rebuild needs in one SQL statement, which PostgreSQL does give a single consistent view: no lock, but every menu and settings read in every cart command must then stay inside that one statement for ever, which no test readily proves. The lock is one line per command and can be tested by holding it.

**What this guarantees at the engine boundary, whatever a model says** (the owner's "separation of AI interpretation from business decisions"; BR-055). The only thing any adapter can send to create an order is the identifier of a review. So an order can only ever be: a review *the engine itself produced*; the *latest* one for that cart; *still true* in every particular at that instant; and *created once*. A model that mishears "I think so" as yes can at worst propose confirming the latest read-back — and the conversation adapter's fixed test of the diner's reply (architecture AS-6; Group 4) stands in front of that. It cannot supply contents, a price or a total, because the command has nowhere to put them. The conversation design itself is `docs/ai-design.md`'s.

**What PostgreSQL does for us by default, and what it does not** (verified, version 18 documentation). It does: save a transaction entirely or not at all; make a second writer to a locked row wait, and then check its condition again against the new version of the row (the documentation: "The search condition of the command (the `WHERE` clause) is re-evaluated") — which is why rule 7 works; make a second insert of the same unique value wait for the first and then fail. It does not: lock rows that are only read — two confirmations that each read "cart is open" and then insert would both proceed, stopped only by the constraint; give a multi-statement transaction one consistent view of the menu — at this isolation level each statement sees whatever had been committed when *it* began; retry anything. Rule 2 supplies the first of these and rule 9 the second. Why the second matters: the review shows Garlic Naan at $3.95 and Mango Lassi at $4.95; the lassi goes to $5.45; then one founder command sets the naan to $4.25 and the lassi back to $4.95. Without rule 9, a confirmation that read the naan's price before that command committed and the lassi's after it would find both as reviewed and create an order matching no menu that existed at or after that moment — against BR-010, "The price charged is the menu's price at the moment of confirmation". With rule 9 the founder's command either finished before the confirmation read anything or waits until it has committed. A menu change that arrives *during* a confirmation therefore takes effect just after it.

**Tests that prove it** — obligations, against real PostgreSQL with genuinely simultaneous connections, written with the behaviour (EVAL-030): many simultaneous confirmations of one review give one order, and every reply names it; a confirmation racing a cart change, with each ordering forced; each change REQ-024 names (price, availability, tax rate, pickup eligibility, a line, contact details, the allergy declaration) made between review and confirmation gives no order, a new review and the difference named; a superseded review, another browser's review and an unknown identifier give no order; the constraint alone refuses a second order inserted directly; a stop before the commit leaves an open cart and no order, a lost reply after it returns the same order on retry; two accepts with different preparation times, and an accept racing a reject, each give one change and one history record; every cart-changing command is shown to wait while the cart's lock is held; a cart changed and changed back between review and confirmation (quantity 2 → 3 → 2) gives no order; a menu command is shown to wait while a confirmation holds the shared menu lock, and a confirmation to wait while a menu command holds it exclusively — including the two-price case above, forced in both orders; no menu or settings command touches a cart row; nothing but the confirm command can create an order; and the integrity check (REQ-081) reports zero after the whole suite. The same tests run through each adapter (ADR-0002, rule 3).

## Estimated costs

- **Stage A:** $0. Founder time, ESTIMATE: 2–4 hours more than Option B, reading this mechanism and its concurrency tests in A2 — judgement on requirements §10.4.
- **Indicative, later:** none. Locks and constraints live in the database, so they hold unchanged when more than one copy of the application runs.

## Learning value

Database engineering at its core: transactions, isolation levels, locks, constraints as the last line of defence, and how to test a race. Learning value did **not** influence the recommendation — Option B does not meet REQ-024.

## Vendor lock-in and reversibility

No vendor. Row locks, unique constraints and Read Committed are standard relational behaviour; the SQL is PostgreSQL's dialect (accepted in ADR-0004). The mechanism is expensive to change once milestones have been accepted on its tests, because EVAL-030 reassesses them.

## Consequences

- **Gains:** REQ-024, REQ-025, REQ-026 and NFR-012 hold in one place for every interface; a retry needs no special handling anywhere; the record REQ-081 checks is the mechanism's own by-product.
- **Costs:** the two lock conventions; a founder's menu command briefly waits for cart commands in flight, and they for it; a review stored for every review screen and read-back; an outcome — "not created, here is what changed" — that every interface must present well.
- **Future voice and messaging channels:** a spoken or texted read-back is a review, and "yes" confirms it through the same command, so the guarantees above arrive with the adapter. Messaging suppliers commonly deliver a message more than once (not verified for any supplier); a repeated "yes" is absorbed by rule 4, while a repeated "add two naan" would need the supplier's message identifier — the one place an idempotency key would earn its keep. Nothing is built for them now (NFR-032).
- **Follow-up:** `docs/data-model.md` defines the review, the constraints of rule 6 and how order numbers are generated inside the confirming transaction; `database-architect` also decides how the integrity check knows the menu's price at confirmation (REQ-081.2). Storing the rebuilt review with the confirmation would only compare the engine with itself; a history of menu and settings changes, each with the time it committed, is the independent witness, and rule 9 is what makes "the menu at the moment of confirmation" a single, well-defined state to check against. Two cautions for `docs/data-model.md`: the cart lock is a statement of its own on the cart's row alone, issued before anything else — not folded into a query that joins other tables — and a staff action's conditional update likewise names the order's row and expected status directly, not through a subquery: the documented re-check after a wait is of that row against the statement's own condition, and how a subquery behaves there is not verified here and is best not relied on. `docs/api.md` defines the confirm outcomes (ADR-0011). Flagged to `ai-architect` and `docs/api.md`: a re-sent chat message must not be acted on twice.

## Revisit when

- An operation with no natural key arrives — online payment (deferred: requirements, Appendix A), any outbound message: add idempotency keys for that operation.
- Editing a confirmed order is brought into scope (deferred, D-14): orders would then need versions of their own.
- Measured waits for a cart's lock exceed a second under real load — not expected within many multiples of NFR-006.

## Background for the owner

**What problem it solves.** Priya reviews RO-1 at 6:00 pm — $28.80 + $2.38 = $31.18 — and presses Confirm. Five things can go wrong in the next second, and each must end with exactly one right order or none:

| What happens | What the mechanism does | Result |
|---|---|---|
| She double-clicks Confirm | Both requests name the same review. The first locks the cart, creates the order and commits; the second waited at the lock, now finds the cart `Submitted`, and returns that order | One order, one confirmation (REQ-025.1) |
| The reply is lost and the browser tries again | The retry names the same review; its cart is `Submitted`; the same order comes back. Had the product stopped *before* the commit, nothing was saved and the retry simply creates it | Never neither, never two (NFR-012.2) |
| Garlic Naan became $4.25 after the review | The rebuilt review totals $31.83, not $31.18: no order; the new review is stored and shown with "Garlic Naan: $3.95 → $4.25"; a second Confirm creates the order at $31.83 | REQ-024.1 |
| She confirms on the website while the chat adds a Samosa | Whichever takes the lock first goes first. Chat first: the cart has four lines, the rebuilt review differs, no order, updated review. Confirm first: the order is created; the chat's change finds the cart `Submitted` and is refused, and the assistant says the order is already placed | Never an order she did not see (REQ-024.4) |
| Two dashboard tabs accept it, with 20 and with 30 minutes | Each says "from `Submitted`". One changes the row; the other waits, re-checks, matches nothing, and is told the order is already accepted for 6:25 pm | One acceptance, one time (REQ-067.4) |

**How it works.** The confirm command, as decisions:

```mermaid
flowchart TD
    A["confirm (review R)"] --> B["begin · find R · lock R's cart ·<br/>shared menu lock"]
    B --> C{"cart already Submitted?"}
    C -- yes --> D["reply with the order that exists — nothing written"]
    C -- no --> F["rebuild the review from the cart, menu,<br/>settings and clock as they are now"]
    F --> H{"is R the cart's latest review, at the cart's<br/>current change count, equal to the rebuilt one,<br/>and confirmable?"}
    H -- no --> G["store the rebuilt review as latest · commit<br/>reply: not created — here is what changed"]
    H -- yes --> I["write the order as a copy of R, its lines,<br/>'Submitted', the confirmation · mark the cart Submitted · commit"]
    I --> J["after the commit: tell open screens · reply with the order"]
```

**Why it is appropriate here.** Every promise in G-10 becomes something a reviewer can point at: one lock, one comparison, one constraint, one conditional statement. And the most valuable record for the integrity check is produced by the mechanism itself.

**What would happen without it.** With a version number alone, the $4.25 naan becomes an order at $31.83 that Priya confirmed at $31.18 — or at $31.18 against a menu that says otherwise; either is the defect the brief calls I-1 and I-2. With no constraint, a forgotten lock in some later code path produces two orders on a busy evening, and only a customer notices.

**When we would outgrow the simpler solution.** The version number is outgrown the first time a price can change while a cart is open — milestone A2. Option A is outgrown when an order's contents can be edited after submission, or when an operation without a natural key appears.

**Sources** (all checked 2026-12-13). PostgreSQL 18: "Transaction Isolation" (Read Committed as the default; re-evaluation of a waiting update's condition; retries under Repeatable Read and Serializable) — <https://www.postgresql.org/docs/18/transaction-iso.html>; "Explicit Locking" (row-level locks "block only writers and lockers to the same row"; deadlocks and consistent lock order) — <https://www.postgresql.org/docs/18/explicit-locking.html>; "Index Uniqueness Checks" (a second inserter waits, then conflicts) — <https://www.postgresql.org/docs/18/index-unique-checks.html>; partial unique indexes — <https://www.postgresql.org/docs/18/indexes-partial.html>. asyncpg, transactions and isolation — <https://magicstack.github.io/asyncpg/current/api/index.html>. IETF draft "The Idempotency-Key HTTP Header Field", version 09 of 2026-11-21, an active draft and not a published standard — <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/>.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)":

> ADR-0008 and ADR-0009:
> Accept as proposed.

The owner also accepted the main session's remaining interpretations as stated (open-questions Q-024 and Q-025).
