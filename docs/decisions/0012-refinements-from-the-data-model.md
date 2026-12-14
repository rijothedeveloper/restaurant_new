# ADR-0012: Refinements to ADR-0005 and ADR-0008 arising from the data model

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | database-architect (the wording, `docs/data-model.md` section 15.2); assembled by the main session |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-081, BR-032, BR-040, NFR-022, NFR-030, NFR-031; ADR-0005 rule 1; ADR-0008 rules 1, 2, 7 and 9 and its Follow-up; ADR-0010 rule 2; workflow (ADR trigger: any departure from an already accepted ADR) |
| **Review group** | 3 — data ownership, identity and integrity. Refines ADR-0005 and ADR-0008; supersedes neither |

## Context — the decision and the problem it solves

**Decision needed:** whether six statements of the approved data model, each of which differs in wording from ADR-0005 or ADR-0008 without changing what those records decided, are recorded as refinements of them.

Writing the data model showed places where an accepted record says something the schema must do differently, more narrowly, or in addition: two founder commands the lock rules did not list, a witness ordered by a counter and not by commit time, a deadlock claim stronger than can be justified, an unverified statement about PostgreSQL, and one database trigger where ADR-0005 keeps SQL in the engine. Accepted records are immutable (workflow, "Architecture decision records"), so the owner chose to hold these in one new record (`docs/open-questions.md`, Q-026, finding F-11). Each difference is quoted against the accepted text in `docs/data-model.md` section 15.1 (C-1 to C-7); this record does not repeat that table.

## Options considered

### Option A — one short record of refinements (recommended)

This record. ADR-0005 and ADR-0008 stay as accepted and are read together with it.

- **For:** the accepted records are not edited; a reader of either finds the refinements in one place; nothing is changed silently.
- **Against:** one more record to read beside two others.

### Option B — a dated note beneath each record's Acceptance section (the simpler alternative)

- **For:** the refinement sits beside the text it refines.
- **Against:** it edits accepted records after acceptance, which the workflow does not provide for.
- **Cost to migrate later:** none; the same text moves.

### Option C — supersede ADR-0005 and ADR-0008

- **For:** each record would be self-contained.
- **Against:** out of proportion: no decision changes, and two long records would be rewritten and re-accepted.

## Decision — recommendation and justification

We propose that ADR-0005 and ADR-0008 are read with the following refinements. Their decisions are unchanged.

### Refinements to ADR-0008 (order submission integrity)

> 1. **Two founder commands stand outside rule 1's table.** The reset (NFR-022.1) and the deletion of a trial participant's records (NFR-022.4) lock the `carts` and `orders` tables as their first act, before any row. The reset then takes every restaurant's menu lock, deletes carts and orders, and reloads the menu. Rule 9's "a menu or settings command never locks or writes a cart" and rule 2's "none locks an order before a cart" are rules for every command except these two, which run alone by construction: commands already in flight finish first, and new ones wait at their first statement holding nothing. (Data model, section 6.8.)
> 2. **The witness of the Follow-up paragraph orders changes by a counter, not by the time they committed.** Each menu or settings change takes the next revision number under the exclusive menu lock and records the whole price list and the tax rate at that revision; an order records the revision it was confirmed at. A real time is kept on each revision for a reader and is not used to order anything: a transaction cannot record its own commit time, and the settable clock of NFR-031 can be set backwards. Settings other than the tax rate create a revision and leave no before-and-after values, because REQ-081.2 checks prices. (Section 4.4.)
> 3. **"Can never each hold what the other is waiting for" (rule 2) and "no two commands can wait on each other" (rule 9) state the design's intent.** The claim that is justified — with its assumptions, the locks PostgreSQL takes by itself, the tests that exercise it, and what the engine does if a deadlock is nevertheless detected — is the data model's sections 6.10 to 6.12. In addition to the cart and menu locks, transactions that create, change or delete an order at one restaurant take turns at one counter row, always as their last lock: it issues order numbers and feeds the change stamp of ADR-0010. A staff action is therefore three statements: the conditional change of rule 7, the counter, the history record.
> 4. **The exclusive menu lock of rule 9 is PostgreSQL's `FOR NO KEY UPDATE`**, the weaker of its two exclusive row locks: it excludes cart commands and other menu commands without delaying unrelated inserts that refer to the restaurant. (Section 6.1.)
> 5. **"Cart commands arriving meanwhile wait for it" (rule 9) is not verified.** Whether PostgreSQL queues a newly arriving shared locker behind a waiting exclusive one was not established. Safety does not depend on it — the two never overlap — only how long a founder's command could wait under unbroken cart traffic.

### Refinement to ADR-0005 (data access and migrations)

> Rule 1 — "SQL exists only in the ordering engine's data-access modules" — concerns the statements the application sends. The schema, which migrations create from `docs/data-model.md`, contains one database trigger, `orders_status_moves_forward`. It refuses an update that would move an order's status along anything but a permitted change — a rule that `CHECK` syntax cannot express, because it compares a row's old and new values. The engine's own statement, the conditional update this record illustrates, is unchanged and remains in plain view; the trigger stands behind it as the unique constraint stands behind the cart lock. Three limits apply to this trigger and to any later one: it may only refuse — it never writes, never reads another table and never takes a lock; its complete text is in `docs/data-model.md` and in the committed `db/schema.sql`; and adding one is a change to the data model, approved as such.

## Estimated costs

No money. ESTIMATE of founder and implementation time for the one new mechanism, the trigger: about fifteen lines in one migration and one test of the thirty possible status changes (`docs/data-model.md`, CT-29). The other refinements describe what the data model already specifies.

## Learning value

The difference between a rule the application keeps and a rule the database enforces, and why a claim about deadlocks is an argument with assumptions and tests, not a certainty. Learning value did not influence the recommendation.

## Vendor lock-in and reversibility

The trigger is PostgreSQL's procedural language, PL/pgSQL; ADR-0004 already commits to PostgreSQL. Removing it is one migration and leaves the engine's conditional update, which decides, in place.

## Consequences

- **Gains:** an illegal change of an order's status is refused for every writer, including a person at a SQL prompt; the deadlock claim matches what can be shown; the two founder deletion commands have a stated place in the lock order.
- **Costs:** the schema holds a small piece of procedural code outside the engine's SQL, kept within the three limits stated above; order writes at one restaurant take turns at one counter row.
- **Future voice and messaging channels:** no effect. Nothing is built for them (NFR-032).
- **Follow-up:** `docs/architecture.md` sections 8.1 and 8.2 take the lock strengths, the counter and the response to a detected deadlock from `docs/data-model.md` sections 6.7 to 6.11.

## Revisit when

A second trigger is proposed; a deadlock between two engine commands is ever observed (`docs/data-model.md` section 6.11); or order writes at one restaurant are measured waiting on the counter row.

## Background for the owner

- **What problem it solves.** The accepted records and the approved data model would otherwise say slightly different things, and Codex reads both.
- **How it works.** Suppose staff press "Ready" on order 1042 and a faulty statement later tries to set it back to "Accepted". The engine's own update names the status it expects and would not do this; the trigger is the database refusing it even if some other statement tried.
- **Why it is appropriate here.** It changes no decision and adds one small, refusing-only mechanism.
- **What would happen without it.** A backward status change would be found afterwards by the integrity check, not prevented; and the lock rules would be silent on the reset.
- **When we would outgrow the simpler solution.** When editing confirmed orders or staff sign-in arrive, ADR-0008 is revisited as a whole and these refinements are folded into its successor.

**Sources** — `docs/data-model.md` sections 4.4, 4.8, 5.2, 6.7 to 6.11, 14 and 15, which cite the PostgreSQL documentation relied on (checked 2026-12-13).

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was proposed and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's acceptance of ADR-0012 and directions for the security design (2026-12-13)":

> I accept ADR-0012, provided it accurately consolidates the previously approved data model decisions.

The refinements above are the texts AM-1 and AM-2 of `docs/data-model.md` section 15.2, copied without change from the document the owner approved the same day. The owner asked for two clarifications before acceptance. Neither changed this record.

| Owner's point | Clarification |
|---|---|
| Whether restricted database roles (`postgres`, `app_migrator`, `app_runtime`) are part of the approved design | **They are not, and this record does not concern them.** ADR-0004, arrangement item 5, and the approved data model (section 10.5; DM-15, option (a)) keep one superuser in Stage A and leave a restricted role to Group 5. The owner's three-role arrangement is open as Q-027 and is put to the owner with `docs/security.md`; adopting it refines ADR-0004 item 5 and needs its own recorded decision |
| "Unrelated order status changes should not invalidate legitimate customer price confirmations" | **They do not.** Two separate counters exist per restaurant. `menu_revision` moves only on a menu or settings command and is what an order is priced against. `order_revision` moves on order creation, status change and deletion and feeds only the change stamp that tells an open page to read again. A confirmation compares the stored review with the cart and the menu (`docs/data-model.md` section 6.4); it never reads `order_revision`. Another diner's order being accepted makes this diner's page re-read and leaves the review confirmable |
