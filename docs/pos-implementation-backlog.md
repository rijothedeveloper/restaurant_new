# Native POS — implementation backlog (Stage E)

| | |
|---|---|
| **Status** | Draft |
| **Owner** | Claude (main session) |
| **Approved by / on** | — |
| **Last changed** | 2026-12-18 |

The task-level backlog the owner asked for on 2026-12-18, written from [pos-plan.md](pos-plan.md) as it stood at commit `029dca4`. The plan says *what* Stage E is and why. This document breaks each sub-phase into small pieces of work, each sized for one sitting.

**This backlog authorises nothing.** It is a Draft. Nothing in it is a `Ready` task, and the workflow lets Codex implement only `Ready` tasks in `tasks/`. Each entry here is the raw material for one `tasks/TASK-###` file. An entry becomes a task only after, in this order:

1. the owner starts Stage E (the gate in plan section 15.2);
2. the proposed changes PC-1 to PC-6 are decided (plan section 19.1);
3. the sub-phase's requirements are written and approved as `REQ-###`;
4. its specifications and decision records are approved;
5. the owner approves the slice's task plan.

**How to read it.**

- **IDs.** `PB-1nn` is E1, `PB-2nn` is E2, `PB-Hnn` is EH (Helcim), `PB-3nn` is E3, `PB-4nn` is E4. "PB" means POS backlog. They are not `TASK-###` numbers, which are never reused. Each entry names the plan item it comes from (`E1-03`).
- **Names are indicative.** Table names, addresses and file names show the intended shape. The binding versions are written in `docs/data-model.md` and `docs/api.md` when the sub-phase is taken up. File layout inside a task is Codex's routine decision (workflow, Approvals).
- **(p)** marks a provisional number, the owner's to set.
- **Hours** are founder hours with AI assistance, in the sense of plan section 16: specification, directing the implementation, review and rework. They are not Codex's running time. Each sub-phase's hours sum to the plan's range (section 12.2).
- **SA** means Stage A as approved: the engine's menu, carts, reviews, orders, statuses, clock and tick, and the staff dashboard. **PR-n** is a Stage C prerequisite from plan section 15.1. **UD-n** and **DR-n** are unresolved decisions, listed in section 11.

## 1. What this backlog does not do

- It does not re-specify anything Stage A already specifies. The menu, carts, reviews, orders, order statuses, the clock, the tick, the request pipeline, the database roles, migration validation and continuous integration are reused as they are (plan section 4).
- It adds no item that the plan does not contain. Where the plan leaves a choice open, the entry says so and points to section 11.
- It does not plan E5, embedded payments, or any remedy the plan makes conditional on a measurement (section 10).

## 2. Rules shared by every entry

### 2.1 Decisions every entry preserves

| Decision | Where | What it means for an entry |
|---|---|---|
| One engine; adapters call it and hold no rule | ADR-0002; the import contracts in `pyproject.toml` | Rules go in `engine/`. `web/` imports only `engine.commands`. A new adapter is a new import contract |
| Python, FastAPI, Pydantic; PostgreSQL; native SQL; plain-SQL migrations | ADR-0003, 0004, 0005 | SQL lives in `engine/data_access/`, the only code that imports the driver. A schema change is a dbmate migration plus the regenerated `db/schema.sql` |
| One application process; React served by it; the browser never computes money | ADR-0006 | No broker, cache, worker or second service. A screen shows amounts the engine returned |
| Every record owned by a restaurant | ADR-0007 | Every new table carries its restaurant, with composite keys; every test database has a second restaurant |
| One command, one transaction; cart → stored review → order | ADR-0008 | A till ticket is a cart; the confirmed total is the review; the sale is the order. Orders are never edited |
| An opaque holder key owns a cart | ADR-0009 | Each ticket on a register has its own key |
| The tick, and "nothing is announced inside a transaction" | ADR-0010 | Screens re-read on the tick. No new push channel |
| JSON over HTTP; reads are `GET`; a change is a `POST` naming one command and its target; expected outcomes are typed answers; generated types | ADR-0011 | New groups follow the same style. Stale generated types fail the checks |
| Runtime role with explicit grants; history immutable by privilege | ADR-0012, 0013 | Each migration grants exactly what `app_runtime` needs. Ledger tables get `INSERT` and `SELECT` only |
| The owner's decisions of 2026-12-18 | Plan sections 7.8, 8.3, 9.1, 19.5, 19.6 | Stack retained. Till in the browser. Network printers. Cloud-only and cloud-plus-hub both supported. Square, then Helcim. Rust only by the rule of plan section 7.8 |

### 2.2 Expected module map (indicative)

| Area | Expected location | Exists today |
|---|---|---|
| Engine commands — the only module adapters import | `engine/commands.py` | Yes |
| Engine rules for the till | `engine/pos/`: `checks`, `tenders`, `pricing`, `payments`, `refunds`, `drawer`, `kitchen`, `printing`, `staff`, `devices`, `audit`, `reports`, `integrity` | No |
| SQL | `engine/data_access/`, one module per table group | Package only |
| Payment port | `engine/pos/payment_port.py`: the operations and declared capabilities of plan section 9.4 | No |
| Provider adapters | A new root package `providers/`: `simulated`, `square`, `helcim`. Handed to the engine by the process that starts it, as the database connection is | No |
| Web adapters | `web/register/`, `web/kitchen/`, `web/print/`, `web/provider/`, `web/manage/`, `web/hub/` | `web/` is empty |
| Printer protocols | `web/print/`: one module for the chosen printer's protocol | No |
| Synchronisation | `engine/sync/`: outbox, counter, apply, positions, write mode | No |
| Founder commands and timed jobs | Wherever Stage A places founder commands; run from the terminal or an operating-system timer | Not yet built |
| Migrations | `db/migrations/<timestamp>_<name>.sql`; `db/schema.sql` | Yes |
| Screens | `frontend/src/register/`, `frontend/src/kitchen/`, `frontend/src/manage/`; generated API types | `frontend/src/` only |
| Tests | `tests/unit/`, `tests/integration/` (real PostgreSQL), `frontend/src/**/*.test.tsx` | Yes |
| Runbooks and documented manual checks | `docs/runbooks/` (location to be agreed) | No |

### 2.3 Behaviour every command already has

Stated once, so that entries list only what is particular to them.

- A command runs in one transaction. A database fault becomes a structured error with no database detail (TASK-002's `DatabaseFault`).
- A request passes the existing pipeline: host check, size limit, request identifier.
- A caller without the permission, a revoked device, or a target in another restaurant gets a refusal that reveals nothing.
- A target that has changed since the caller read it returns a typed "look again" outcome with the current state.
- Amounts are whole cents. No screen adds, multiplies or rounds money.

### 2.4 Common definition of done

Every entry inherits the workflow's definition of done (ready to merge, then complete) without change. In addition, for every entry in this backlog:

1. The financial integrity check (PB-125) reports zero after the entry's tests, once it exists.
2. No code outside `providers/` names a payment provider (from PB-112 on).
3. No screen computes a money value (the test of plan section 7.8, from PB-201 on).
4. From PB-306 on, the whole suite passes in cloud mode and in hub mode.
5. Any step that needs physical hardware is a documented manual check, written up with its measurements, and is not part of GitHub Actions.

Each entry's own "Definition of done" adds only what is particular to it, and names its review level. **Review level is Standard for every entry.** Focused reviews are named per entry: *payments*, *authentication*, *database migration*.

### 2.5 What an entry may never do

No real customer, no live payment credential, no real money, no purchase and no account is created by any entry. Where an entry needs hardware, a developer account or a provider's test account, it says so, and that step waits for the owner's authorisation at the time (workflow, production and real-world actions).

## 3. Sub-phases, sizes and order

| Sub-phase | Entries | Hours | Starts after |
|---|---|---|---|
| **E1** Foundation | PB-101 to PB-125 | 205–320 | SA; PR-2, PR-3; UD-1, UD-2; DR-1, DR-4 to DR-7, DR-12 |
| **E2** Counter-service till | PB-201 to PB-228 | 275–430 | E1; PR-1, PR-4, PR-5, PR-6; DR-8 |
| **EH** Helcim | PB-H01 to PB-H11 | 125–200 | E2; UD-8; DR-9 |
| **E3** Reliability and offline | PB-301 to PB-326 | 350–565 | E2. PB-301 to PB-304 complete the cloud-only deployment; PB-305 to PB-326 the cloud-plus-hub one (DR-10) |
| **E4** Full service | PB-401 to PB-422 | 300–450 | E2; PC-1 for PB-420 to PB-422 |
| **Total** | 112 entries | 1,255–1,965 | — |
| Outside the totals | PB-229, PB-230, PB-H12, PB-H13, PB-H14 | 46–84 | Each waits on a decision (section 11) |

```mermaid
flowchart LR
  SA[Stage A and the Stage C prerequisites] --> E1[E1 Foundation]
  E1 --> E2[E2 Counter-service till]
  E2 --> EH[EH Helcim]
  E2 --> E3a[E3 cloud-only part]
  E3a --> E3b[E3 store hub]
  E2 --> E4[E4 Full service]
```

Within a sub-phase the order of entries is free wherever "Dependencies" allows it (workflow: the order of tasks within an approved slice is a routine decision). The numbered groups inside each sub-phase — 5.1 to 5.7, for example — are the candidate slices: each ends in something the owner can see working.

## 4. Prerequisites that are not entries

| Needed | From | Needed by |
|---|---|---|
| Carts, reviews, orders, statuses, the clock, the tick, the staff dashboard, founder commands | SA | Everything |
| PR-1 Hosting over HTTPS, backups, basic monitoring | Stage C | E2 pilots; PB-118, PB-211 (provider callbacks need a public HTTPS address); E3 |
| PR-2 Staff sign-in | Stage C | PB-108 to PB-110 |
| PR-3 Enforced separation between restaurants | Stage C | PB-117 and every entry that stores money |
| PR-4 A real restaurant's menu, tax and hours | Stage C | PB-105's worked examples; E2 pilots |
| PR-5 Menu and settings edited by staff | Stage C | PB-206 |
| PR-6 Legal answers (Q-006, Q-007) | Owner; counsel | PB-105, PB-221; any real payment |
| PR-7 Whether Stage C takes online payment | Owner | If yes, PB-101, PB-104 and PB-112 to PB-116 are built in Stage C and E1 shrinks |

## 5. E1 — Foundation (PB-101 to PB-125, 205–320 hours)

Everything a till needs underneath, proven with a simulated provider and a simulated printer. No screen a cashier would use. Nothing installed in a restaurant.

### 5.1 Checks and tenders

#### PB-101 — Check and tender tables

*Plan item E1-01. Focused review: database migration.*

- **Objective and scope.** Add the tables that hold a bill and its payments. No behaviour yet beyond what the database itself refuses.
- **Dependencies.** SA (orders). DR-4.
- **Files and modules.** One migration; `db/schema.sql`; `engine/data_access/checks.py`; `tests/integration/test_checks_schema.py`.
- **Database and API.** New tables `checks` (restaurant, state `open`/`closed`/`voided`, type, opened by, stored totals), `check_orders` (which orders a check bills; one check per order), `tenders` (check, method, requested, approved, tip, surcharge and change in cents, provider account and reference, card brand, last four). `app_runtime` gets `INSERT` and `SELECT` on `tenders`, and no `UPDATE` or `DELETE`. No API.
- **Acceptance criteria.** (1) An order belongs to exactly one check. (2) A tender cannot be changed or deleted by the application's role. (3) A check and its orders cannot belong to different restaurants. (4) Amounts are non-negative whole cents. (5) The migration applies to an empty database and to the previous version.
- **Automated tests.** Privilege tests in the style of TASK-002; constraint tests for each refusal; migration validation.
- **Failure scenarios and edge cases.** A second check for one order; a tender on a voided check; a tender naming another restaurant's check; a zero-amount tender; a card tender with no provider reference.
- **Hours.** 10–15
- **Definition of done.** Common definition. The data model document describes these tables before the task is `Ready`.

#### PB-102 — Every order gets a check

*Plan item E1-01. Focused review: database migration.*

- **Objective and scope.** Creating an order also creates its check, in the same transaction. Existing orders are given one. Website and chat ordering behave exactly as before.
- **Dependencies.** PB-101.
- **Files and modules.** `engine/pos/checks.py`; the engine's confirm command; a data migration; existing confirm tests.
- **Database and API.** Data migration: one check per existing order. The order's payment state becomes a value worked out from its check's tenders (plan section 6). No new address; existing replies are unchanged in shape.
- **Acceptance criteria.** (1) Every order has exactly one check, old and new. (2) Every existing website, chat and staff test passes unchanged. (3) A pickup order that is unpaid still reports "due at pickup". (4) Confirming twice still creates one order and one check.
- **Automated tests.** The existing confirm and integrity suites, unchanged; a test that the migration is safe to run twice; a concurrency test of two confirms of one review.
- **Failure scenarios and edge cases.** Confirm fails after the order insert: no check is left behind. An order from the second restaurant. An order created during the migration.
- **Hours.** 10–15
- **Definition of done.** Common definition. The Stage A integrity check still reports zero.

#### PB-103 — Order types, and orders entered by staff

*Plan item E1-02.*

- **Objective and scope.** An order records its type (`pickup`, `counter`; `dine_in` is added in E4) and who entered it. A signed-in staff member can create a counter order while online ordering is closed. A diner still cannot.
- **Dependencies.** PB-102, PB-108. PC-2.
- **Files and modules.** `engine/pos/checks.py`; the engine's opening-hours rule; one migration; `tests/integration/test_order_types.py`.
- **Database and API.** `orders.order_type`, with `pickup` for every existing row; pickup fields apply only to pickup. The hours check takes the channel as an input. No address yet (PB-111).
- **Acceptance criteria.** (1) A staff member creates a counter order at an hour when the website refuses one. (2) The website's refusal is unchanged (OR-14). (3) The order stores its type and the staff member and device that entered it. (4) A counter order needs no pickup time.
- **Automated tests.** Hours rule for each channel with the clock set; type constraints; existing diner tests unchanged.
- **Failure scenarios and edge cases.** Staff without the permission; a counter order with a pickup time supplied; a restaurant with ordering paused by the founder.
- **Hours.** 10–14
- **Definition of done.** Common definition.

#### PB-104 — Recording tenders and closing a check

*Plan item E1-01. Focused review: payments.*

- **Objective and scope.** The engine commands that record a cash or external-card tender and close a check when it is paid exactly. Card payments through a provider come in PB-113.
- **Dependencies.** PB-101, PB-116. DR-4, DR-12.
- **Files and modules.** `engine/pos/tenders.py`, `engine/pos/checks.py`, `engine/commands.py`; `tests/integration/test_tenders.py`.
- **Database and API.** No new table. Commands: record a tender; close a check. A check closes in the same transaction as the tender that completes it.
- **Acceptance criteria.** (1) A check closes only when its tenders sum exactly to what it owes. (2) A tender that would overpay is refused, except cash, whose excess is recorded as change. (3) Two tenders racing on one check never overpay it. (4) A closed check accepts no tender.
- **Automated tests.** Racing-tender tests on real PostgreSQL, repeated many times; boundary tests at one cent under, exact and one cent over.
- **Failure scenarios and edge cases.** The connection drops after commit (PB-116 handles the repeat); a tender on a check with no orders; a check owing zero after a full discount.
- **Hours.** 10–16
- **Definition of done.** Common definition.

### 5.2 Pricing

#### PB-105 — Tax categories and tax lines

*Plan item E1-03. Focused review: database migration.*

- **Objective and scope.** An item carries a tax category; an order stores tax per rate. Replaces the single rate only where a restaurant needs more than one.
- **Dependencies.** SA (pricing). PR-4, PR-6 (Q-006).
- **Files and modules.** `engine/pos/pricing.py`; the engine's existing pricing; one migration; `tests/unit/test_tax.py`.
- **Database and API.** `tax_categories`, `order_tax_lines`. Every existing item gets the restaurant's present rate as its category. Reviews and orders show tax by rate.
- **Acceptance criteria.** (1) Every row of the agreed worked-example table gives the exact cents. (2) A restaurant with one rate produces the same totals as today, to the cent. (3) Tax lines sum to the order's tax.
- **Automated tests.** The worked-example table as data-driven tests; generated cases that tax lines always sum to the total; the Stage A ordering examples unchanged.
- **Failure scenarios and edge cases.** A zero-rate category; an item with no category; rounding at half a cent; a rate changed between review and confirm (the existing "price changed" outcome applies).
- **Hours.** 10–16
- **Definition of done.** Common definition. The worked examples are agreed with the owner and checked against a real receipt (PR-4).

#### PB-106 — Discounts and service charges

*Plan item E1-03.*

- **Objective and scope.** A discount, a service charge or a free item is a record appended to a check, with a person and a reason. Nothing is edited.
- **Dependencies.** PB-101, PB-108.
- **Files and modules.** `engine/pos/pricing.py`, `engine/pos/checks.py`; one migration; `tests/integration/test_adjustments.py`.
- **Database and API.** `check_adjustments` (kind, amount or percentage, reason, person, approver), insert-only. Whether an adjustment changes the taxable amount is a stored fact per kind (Q-006).
- **Acceptance criteria.** (1) What a check owes equals lines plus tax plus service charges less discounts, exactly. (2) A total is never negative. (3) A fully discounted check owes zero and can be closed. (4) An adjustment cannot be changed or deleted.
- **Automated tests.** Worked examples; generated cases; privilege tests.
- **Failure scenarios and edge cases.** A discount larger than the check; two discounts applied at once by two tills; a percentage that produces a fraction of a cent; an adjustment on a closed check.
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-107 — Tips and even splits

*Plan item E1-03.*

- **Objective and scope.** A tip is its own amount on a tender, never part of sales or tax. An even split gives the odd cent to the first share, by rule.
- **Dependencies.** PB-104. DR-12.
- **Files and modules.** `engine/pos/pricing.py`, `engine/pos/tenders.py`; `tests/unit/test_splits.py`.
- **Database and API.** Uses `tenders.tip_cents`. A read that returns the shares for a split in N.
- **Acceptance criteria.** (1) $10.00 split three ways gives $3.34, $3.33, $3.33. (2) Shares always sum to the total. (3) A tip changes neither sales nor tax. (4) A tender's approved amount equals its share plus its tip plus its surcharge (integrity rule 12).
- **Automated tests.** Generated cases for totals from 1 cent upward and for 2 to 20 shares.
- **Failure scenarios and edge cases.** More shares than cents; a split of zero; a tip on a cash tender; a negative tip.
- **Hours.** 10–18
- **Definition of done.** Common definition.

### 5.3 Staff, roles and devices

#### PB-108 — Roles and permissions in the engine

*Plan item E1-04. Focused review: authentication.*

- **Objective and scope.** Every till command checks a named permission inside the engine. The default is refusal.
- **Dependencies.** PR-2. DR-1.
- **Files and modules.** `engine/pos/staff.py`, `engine/commands.py`; one migration; `tests/integration/test_permissions.py`.
- **Database and API.** `roles`, `staff_assignments` (a person's role at one restaurant). Permissions are a fixed list in code; roles are data.
- **Acceptance criteria.** (1) A command without its permission is refused by the engine even when sent straight to the API. (2) A new command with no permission declared fails a test. (3) A role at one restaurant grants nothing at another.
- **Automated tests.** A generated matrix: every command against every role; the second-restaurant fixture.
- **Failure scenarios and edge cases.** A staff member whose assignment was removed mid-shift; a role with no permissions; a permission renamed.
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-109 — Device pairing and registers

*Plan item E1-05. Focused review: authentication.*

- **Objective and scope.** A manager pairs a screen or a printer once. The device then holds a long random credential that can be revoked. A register is a named till position.
- **Dependencies.** PB-108. DR-1.
- **Files and modules.** `engine/pos/devices.py`; `web/manage/`; one migration; `tests/integration/test_devices.py`.
- **Database and API.** `devices`, `registers`. Indicative: `POST /api/manage/devices/pairing-codes`, `POST /api/manage/devices/{device}/revoke`, and an address a new device calls with its code.
- **Acceptance criteria.** (1) A pairing code works once and for ten minutes (p). (2) A revoked device's next request is refused. (3) The credential is stored only as a hash. (4) A device belongs to one restaurant.
- **Automated tests.** Code reuse, expiry with the clock set, revocation, wrong restaurant.
- **Failure scenarios and edge cases.** Two devices using one code at once; a code guessed by brute force (rate limit); a device paired, then its restaurant's module switched off.
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-110 — PIN sign-in on a paired device

*Plan item E1-04. Focused review: authentication.*

- **Objective and scope.** Counter staff identify themselves by PIN on a paired device. A PIN never works from an unpaired device.
- **Dependencies.** PB-108, PB-109. PR-2.
- **Files and modules.** `engine/pos/staff.py`; `web/register/`; `tests/integration/test_pin.py`.
- **Database and API.** PINs stored as a slow, salted hash on `staff_assignments`; failed-attempt counts. Indicative: `POST /api/register/session`, `POST /api/register/session/lock`.
- **Acceptance criteria.** (1) Five wrong PINs lock that person on that device for five minutes (p). (2) A PIN from an unpaired device is refused without revealing whether it was right. (3) The till locks after a set idle time. (4) Two staff with the same PIN at one restaurant cannot exist.
- **Automated tests.** Lock-out and release with the clock set; unpaired device; timing of right and wrong PINs is not distinguishable in the reply.
- **Failure scenarios and edge cases.** A lock-out used to block a colleague; a PIN changed while its owner is signed in; a manager's full sign-in used on a till.
- **Hours.** 8–12
- **Definition of done.** Common definition.

#### PB-111 — The register API group and module switches

*Plan items E1-02, E1-10.*

- **Objective and scope.** The till's own API group, with the paired device and the signed-in person on every command, and a per-restaurant switch that turns the till off.
- **Dependencies.** PB-103, PB-110.
- **Files and modules.** `web/register/`; an import contract for it in `pyproject.toml`; generated types; one migration; `tests/integration/test_register_api.py`.
- **Database and API.** `module_switches`. Group `/api/register/…`, in the style of ADR-0011. First commands: open a ticket (a cart with its own holder key), add and change lines, build a review, confirm.
- **Acceptance criteria.** (1) Every command records the staff member and the device (NFR-030). (2) With the till module off, the group refuses with a typed outcome and website ordering is unaffected. (3) `web/register` imports only `engine.commands`. (4) The generated types match the contract.
- **Automated tests.** Contract tests per command; the import check; module off and on.
- **Failure scenarios and edge cases.** A ticket opened by one register and changed by another; a ticket whose staff member signs out; a request without a JSON body.
- **Hours.** 7–11
- **Definition of done.** Common definition. `docs/api.md` describes the group before the task is `Ready`.

### 5.4 Payment boundary and simulated provider

#### PB-112 — The payment port and declared capabilities

*Plan item E1-06. Focused review: payments.*

- **Objective and scope.** One interface, in the engine's own terms, for everything a provider does, and the list of capabilities an adapter declares (plan section 9.4). No provider yet.
- **Dependencies.** DR-5.
- **Files and modules.** `engine/pos/payment_port.py`; the new package `providers/` and its import contracts; `tests/unit/test_port_contract.py`.
- **Database and API.** None.
- **Acceptance criteria.** (1) The engine imports no provider adapter. (2) No module outside `providers/` contains a provider's name — checked mechanically. (3) Amounts cross the port in whole cents. (4) The till's readable capability list contains exactly the eight of plan section 9.4.
- **Automated tests.** The import contracts; a test that fails when a provider name appears outside `providers/`.
- **Failure scenarios and edge cases.** An adapter that omits a capability; an adapter that declares "cancel" and then cannot; an amount passed as a decimal.
- **Hours.** 8–12
- **Definition of done.** Common definition. The decision record for the boundary is accepted first.

#### PB-113 — Payment attempts and their states

*Plan item E1-06. Focused reviews: payments, database migration.*

- **Objective and scope.** A card payment is an attempt record written and committed before anything is sent. One attempt per terminal at a time. The states of plan section 9.5.
- **Dependencies.** PB-104, PB-112, PB-117.
- **Files and modules.** `engine/pos/payments.py`; one migration; `tests/integration/test_payment_attempts.py`.
- **Database and API.** `card_terminals`, `payment_attempts` (unique label, terminal, requested amount, state), `payment_attempt_events` (insert-only). A unique rule: one unfinished attempt per terminal. Indicative: `POST /api/register/checks/{check}/card-payments`, `GET /api/register/card-payments/{attempt}`, `POST …/cancel`.
- **Acceptance criteria.** (1) An attempt reaches one final state, once. (2) While an attempt is unknown, its check cannot be closed and its terminal takes no new request. (3) The approved amount is stored as reported, apart from the requested amount. (4) Approval records the tender and, if the check is then paid, closes it — in one transaction.
- **Automated tests.** Every transition; every forbidden transition; two tills starting a payment on one terminal; two tills paying one check.
- **Failure scenarios and edge cases.** The process stops between the commit and the send; an approval for more or less than requested; a final state reported twice; cancel after approval.
- **Hours.** 10–14
- **Definition of done.** Common definition.

#### PB-114 — The simulated provider

*Plan item E1-06.*

- **Objective and scope.** A provider adapter that needs no network and can be told to approve, decline, cancel, time out, answer late, answer twice, or approve a different amount. The pattern of REQ-085.
- **Dependencies.** PB-112.
- **Files and modules.** `providers/simulated.py`; a founder command to set its next behaviour; `tests/integration/test_simulated_provider.py`.
- **Database and API.** None, or one small table for scripted behaviour in tests.
- **Acceptance criteria.** (1) It produces every transition of plan section 9.5. (2) It can declare each capability on or off. (3) It is the default in every test run and cannot be selected for a restaurant marked live.
- **Automated tests.** One test suite written against the port, run against the simulator. The same suite is reused for Square and Helcim.
- **Failure scenarios and edge cases.** A scripted behaviour left set between tests; a simulated approval for an attempt that does not exist.
- **Hours.** 8–12
- **Definition of done.** Common definition.

#### PB-115 — Settling unknown outcomes

*Plan item E1-06. Focused review: payments.*

- **Objective and scope.** One engine command that reads a payment from its provider and applies the result once. It is called by the till's question, by a provider's notification, and by a timed job. A manager may settle by hand, with an override.
- **Dependencies.** PB-113, PB-114, PB-124. DR-7.
- **Files and modules.** `engine/pos/payments.py`; `web/provider/`; a founder command for the timed job; one migration; `tests/integration/test_settling.py`.
- **Database and API.** `provider_notifications` (provider, its identifier, received, acted on), unique per provider. Indicative: `POST /api/provider/{provider}/notifications`.
- **Acceptance criteria.** (1) A notification delivered twice changes nothing. (2) A notification is never believed for an amount: the provider is asked. (3) An attempt unknown for ten minutes (p) is listed for the founder. (4) A manual settlement names two people and a reason.
- **Automated tests.** The three callers racing on one attempt; duplicate and out-of-order notifications; the timed job run twice.
- **Failure scenarios and edge cases.** The provider is down when asked; a notification for an attempt of another restaurant; a result that arrives after a manual settlement.
- **Hours.** 8–12
- **Definition of done.** Common definition. How timed jobs run is decided first (DR-7).

#### PB-116 — Repeat-safe money commands

*Plan item E1-07. Focused review: payments.*

- **Objective and scope.** A money command carries a label. Sending it twice has the effect of sending it once. Cart commands keep today's rule and get no label.
- **Dependencies.** PB-101. DR-4.
- **Files and modules.** `engine/pos/tenders.py`; `web/register/`; one migration; `tests/integration/test_repeat_safe.py`.
- **Database and API.** A table of labels with the stored result, per restaurant. A required header or field on money commands only.
- **Acceptance criteria.** (1) The same label and content returns the first result. (2) The same label with different content is refused. (3) Proven by dropping the connection after the commit and retrying. (4) A label of one restaurant means nothing in another.
- **Automated tests.** Drop-after-commit; concurrent identical commands; different content under one label.
- **Failure scenarios and edge cases.** A label reused weeks later; a label on a command that failed validation; two tills generating the same label.
- **Hours.** 6–10
- **Definition of done.** Common definition.

### 5.5 Provider accounts and Square in its sandbox

#### PB-117 — Provider accounts and encrypted credentials

*Plan item E1-14. Focused reviews: payments, authentication, database migration.*

- **Objective and scope.** One restaurant's connection to one provider, with its states (plan section 9.6), and credentials that are encrypted with a key held outside the database.
- **Dependencies.** PB-112. PR-3. DR-6. UD-4.
- **Files and modules.** `engine/pos/payments.py`; `engine/data_access/provider_accounts.py`; `web/manage/`; one migration; `tests/integration/test_provider_accounts.py`.
- **Database and API.** `provider_accounts`, and `provider_credentials` in a separate, tightly granted table. At most one account taking in-person payments and one taking online payments per restaurant. Indicative: `/api/manage/provider-accounts/…`.
- **Acceptance criteria.** (1) Two restaurants, each on its own account: neither's payments reach the other's (PY-2). (2) A marked value planted as a credential appears in no log, error or export (PY-10). (3) An expired or revoked credential suspends the account and alerts the founder. (4) An account is never deleted while a tender refers to it.
- **Automated tests.** The planted-value search; the two-restaurant run; each state transition.
- **Failure scenarios and edge cases.** The encryption key is missing at start-up (the application refuses to start, fail closed); two accounts marked as taking payments at once; a credential shown again after entry.
- **Hours.** 7–12
- **Definition of done.** Common definition. The security design covers key handling before the task is `Ready`.

#### PB-118 — Square adapter, in Square's sandbox

*Plan item E1-13. Focused review: payments.*

- **Objective and scope.** The Square adapter behind the port, exercised only against Square's sandbox and its test terminals. A seller connects by Square's own sign-in. No real terminal yet (PB-211).
- **Dependencies.** PB-114, PB-115, PB-117. PR-1 (a public HTTPS address for the sign-in return and for notifications). PA-3. A Square developer account, which needs the owner's authorisation.
- **Files and modules.** `providers/square.py`; `web/provider/`; a founder command that renews access; `tests/integration/test_square_sandbox.py`, kept out of the default run.
- **Database and API.** None new. The sign-in return address and the notification address under `/api/provider/square/…`.
- **Acceptance criteria.** (1) The suite of PB-114 passes against the sandbox's test terminals, for the outcomes the sandbox can produce. (2) Access is renewed by the timed job well before 30 days. (3) Only the permissions of plan section 9.6 are requested. (4) A notification with a wrong signature changes nothing (PY-7).
- **Automated tests.** The port suite with recorded sandbox replies in the default run; the live sandbox run started by hand, with no paid usage.
- **Failure scenarios and edge cases.** The seller refuses a permission; the seller revokes access; the renewal fails three times; a notification arrives before the reply to the request that caused it.
- **Hours.** 8–13
- **Definition of done.** Common definition. Sandbox credentials are in no committed file.

### 5.6 Print queue and hardware trial

#### PB-119 — Print queue and print jobs

*Plan item E1-09. Focused review: database migration.*

- **Objective and scope.** A print job is a record: which printer, what kind (drawer, receipt, kitchen ticket), what to print, its state and its attempts. A job is handed to a printer once.
- **Dependencies.** PB-109.
- **Files and modules.** `engine/pos/printing.py`; one migration; `tests/integration/test_print_queue.py`.
- **Database and API.** `printers` (with a secret address token), `print_jobs`, `print_job_events`. States: waiting, handed over, printed, failed, unknown (plan section 7.7).
- **Acceptance criteria.** (1) A job is handed over once, even when two requests ask at the same instant. (2) The drawer job is separate from the receipt job and goes first. (3) A reprint is a new job, marked as a reprint, and never opens a drawer. (4) A printer silent for 30 seconds (p) is shown as offline.
- **Automated tests.** Two simultaneous fetches; ordering of drawer and receipt jobs; the offline timer with the clock set.
- **Failure scenarios and edge cases.** A job for a retired printer; a printer token guessed; a job created for another restaurant's printer.
- **Hours.** 8–12
- **Definition of done.** Common definition.

#### PB-120 — Simulated printer and the rule for lost confirmations

*Plan item E1-09.*

- **Objective and scope.** A simulated printer that asks, stalls, fails, prints without confirming, confirms twice and reports late. The engine settles an unknown job from the printer's later reports, then by the rule for its kind.
- **Dependencies.** PB-119.
- **Files and modules.** `engine/pos/printing.py`; a test double under `tests/`; `tests/integration/test_print_outcomes.py`.
- **Database and API.** None new.
- **Acceptance criteria.** (1) With its confirmation dropped, a job is settled as printed when a later report shows it finished. (2) A kitchen ticket still unknown after 20 seconds (p) is sent again once, as a new job marked "COPY". (3) A receipt and a drawer job are never sent again by themselves. (4) A drawer never opens twice for one tender.
- **Automated tests.** Each simulated behaviour for each kind of job; a confirmation that arrives after the copy was sent.
- **Failure scenarios and edge cases.** Paper out reported with no confirmation; the printer restarts mid-job; two confirmations for one job.
- **Hours.** 7–12
- **Definition of done.** Common definition.

#### PB-121 — Protocol adapter for the chosen printer

*Plan items E1-09, E1-12.*

- **Objective and scope.** The address a real printer asks for work and reports results to, for the one printer model chosen for the reference kit — Star's CloudPRNT or Epson's Server Direct Print.
- **Dependencies.** PB-119, PB-120. PA-20. The kit's purchase, which needs the owner's authorisation.
- **Files and modules.** `web/print/`; `tests/integration/test_print_protocol.py`, against recorded exchanges.
- **Database and API.** Group `/api/print/…`: ask for the next job; fetch it; report a result. Authentication is the secret token in the printer's address.
- **Acceptance criteria.** (1) The job's identifier is the token the printer reports back. (2) A repeated result report changes nothing. (3) A status report of "paper out" or "cover open" fails the job at once. (4) The exact retry behaviour of the chosen model and firmware when it reports a result is written down.
- **Automated tests.** Recorded exchanges for a normal job, a lost confirmation, a repeated confirmation and an error status.
- **Failure scenarios and edge cases.** A printer on old firmware that omits the token; a printer that fetches a job and never reports; a request with a valid token for a printer since retired.
- **Hours.** 5–8
- **Definition of done.** Common definition.

#### PB-122 — Hardware trial on the development kit

*Plan item E1-12. Documented manual check.*

- **Objective and scope.** Measure the receipt, the kitchen ticket and the drawer on real hardware against the targets of plan section 7.7, and decide the print path.
- **Dependencies.** PB-121. PA-5, PA-20, PA-23.
- **Files and modules.** A measurement script under `tools/`; the write-up under `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) 200 timed actions of each kind, and 20 of each checked by slow-motion video. (2) The drawer is measured against the goal of 500 milliseconds and the threshold of one second for 95% of openings. (3) 1,000 jobs with faults injected: no kitchen ticket lost, no unmarked duplicate, no drawer opened without a reason. (4) If a target fails, the remedies of plan section 7.7 are tried in order and each result recorded. (5) The print path is decided and written down.
- **Automated tests.** The measurement script's own arithmetic. The trial itself is manual.
- **Failure scenarios and edge cases.** Replies dropped, power cut, paper out, cable pulled; the time from the cashier's press to the server's commit recorded separately.
- **Hours.** 5–8
- **Definition of done.** Common definition. The decision record for the printing path (DR-8) is proposed from these results.

### 5.7 Audit, overrides and the integrity check

#### PB-123 — Audit trail

*Plan item E1-08. Focused review: database migration.*

- **Objective and scope.** Voids, refunds, discounts, no-sales, price changes, drawer counts, overrides and sign-ins are appended records that the application's role cannot change.
- **Dependencies.** PB-108.
- **Files and modules.** `engine/pos/audit.py`; one migration; `tests/integration/test_audit.py`.
- **Database and API.** `audit_records`, insert-only for `app_runtime`. A read for managers under `/api/manage/audit`.
- **Acceptance criteria.** (1) `app_runtime` cannot update or delete an audit record (tested as TASK-002 tests privileges). (2) Each listed action writes its record in the same transaction as the action. (3) A record names the person, the device and the reason.
- **Automated tests.** Privilege tests; one test per audited action that the record exists and is complete.
- **Failure scenarios and edge cases.** An action that fails after writing its audit record (both are undone); an audited action with an empty reason; a reason longer than its limit.
- **Hours.** 6–9
- **Definition of done.** Common definition.

#### PB-124 — Manager overrides

*Plan item E1-08. Focused review: authentication.*

- **Objective and scope.** A manager's PIN on the same till approves one named action. The record holds both people, the action and the reason.
- **Dependencies.** PB-110, PB-123.
- **Files and modules.** `engine/pos/staff.py`, `engine/pos/audit.py`; one migration; `tests/integration/test_overrides.py`.
- **Database and API.** `overrides`, insert-only. An override is supplied with the command it approves, and is good for that command only.
- **Acceptance criteria.** (1) An override names two different people. (2) It cannot be reused for a second action. (3) A manager cannot approve their own action where the rule requires a second person. (4) The manager's PIN is subject to the same lock-out.
- **Automated tests.** Reuse, self-approval, wrong permission, lock-out.
- **Failure scenarios and edge cases.** The approved action fails: the override is not consumed. An override for a larger amount than was approved.
- **Hours.** 6–9
- **Definition of done.** Common definition.

#### PB-125 — Financial integrity check

*Plan item E1-11.*

- **Objective and scope.** A founder command that reports every breach of the integrity rules of plan section 10.3 that apply so far, in the manner of REQ-081.
- **Dependencies.** PB-104, PB-106, PB-107, PB-113.
- **Files and modules.** `engine/pos/integrity.py`; a founder command; broken fixtures under `tests/`; `tests/integration/test_integrity.py`.
- **Database and API.** Read-only. Runs as `app_runtime`.
- **Acceptance criteria.** (1) It reports each rule separately, with a count and the offending records. (2) Zero on the test data. (3) Each rule detects its own deliberately broken fixture. (4) Rules added by later entries extend this command; none is checked elsewhere.
- **Automated tests.** One broken fixture per rule; a clean run after the whole suite.
- **Failure scenarios and edge cases.** A very large day of data; a check in flight while the command runs (it reads committed data only).
- **Hours.** 8–12
- **Definition of done.** Common definition. From here on, the check runs after every test run and before every acceptance.

## 6. E2 — Counter-service till (PB-201 to PB-228, 275–430 hours)

A cashier takes an order, takes cash or card, the kitchen receives it, and the day closes with numbers that agree.

### 6.1 Register screens

#### PB-201 — Register shell: sign-in, layout, connection state

*Plan item E2-01.*

- **Objective and scope.** The till's page: PIN sign-in, the touch layout, who is signed in, the lock, and the connection indicator. No selling yet.
- **Dependencies.** PB-110, PB-111.
- **Files and modules.** `frontend/src/register/`; generated API types; `frontend/src/register/*.test.tsx`.
- **Database and API.** None new. Uses the register session commands and `GET /api/stream/…` with a register channel.
- **Acceptance criteria.** (1) Usable from 1024×768 upward, with touch targets at the size the UI design sets. (2) "Reconnecting" shows when no tick has arrived for five seconds, as the dashboard does (ADR-0010). (3) The page locks after the idle time and on request. (4) The header names the restaurant, the register and the person.
- **Automated tests.** Component tests for sign-in, lock and connection states; one end-to-end sign-in.
- **Failure scenarios and edge cases.** The device was revoked while the page was open; the tab was hidden for an hour; two people sign in on one till in turn.
- **Hours.** 12–18
- **Definition of done.** Common definition. The UI design document covers the register before the task is `Ready`.

#### PB-202 — Ringing a ticket

*Plan item E2-01.*

- **Objective and scope.** Menu grid, options, quantities and notes; the running ticket; confirm. A ticket is a cart, and the sale is created by the existing review and confirm.
- **Dependencies.** PB-201, PB-103.
- **Files and modules.** `frontend/src/register/`; `web/register/`; tests beside them.
- **Database and API.** None new. The ticket commands of PB-111.
- **Acceptance criteria.** (1) A trained person rings the standard five-item test order, with options, in under 30 seconds (p). (2) The running total is always the engine's; the page computes none. (3) An unavailable item cannot be added, and says why. (4) A price that changed before confirm is shown as the engine's "changed" outcome, never silently.
- **Automated tests.** Component tests for the grid, options and ticket; an end-to-end ring of the standard order; the no-arithmetic test of plan section 7.8.
- **Failure scenarios and edge cases.** An item made unavailable mid-ticket; a required option not chosen; a note at its length limit; the connection dropping between two lines (the ticket is read again, never resent blindly).
- **Hours.** 16–26
- **Definition of done.** Common definition.

#### PB-203 — Held tickets

*Plan item E2-02.*

- **Objective and scope.** Hold a ticket, list held tickets, recall one. Each held ticket is its own cart with its own holder key.
- **Dependencies.** PB-202.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** A name and a "held by" on the ticket. Indicative: `POST /api/register/tickets/{ticket}/hold`, `GET /api/register/tickets`.
- **Acceptance criteria.** (1) A held ticket survives closing the browser. (2) Two held tickets never mix lines. (3) A ticket recalled on a second register is no longer changeable on the first. (4) Held tickets older than the business day are listed for a manager.
- **Automated tests.** Hold and recall across two sessions; two registers recalling one ticket at once.
- **Failure scenarios and edge cases.** A held ticket whose item has since become unavailable; a held ticket whose owner has left; twenty held tickets.
- **Hours.** 8–12
- **Definition of done.** Common definition.

#### PB-204 — Payment screen

*Plan items E2-03, E2-05.*

- **Objective and scope.** Choose cash, card or external card; split a check across tenders; see what is still owed and the change due.
- **Dependencies.** PB-202, PB-104, PB-107, PB-113. DR-12.
- **Files and modules.** `frontend/src/register/`; `web/register/`.
- **Database and API.** None new. Tender and card-payment commands of PB-104 and PB-113.
- **Acceptance criteria.** (1) What is owed, each tender and the change come from the engine. (2) The actions shown follow the adapter's declared capabilities: no Cancel button where the provider cannot cancel. (3) An unknown card payment shows a plain message and blocks closing. (4) Cash plus card, and three cards, each close a check exactly.
- **Automated tests.** Component tests with each capability on and off; end-to-end split tender against the simulated provider.
- **Failure scenarios and edge cases.** The customer changes their mind after one of three tenders; the amount typed for cash is less than owed; the page is reloaded mid-payment.
- **Hours.** 12–18
- **Definition of done.** Common definition.

#### PB-205 — One order list for every channel

*Plan item E2-10.*

- **Objective and scope.** Website, chat and till orders in one list on the staff dashboard, with their channel and payment state. Accept, ready and collected work for each.
- **Dependencies.** PB-102, PB-103. SA (the dashboard).
- **Files and modules.** The staff adapter and dashboard screens; `engine/commands.py` read.
- **Database and API.** `GET /api/staff/orders` gains the channel, the order type and the payment state. No new command.
- **Acceptance criteria.** (1) Every order appears once, whatever its channel (M-3). (2) Payment state is worked out from the check's tenders. (3) Existing dashboard behaviour and alerts are unchanged for website orders.
- **Automated tests.** The existing dashboard tests unchanged; new tests for a till order and a paid order.
- **Failure scenarios and edge cases.** A counter order that needs no acceptance; a paid order then refunded; many orders in one tick.
- **Hours.** 12–18
- **Definition of done.** Common definition. A change to an approved contract (`docs/api.md`) is approved first.

#### PB-206 — Item availability from the till

*Plan item E2-12.*

- **Objective and scope.** A permitted staff member marks an item unavailable or available from the till.
- **Dependencies.** PB-202. PR-5.
- **Files and modules.** `web/register/`; `frontend/src/register/`. The engine's existing availability command.
- **Database and API.** None new in the engine. One register command that calls it.
- **Acceptance criteria.** (1) An item marked unavailable leaves the website and chat within one tick (BR-008). (2) The change is in the menu's change history with the person who made it. (3) It needs its permission.
- **Automated tests.** The change seen by a diner read after one tick; permission refusal.
- **Failure scenarios and edge cases.** The item is in a held ticket; two tills change it at once; it is in a diner's cart (existing rule applies).
- **Hours.** 4–8
- **Definition of done.** Common definition.

#### PB-207 — Several registers

*Plan item E2-13.*

- **Objective and scope.** Two tills in one restaurant behave correctly on the same check, ticket and drawer rules. The loser of a race is told to look again.
- **Dependencies.** PB-204.
- **Files and modules.** `tests/integration/test_two_registers.py`; small screen changes for the "look again" outcome.
- **Database and API.** None.
- **Acceptance criteria.** (1) The concurrency tests of plan section 14 pass: no double payment, no lost tender, no over-refund. (2) A second till shows a check's new state within one tick. (3) Each till has its own register and drawer session.
- **Automated tests.** Racing commands repeated many times on real PostgreSQL; an end-to-end test with two browser sessions.
- **Failure scenarios and edge cases.** Both tills close one check; one voids while the other pays; one till offline while the other works.
- **Hours.** 6–10
- **Definition of done.** Common definition.

### 6.2 Cash and drawer sessions

#### PB-208 — Drawer sessions

*Plan item E2-07. Focused review: database migration.*

- **Objective and scope.** A drawer is opened with a counted float and closed with a count entered before the expected figure is shown.
- **Dependencies.** PB-109, PB-123. DR-12.
- **Files and modules.** `engine/pos/drawer.py`; `web/register/`; one migration; `tests/integration/test_drawer_sessions.py`.
- **Database and API.** `drawer_sessions`, `cash_movements` (insert-only). One open session per register. Indicative: `POST /api/register/drawer-sessions`, `POST …/{session}/close`.
- **Acceptance criteria.** (1) One open session per register, enforced by the database. (2) The expected figure is not returned until a count is recorded. (3) Variance equals counted minus expected, where expected is the float plus the movements (integrity rule 6). (4) A closed session accepts no movement.
- **Automated tests.** Opening twice; the blind count; variance examples; two tills closing one session.
- **Failure scenarios and edge cases.** A session left open overnight; a count of zero; a negative float.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-209 — Cash tender, change and the drawer

*Plan item E2-03. Focused review: payments.*

- **Objective and scope.** A cash tender records the amount handed over and the change, writes a movement to the open session, and queues a drawer job — all in one transaction. A permitted no-sale opens the drawer and is recorded.
- **Dependencies.** PB-104, PB-119, PB-208.
- **Files and modules.** `engine/pos/tenders.py`, `engine/pos/drawer.py`, `engine/pos/printing.py`; `tests/integration/test_cash_tender.py`.
- **Database and API.** None new. Indicative: `POST /api/register/drawer-sessions/{session}/no-sale`.
- **Acceptance criteria.** (1) Change equals cash handed over minus what is owed. (2) With no session open, a cash tender is refused. (3) The drawer opens only for a cash tender, a cash refund or a recorded no-sale. (4) Every drawer opening has a reason and a person (integrity rule 15).
- **Automated tests.** Tender with and without a session; the drawer job created exactly once per tender, including under retry.
- **Failure scenarios and edge cases.** The drawer job's outcome is unknown: it is not repeated, and "Open drawer" is a recorded action. Cash less than owed on a split check.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-210 — Paid in, paid out and cash refunds

*Plan item E2-07.*

- **Objective and scope.** Cash put into or taken from the drawer for a reason other than a sale, and cash given back for a refund.
- **Dependencies.** PB-208.
- **Files and modules.** `engine/pos/drawer.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** Uses `cash_movements`. Indicative: `POST /api/register/drawer-sessions/{session}/paid-in`, `…/paid-out`.
- **Acceptance criteria.** (1) Each movement needs a reason and its permission. (2) Above a set amount (p) it needs an override. (3) Movements appear in the session's expected figure and in the day's report.
- **Automated tests.** Permission, override threshold at the boundary, effect on variance.
- **Failure scenarios and edge cases.** A paid-out larger than the drawer's expected cash; a movement with an empty reason; a movement while the session is being closed.
- **Hours.** 10–15
- **Definition of done.** Common definition.

### 6.3 Square on a real terminal, and reconciliation

#### PB-211 — Card on a real Square Terminal

*Plan item E2-04. Focused review: payments. Includes documented manual checks.*

- **Objective and scope.** Pair a Square Terminal by a device code from the product, take a payment on it, cancel one, and read back a tip added on the terminal.
- **Dependencies.** PB-118. PR-1. A Square Terminal, and a Square seller account in test use, each needing the owner's authorisation.
- **Files and modules.** `providers/square.py`; `web/manage/` (pair, test, retire a terminal); `frontend/src/manage/`.
- **Database and API.** Uses `card_terminals`. Indicative: `POST /api/manage/card-terminals`, `POST …/{terminal}/retire`.
- **Acceptance criteria.** (1) Every case of PB-113 is repeated on the terminal. (2) With the network pulled during a payment there is no second charge, and the attempt settles after reconnection. (3) A tip added on the terminal is stored apart from the sale. (4) Cancel from the till never charges; if the customer had already paid, the payment completes and is shown. (5) A scan of the schema and of that day's logs finds no card number, expiry date or security code (PY-13).
- **Automated tests.** The port suite against recorded replies. The terminal checks are manual and written up.
- **Failure scenarios and edge cases.** The terminal is asleep, on old software, or signed out; the checkout completes for a different total; a code generated and never used.
- **Hours.** 18–28
- **Definition of done.** Common definition. No real card and no live payment without the owner's authorisation for that test.

#### PB-212 — Split tender with cards

*Plan item E2-05. Focused review: payments.*

- **Objective and scope.** Several card payments on one check, one terminal request per share, and cash beside them.
- **Dependencies.** PB-204, PB-211.
- **Files and modules.** `engine/pos/payments.py`; `tests/integration/test_split_card.py`.
- **Database and API.** None new.
- **Acceptance criteria.** (1) Three cards on one check close it only when paid exactly. (2) A declined share leaves the others in place. (3) A share is never sent to a terminal that has an unfinished attempt.
- **Automated tests.** Sequences of approve, decline and cancel across three shares; two tills sharing one check.
- **Failure scenarios and edge cases.** The last share is approved for more than requested; one share stays unknown; the customer leaves after two of three.
- **Hours.** 7–10
- **Definition of done.** Common definition.

#### PB-213 — Daily reconciliation with the provider

*Plan item E2-14. Focused review: payments.*

- **Objective and scope.** A timed job that compares the product's tenders and refunds with the provider's for a day, per account, and reports three lists.
- **Dependencies.** PB-211. DR-7.
- **Files and modules.** `engine/pos/reports.py`; `providers/square.py` (list a day's payments); a founder command.
- **Database and API.** A stored result per day and account. A read under `/api/manage/reconciliation`.
- **Acceptance criteria.** (1) On a clean day the three lists — ours without theirs, theirs without ours, amounts that differ — are empty (PY-14). (2) A planted difference of each kind is reported. (3) An unfinished attempt is not reported as a difference.
- **Automated tests.** Clean day; one planted difference per list; a day boundary in the restaurant's time zone.
- **Failure scenarios and edge cases.** The provider's list is unavailable; a refund on a different day from its payment; a payment made in the provider's own app on the same account.
- **Hours.** 12–20
- **Definition of done.** Common definition.

#### PB-214 — Square notifications in production shape

*Plan item E2-04. Focused review: payments.*

- **Objective and scope.** Handle notifications that arrive twice, late or out of order, and recover any that were missed.
- **Dependencies.** PB-115, PB-211.
- **Files and modules.** `web/provider/`; `providers/square.py`.
- **Database and API.** Uses `provider_notifications`.
- **Acceptance criteria.** (1) A repeated event identifier changes nothing. (2) An older state arriving after a newer one changes nothing. (3) Events missed during an outage are recovered by asking the provider. (4) The reply to the provider is sent before any slow work.
- **Automated tests.** Replayed, shuffled and withheld event sequences.
- **Failure scenarios and edge cases.** A notification for a merchant that has disconnected; a signature made with a rotated key; a burst after an outage.
- **Hours.** 8–12
- **Definition of done.** Common definition.

### 6.4 Fees and terminal replacement

#### PB-215 — Fees, effective rate and platform revenue

*Plan item E2-20.*

- **Objective and scope.** Store what the provider charged for each payment when it reports it, work out the effective rate for a period, and keep both — and any platform revenue — out of sales.
- **Dependencies.** PB-213. UD-5 for the platform-revenue part.
- **Files and modules.** `engine/pos/reports.py`; `providers/square.py`; one migration.
- **Database and API.** `processing_fees`, `platform_revenue`. "Not reported" is a stored fact, not a zero.
- **Acceptance criteria.** (1) The effective rate equals fees divided by card sales for the period. (2) None of the three figures appears in sales, tax or tips (PY-9). (3) A fee that arrives after the payment is attached to it. (4) A period with missing fees shows "not reported".
- **Automated tests.** Worked examples; a late fee; a period with some fees missing.
- **Failure scenarios and edge cases.** A fee corrected by the provider; a refunded payment whose fee stays; zero card sales in a period.
- **Hours.** 6–12
- **Definition of done.** Common definition. No platform fee is charged by this entry.

#### PB-216 — Terminal replacement

*Plan item E2-21. Includes a documented manual check.*

- **Objective and scope.** Retire a failed terminal and bring a new one into service on the same register, with a runbook.
- **Dependencies.** PB-211.
- **Files and modules.** `web/manage/`; `frontend/src/manage/`; `docs/runbooks/`.
- **Database and API.** A terminal record is retired, never deleted.
- **Acceptance criteria.** (1) A failed terminal is replaced and taking payments in under ten minutes (p) by following the runbook (PY-12). (2) Old tenders still name the retired terminal. (3) A spare can be paired in advance.
- **Automated tests.** Retire and re-pair; a payment refused on a retired terminal.
- **Failure scenarios and edge cases.** A terminal retired with an attempt in flight; a retired terminal that comes back online.
- **Hours.** 4–8
- **Definition of done.** Common definition.

### 6.5 Voids and refunds

#### PB-217 — Voids before payment

*Plan item E2-08.*

- **Objective and scope.** Void a line or a whole check before payment, as an appended record with a person and a reason. An order's lines are never changed.
- **Dependencies.** PB-106, PB-124.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** A void is a `check_adjustments` row of kind void. Indicative: `POST /api/register/checks/{check}/void`.
- **Acceptance criteria.** (1) A void needs its permission and a reason, and above $20 (p) an override. (2) After payment, a void is refused and a refund is offered. (3) What the check owes falls by exactly the voided amount with its tax.
- **Automated tests.** The threshold at the boundary; void after a partial tender; tax on a voided line.
- **Failure scenarios and edge cases.** The kitchen has already started the item; the same line voided twice; a void on a check being paid on another till.
- **Hours.** 8–12
- **Definition of done.** Common definition.

#### PB-218 — Refunds

*Plan item E2-08. Focused review: payments.*

- **Objective and scope.** A refund is a new record against one tender, for an amount up to what remains un-refunded, sent to the provider account that took the payment. Cash refunds move cash.
- **Dependencies.** PB-209, PB-211, PB-116.
- **Files and modules.** `engine/pos/refunds.py`; `providers/square.py`; one migration; `tests/integration/test_refunds.py`.
- **Database and API.** `refunds` (tender, amount, person, reason, state, provider reference), insert-only with a separate state history. Indicative: `POST /api/register/tenders/{tender}/refunds`.
- **Acceptance criteria.** (1) Refunds against a tender never exceed it, even when two are attempted at once (integrity rule 5). (2) A refund goes to the tender's own account (integrity rule 9; PY-5). (3) States run requested, waiting, completed or failed. (4) A failed card refund is shown and can be given in cash instead.
- **Automated tests.** Racing refunds; partial then full; a provider failure; repeat-safety of the refund command.
- **Failure scenarios and edge cases.** A refund of a tip; a refund when the provider account is suspended; a refund older than the provider allows.
- **Hours.** 12–18
- **Definition of done.** Common definition.

### 6.6 Kitchen and printing

#### PB-219 — Kitchen tickets

*Plan item E2-09.*

- **Objective and scope.** Sending an order creates a kitchen ticket and a print job for the kitchen printer. One kitchen, one station; stations come in E4.
- **Dependencies.** PB-120, PB-121, PB-202.
- **Files and modules.** `engine/pos/kitchen.py`, `engine/pos/printing.py`; one migration.
- **Database and API.** `kitchen_tickets`, `kitchen_ticket_items`.
- **Acceptance criteria.** (1) Every sent order has exactly one ticket. (2) The ticket starts printing within the targets of plan section 7.7. (3) A ticket whose print is unknown is sent again once, marked "COPY", with the same ticket number. (4) Website and chat orders make a ticket when accepted.
- **Automated tests.** Ticket creation per channel; the copy rule; allergy statements present on the ticket.
- **Failure scenarios and edge cases.** The kitchen printer is offline (the till shows it and offers another printer); a very long note; an order of forty lines.
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-220 — Kitchen screen

*Plan item E2-09.*

- **Objective and scope.** A browser page that lists tickets and lets the kitchen bump and recall them. The dashboard's queue, seen by the kitchen.
- **Dependencies.** PB-219, PB-109.
- **Files and modules.** `web/kitchen/` and its import contract; `frontend/src/kitchen/`.
- **Database and API.** Group `/api/kitchen/…`: list tickets; bump; recall. A kitchen channel on the stream.
- **Acceptance criteria.** (1) A new or changed item shows within 2 seconds for 95% and 5 seconds for 99% (p). (2) After a reconnection the screen is complete within 5 seconds (p), and says so while it is not. (3) A bump on one screen shows on the others and on the till within the same limits. (4) A kitchen device can do nothing but kitchen commands.
- **Automated tests.** Component tests; reconnection completeness; two screens bumping one ticket.
- **Failure scenarios and edge cases.** The screen was asleep for an hour; a ticket bumped by mistake; fifty open tickets.
- **Hours.** 14–22
- **Definition of done.** Common definition.

#### PB-221 — Receipts

*Plan item E2-06.*

- **Objective and scope.** A receipt printed when a check closes, and a reprint on request.
- **Dependencies.** PB-119, PB-204. PR-6 (Q-006) for the content.
- **Files and modules.** `engine/pos/printing.py`; a receipt layout module; `tests/unit/test_receipt.py`.
- **Database and API.** None new. Indicative: `POST /api/register/checks/{check}/receipt`.
- **Acceptance criteria.** (1) It shows the restaurant's legal details, tax by rate, each tender and the tip. (2) A reprint says "REPRINT" and never opens a drawer. (3) Every amount equals the check's stored amounts. (4) It starts printing within the targets of plan section 7.7. (5) Only the card brand and last four digits appear.
- **Automated tests.** Layout snapshots for a simple, a split and a refunded check; amounts compared with the check.
- **Failure scenarios and edge cases.** A check with twenty lines; a narrow paper width; characters the printer cannot print.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-222 — Print failures on the till

*Plan items E2-06, E2-09.*

- **Objective and scope.** Staff see a failed or unknown print on the till and can reprint it or send it to another printer.
- **Dependencies.** PB-219, PB-221.
- **Files and modules.** `web/register/`; `frontend/src/register/`.
- **Database and API.** A read of recent jobs for a register; a command that makes a new job on another printer.
- **Acceptance criteria.** (1) A failed kitchen ticket is visible on the till within 30 seconds (p). (2) "Receipt may not have printed" offers Reprint. (3) "Drawer did not confirm" offers "Open drawer", which is recorded with the person. (4) Redirecting makes a new job; the old one stays in the record.
- **Automated tests.** Each message for each job kind; redirect; the audit record for a manual drawer opening.
- **Failure scenarios and edge cases.** Every printer offline; a job that prints after it was redirected (the copy is marked).
- **Hours.** 6–12
- **Definition of done.** Common definition.

### 6.7 Day close and reports

#### PB-223 — Business days

*Plan item E2-11. Focused review: database migration.*

- **Objective and scope.** A trading day is opened and closed explicitly, not at midnight by a clock. Every sale belongs to one.
- **Dependencies.** PB-104, PB-208.
- **Files and modules.** `engine/pos/reports.py`; one migration; `web/manage/`.
- **Database and API.** `business_days`. Indicative: `POST /api/manage/business-days/{day}/close`.
- **Acceptance criteria.** (1) A day cannot close with an open drawer session or an unknown card payment. (2) A closed day's figures never change; a later correction is a dated addition. (3) A sale after midnight belongs to the open day.
- **Automated tests.** Close with each blocker; a sale across midnight with the clock set; a late refund against a closed day.
- **Failure scenarios and edge cases.** Nobody closed yesterday; two managers close at once; a held ticket still open.
- **Hours.** 10–14
- **Definition of done.** Common definition.

#### PB-224 — Reports

*Plan item E2-11.*

- **Objective and scope.** The day's and a period's figures: sales, tax by rate, tenders by method, channel, staff member, discounts, voids, refunds, tips and cash variance.
- **Dependencies.** PB-223, PB-125.
- **Files and modules.** `engine/pos/reports.py`; `web/manage/`; `frontend/src/manage/`.
- **Database and API.** Read-only. `GET /api/manage/reports/…`.
- **Acceptance criteria.** (1) Every total equals the integrity check's own sums. (2) Tips, fees and platform revenue are never part of sales. (3) A report for a closed day is the same each time it is read. (4) A manager of one restaurant sees only that restaurant.
- **Automated tests.** A fixture day with a known answer to the cent; each report against the integrity sums.
- **Failure scenarios and edge cases.** A day with no sales; a refund larger than the day's sales; a staff member who has since left.
- **Hours.** 17–24
- **Definition of done.** Common definition.

#### PB-225 — Report export

*Plan item E2-11.*

- **Objective and scope.** Download a report as a file a bookkeeper can open.
- **Dependencies.** PB-224.
- **Files and modules.** `web/manage/`; `frontend/src/manage/`.
- **Database and API.** `GET /api/manage/reports/…/export`.
- **Acceptance criteria.** (1) The file's totals equal the screen's. (2) Amounts are written so that a spreadsheet does not change them. (3) The export needs its permission and is recorded. (4) It contains no card detail beyond brand and last four.
- **Automated tests.** Totals of the file against the report; a field that begins with a formula character is made safe.
- **Failure scenarios and edge cases.** A very long period; names containing commas, quotes or line breaks.
- **Hours.** 8–12
- **Definition of done.** Common definition.

### 6.8 Outage behaviour, runbooks and training mode

#### PB-226 — Outage behaviour and the written procedure

*Plan item E2-15. Includes a documented manual check.*

- **Objective and scope.** What the till does when its connection drops, and the one-page procedure staff follow when it stays down.
- **Dependencies.** PB-204.
- **Files and modules.** `frontend/src/register/`; `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) A dropped connection shows "Reconnecting" and keeps the ticket on screen. (2) A money command in flight is repeated with its label; a cart command is read again, never resent. (3) Sales taken on paper can be entered afterwards, marked as entered late. (4) The procedure is practised once on the kit and written up.
- **Automated tests.** Connection dropped at each step of a sale; late entry.
- **Failure scenarios and edge cases.** The connection returns in the middle of a retry; the outage begins during a card payment (plan section 9.5 applies).
- **Hours.** 9–14
- **Definition of done.** Common definition.

#### PB-227 — Installation runbook

*Plan item E2-16. Documented manual check.*

- **Objective and scope.** The written steps from boxes to first sale, with a check at the end that proves each device.
- **Dependencies.** PB-211, PB-219, PB-221.
- **Files and modules.** `docs/runbooks/`; a "kit check" page under `frontend/src/manage/`.
- **Database and API.** A read that reports each device's last contact.
- **Acceptance criteria.** (1) A kit is set up from boxes to first sale in under two hours (p) by following it. (2) The kit check proves the printer, the drawer, the kitchen printer or screen, and the terminal, each with a test action. (3) The hardware targets of plan section 7.7 are met on that kit.
- **Automated tests.** The kit check's logic against simulated devices.
- **Failure scenarios and edge cases.** A printer on the wrong network; a terminal paired to another seller account; no second internet path yet.
- **Hours.** 8–13
- **Definition of done.** Common definition.

#### PB-228 — Training mode

*Plan item E2-17. Priority: Should.*

- **Objective and scope.** Staff practise on the real till without creating real sales.
- **Dependencies.** PB-204, PB-224.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** A training mark on a ticket, carried to its order and check.
- **Acceptance criteria.** (1) Training sales appear in no report and no reconciliation. (2) The receipt and the screen say "TRAINING". (3) A training sale never reaches a real terminal: it uses the simulated provider. (4) The drawer does not open.
- **Automated tests.** Reports with and without training sales; the provider used.
- **Failure scenarios and edge cases.** Training left on by mistake at opening time; a training ticket recalled in normal mode.
- **Hours.** 8–13
- **Definition of done.** Common definition.

### 6.9 Outside the E2 totals

#### PB-229 — Customer lookup by phone

*Plan item E2-18. Priority: Should. Not in the totals.*

- **Objective and scope.** Find a customer's earlier orders at this restaurant by phone number.
- **Dependencies.** PB-205. UD-9 (privacy rules first; Q-002, Q-004).
- **Files and modules.** `engine/pos/` customer module; one migration; `web/register/`.
- **Database and API.** `customers`, keyed by restaurant and a keyed fingerprint of the phone number (data model section 12).
- **Acceptance criteria.** (1) It finds orders for that restaurant only. (2) The phone number is not stored in the clear beyond what orders already hold. (3) Purpose, retention and deletion are stated before it is built.
- **Automated tests.** The second-restaurant fixture; deletion on request.
- **Failure scenarios and edge cases.** Two customers sharing a phone; a number typed in different formats.
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-230 — Receipt by email or text

*Plan item E2-19. Priority: Could. Not in the totals.*

- **Objective and scope.** Send a receipt to a customer who asks for one.
- **Dependencies.** PB-221. UD-9 (Q-002, Q-004). It is a customer communication and needs the owner's authorisation.
- **Files and modules.** To be decided with the messaging design.
- **Database and API.** To be decided.
- **Acceptance criteria.** (1) Nothing is sent without the customer's request for that receipt. (2) The address or number is used for that receipt only.
- **Automated tests.** Against a simulated sender only.
- **Failure scenarios and edge cases.** A mistyped address; a bounce.
- **Hours.** 8–14
- **Definition of done.** Common definition. Not started until the legal questions are answered.

## 7. EH — Helcim, the second processor (PB-H01 to PB-H11, 125–200 hours)

A restaurant on Helcim uses the same till. Nothing outside `providers/` changes except where a declared capability is read. Helcim has no simulated terminal, so every hardware step is a documented manual check on a real device with a Helcim test account.

#### PB-H01 — Helcim's answers, a test account and a terminal

*Plan item EH-01. No code.*

- **Objective and scope.** Obtain and record Helcim's written answers, a developer test account and a Smart Terminal, before anything else in EH is specified.
- **Dependencies.** UD-8. Each of the account, the device and any agreement needs the owner's authorisation.
- **Files and modules.** A record under `docs/`, where the decision record for Helcim will cite it.
- **Database and API.** None.
- **Acceptance criteria.** (1) PA-12 (tips), PA-13 (cancel notification, time-out, asking a request's state, a repeat-safe key), PA-14 (fees), PA-15 (a limited token) and PA-18 (duplicate check on hardware) each have a written answer or a recorded test result. (2) The terminal pairs and answers a ping in the test account.
- **Automated tests.** None.
- **Failure scenarios and edge cases.** Helcim does not answer a point: the entry that depends on it is written for the weaker case, and says so.
- **Hours.** 4–5
- **Definition of done.** The answers are recorded and the decision record for Helcim (DR-9) is proposed.

#### PB-H02 — Helcim adapter: account, terminal, ping

*Plan item EH-02. Focused review: payments.*

- **Objective and scope.** The Helcim adapter behind the port, as far as connecting an account, recording a terminal by its four-character code, and proving the link with a ping.
- **Dependencies.** PB-H01, PB-117, PB-112.
- **Files and modules.** `providers/helcim.py`; `web/manage/`; `tests/integration/test_helcim_adapter.py`, against recorded replies.
- **Database and API.** Uses `provider_accounts` and `card_terminals`. No new table.
- **Acceptance criteria.** (1) A device code that does not exist, or belongs to another business, is refused with a plain message. (2) A ping shows on the terminal. (3) The adapter declares its capabilities truthfully: no cancel from the till; no partial refund before settlement. (4) Amounts are converted to Helcim's decimal form only inside the adapter.
- **Automated tests.** Recorded replies for each documented response; conversion of every cent value from 1 to 100,000 there and back.
- **Failure scenarios and edge cases.** The terminal is in standalone mode, asleep or signed out ("device not listening"); the request limit is reached; a code typed in lower case.
- **Hours.** 15–25
- **Definition of done.** Common definition.

#### PB-H03 — Card payment on a Helcim terminal

*Plan item EH-03. Focused review: payments. Includes documented manual checks.*

- **Objective and scope.** Start a purchase on the terminal with the attempt's own label as the invoice number, and never treat "accepted" as paid.
- **Dependencies.** PB-H02, PB-113.
- **Files and modules.** `providers/helcim.py`; `engine/pos/payments.py` only where a capability is read.
- **Database and API.** None new.
- **Acceptance criteria.** (1) "202 Accepted" alone never closes a check. (2) A second request to a busy terminal cannot be sent. (3) Every decline amount Helcim documents is recorded as a decline with its reason. (4) The purchase request is never repeated.
- **Automated tests.** The port suite against recorded replies; the one-in-flight rule.
- **Failure scenarios and edge cases.** The terminal is not listening; the reply is lost after Helcim accepted the request; the amount on the terminal differs from the amount sent.
- **Hours.** 16–26
- **Definition of done.** Common definition. The decline table is run on the device and written up.

#### PB-H04 — Settling unknown outcomes on Helcim

*Plan item EH-03. Focused review: payments.*

- **Objective and scope.** Find the result of an attempt by its invoice number when no notification arrived; record a cancel made on the terminal; let a manager settle by hand after a set wait.
- **Dependencies.** PB-H03, PB-115.
- **Files and modules.** `providers/helcim.py`; `engine/pos/payments.py`.
- **Database and API.** None new.
- **Acceptance criteria.** (1) With the network pulled, no request is repeated and the attempt settles from the invoice-number lookup. (2) A cancel on the terminal is recorded against the right attempt. (3) "Nothing found" is not treated as "not paid": the till says to finish or cancel on the terminal. (4) Lookups respect Helcim's request limits.
- **Automated tests.** Lookup finds approved, declined, nothing; a cancel notification; the manual settlement path.
- **Failure scenarios and edge cases.** Two transactions under one invoice number; a result that appears after the manager settled by hand; a customer still at the terminal when the wait ends.
- **Hours.** 14–24
- **Definition of done.** Common definition. Written for the answers to PA-13.

#### PB-H05 — Helcim notifications, per merchant

*Plan item EH-04. Focused review: payments.*

- **Objective and scope.** Each restaurant gets its own unguessable notification address and its own secret. A message says only "look at this transaction"; the adapter then fetches it.
- **Dependencies.** PB-H02, PB-115.
- **Files and modules.** `web/provider/`; `providers/helcim.py`.
- **Database and API.** A notification secret and address token on `provider_accounts`. Address `/api/provider/helcim/{token}`.
- **Acceptance criteria.** (1) A wrong signature, an old timestamp or a repeated identifier changes nothing (PY-7). (2) A message for one restaurant sent to another restaurant's address changes nothing. (3) The amount is always read from Helcim, never from the message.
- **Automated tests.** Signature, timestamp and replay tests; cross-restaurant delivery.
- **Failure scenarios and edge cases.** Several signatures in one header; the merchant never switched notifications on (PB-H08's connection check catches it); a message for a transaction made outside the product.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-H06 — Helcim refunds

*Plan item EH-05. Focused review: payments.*

- **Objective and scope.** A full refund on the day is a reverse. A partial refund on the day waits until the batch has closed, and the product then sends it by itself. A Canadian debit refund needs the card on the terminal.
- **Dependencies.** PB-218, PB-H03. DR-7.
- **Files and modules.** `providers/helcim.py`; `engine/pos/refunds.py`; a founder command for the timed job.
- **Database and API.** Uses the "waiting" state of `refunds`.
- **Acceptance criteria.** (1) A full refund before settlement reverses the payment. (2) A partial refund before settlement waits, is sent once after the batch closes — once even if the job runs twice — and staff are told when it will go. (3) A retry more than five minutes later looks first and never refunds twice. (4) The product never forces a batch to settle.
- **Automated tests.** Each path against recorded replies; the timed job run twice; a retry after the key has expired.
- **Failure scenarios and edge cases.** The batch does not close when expected; the waiting refund fails when sent; a debit refund attempted without the card.
- **Hours.** 15–25
- **Definition of done.** Common definition.

#### PB-H07 — Tips and changed amounts on Helcim

*Plan item EH-06.*

- **Objective and scope.** Take a tip in whichever way PA-12 allows, and refuse to pair a terminal whose merchant has the surcharge feature on.
- **Dependencies.** PB-H03, PB-107.
- **Files and modules.** `providers/helcim.py`; `frontend/src/register/` where the capability is read.
- **Database and API.** None new.
- **Acceptance criteria.** (1) Where the terminal cannot take a tip, the till asks for it first and includes it in the amount sent; it is stored apart from the sale. (2) Where it can, the tip is read back. (3) With the surcharge feature on, pairing is refused with an explanation. (4) An approved amount that differs from the requested amount is recorded as it is.
- **Automated tests.** Both tip paths behind the capability; a changed amount.
- **Failure scenarios and edge cases.** The feature is switched on after pairing; a tip larger than the sale.
- **Hours.** 5–10
- **Definition of done.** Common definition.

#### PB-H08 — Onboarding an existing Helcim merchant

*Plan item EH-07. Focused review: authentication.*

- **Objective and scope.** A restaurant that already has a Helcim account connects it by entering a token once. A connection check proves each setting made by hand in the Helcim account.
- **Dependencies.** PB-H02, PB-H05. UD-4.
- **Files and modules.** `web/manage/`; `frontend/src/manage/`; `docs/runbooks/`.
- **Database and API.** Uses `provider_credentials`.
- **Acceptance criteria.** (1) The token is stored encrypted and never shown again; the planted-value test passes. (2) The connection check proves the token, notifications, pairing mode and the surcharge setting, each with a clear result. (3) The steps a manager performs in the Helcim account are in the runbook.
- **Automated tests.** The connection check against recorded replies for each failing setting.
- **Failure scenarios and edge cases.** A token with too few or too many rights (PA-15); a token for another business; a token revoked later (the account is suspended and the founder alerted).
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-H09 — Helcim reconciliation and fees

*Plan item EH-08. Focused review: payments.*

- **Objective and scope.** The daily comparison of PB-213 for a Helcim account, and fees entered by period where Helcim reports none per payment.
- **Dependencies.** PB-213, PB-215, PB-H03.
- **Files and modules.** `providers/helcim.py`; `engine/pos/reports.py`.
- **Database and API.** A fee for a period can be entered by a manager and is marked as entered by hand.
- **Acceptance criteria.** (1) The three lists are empty on a clean day, per account. (2) Fees show "not reported" until a statement figure is entered. (3) The day is taken in the restaurant's time zone, whatever zone Helcim reports in.
- **Automated tests.** Clean day; planted differences; the time-zone boundary.
- **Failure scenarios and edge cases.** More than one page of transactions; a payment made on the terminal in standalone mode.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-H10 — Changing a restaurant's processor

*Plan item EH-09. Includes the drill of plan section 18.3.*

- **Objective and scope.** Move a restaurant from one processor to the other at the start of a business day, with the old account kept for refunds only.
- **Dependencies.** PB-H06, PB-H09, PB-223.
- **Files and modules.** `engine/pos/payments.py`; `web/manage/`; `docs/runbooks/`.
- **Database and API.** The "refunds only" and "archived" states of `provider_accounts`.
- **Acceptance criteria.** (1) The drill of plan section 18.3 passes in both directions (PY-11). (2) A sale taken before the change is refunded through the old account afterwards. (3) Reports spanning the change show every tender and refund once (PY-8). (4) A new payment on the old account is refused.
- **Automated tests.** The drill against the simulated provider configured as two providers; reports across the change.
- **Failure scenarios and edge cases.** A card payment unknown at the moment of the change; a debit refund once the old terminal has gone (given in cash, recorded as cash).
- **Hours.** 10–20
- **Definition of done.** Common definition.

#### PB-H11 — Helcim hardware drills and runbooks

*Plan item EH exit. Documented manual checks.*

- **Objective and scope.** Repeat the E2 drills on a Helcim terminal and write the Helcim parts of the installation and replacement runbooks.
- **Dependencies.** PB-H03 to PB-H09.
- **Files and modules.** `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) The E2 rows of plan section 8.5 are performed on a Helcim terminal and written up. (2) Two equal payments on one card within five minutes are tried, and the result recorded (PA-18). (3) A terminal is replaced by the runbook in under ten minutes (p). (4) Reconciliation is empty for five consecutive days (p) in test use.
- **Automated tests.** None; each drill has a written result.
- **Failure scenarios and edge cases.** The terminal restarts, updates or loses Wi-Fi mid-service; the loan period ends before the drills are finished.
- **Hours.** 16–20
- **Definition of done.** Readiness of plan section 18.1 is met for Helcim.

### 7.1 Outside the EH totals

#### PB-H12 — Referral onboarding and revenue attribution

*Plan item EH-10. Priority: Should. Not in the totals.*

- **Objective and scope.** A restaurant registers with Helcim through the product's partner link; the product receives the merchant's token by signed notification; every request carries the partner token.
- **Dependencies.** PB-H08. UD-5 (pricing); PA-16 (the owner applies to the partner programme, and Helcim approves); DR-11.
- **Files and modules.** `providers/helcim.py`; `web/provider/`.
- **Database and API.** Whether each request's partner token was accepted is stored.
- **Acceptance criteria.** (1) Every purchase request carries the partner token and Helcim's acceptance is recorded. (2) A request not accepted is reported the same day. (3) No test registration is made without the owner's authorisation: it creates a real Helcim account.
- **Automated tests.** Against recorded replies only.
- **Failure scenarios and edge cases.** The approval notification arrives twice; the token it carries has more rights than needed (PA-15).
- **Hours.** 10–18
- **Definition of done.** Common definition. Not started before an agreement exists.

#### PB-H13 — Online payment with HelcimPay.js

*Plan item EH-11. Priority: Should. Not in the totals.*

- **Objective and scope.** The same boundary serving online payment on the diner site, with the card entered in Helcim's own frame.
- **Dependencies.** UD-3 (only if Stage C has online payment). PB-H02.
- **Files and modules.** `providers/helcim.py`; the diner screens.
- **Database and API.** The online operations of the port (plan section 9.4).
- **Acceptance criteria.** (1) The suite for online payment passes for Helcim. (2) No card field exists in the product's own pages. (3) The answer from the frame is validated on the server before a tender is recorded.
- **Automated tests.** Against recorded replies; a forged answer is refused.
- **Failure scenarios and edge cases.** The session's 60 minutes run out; the diner closes the frame.
- **Hours.** 8–16
- **Definition of done.** Common definition.

#### PB-H14 — Helcim Card Reader verified

*Plan item EH-12. Priority: Should. Not in the totals. Documented manual checks.*

- **Objective and scope.** Run checks RD-1 to RD-7 of plan section 13.5 on a real Card Reader, to decide whether the $199 reader can be offered.
- **Dependencies.** PB-H03, PB-H04. PA-21. A reader, which needs the owner's authorisation to buy.
- **Files and modules.** `docs/runbooks/`. Code changes only if a check shows a difference from the Smart Terminal.
- **Database and API.** None expected.
- **Acceptance criteria.** (1) Each of RD-1 to RD-7 has a written result. (2) The reader is offered only if all seven pass, or with its limits stated.
- **Automated tests.** The adapter suite, unchanged, against replies recorded from the reader.
- **Failure scenarios and edge cases.** The reader sleeps on power; it returns to standalone mode after an update; Wi-Fi drops mid-payment.
- **Hours.** 10–20
- **Definition of done.** The result is recorded, and plan section 13.5 is updated by a proposed change.

## 8. E3 — Reliability and offline (PB-301 to PB-326, 350–565 hours)

Two deployments, two exits (plan section 15.6). PB-301 to PB-304 complete the **cloud-only** deployment. PB-305 to PB-326 complete the **cloud-plus-store-hub** deployment. Which one a restaurant gets is decided by plan section 8.3.

### 8.1 The cloud-only part

#### PB-301 — Monitoring and alerts

*Plan item E3-01.*

- **Objective and scope.** The founder learns of a fault before the restaurant calls.
- **Dependencies.** PR-1. PB-115, PB-119. UD-6 for who is alerted and when.
- **Files and modules.** A health read in the engine; a timed founder command; the alert sender chosen with the hosting decision.
- **Database and API.** Last-contact times for tills, printers and terminals. A health address for the host's own check.
- **Acceptance criteria.** The founder is alerted within five minutes (p) when: (1) the service is down; (2) a restaurant's till, printer or terminal has not been heard from during its opening hours; (3) a payment has been unknown for over ten minutes; (4) a print job failed; (5) a backup failed. (6) Each alert is triggered once on purpose and seen to arrive.
- **Automated tests.** Each condition produced with the clock set; no alert outside opening hours for (2).
- **Failure scenarios and edge cases.** The alert channel itself is down; a restaurant closed for a holiday; a storm of alerts for one cause.
- **Hours.** 18–26
- **Definition of done.** Common definition. Sending an alert to the founder is not a customer communication; anything sent to a restaurant's staff needs the owner's authorisation.

#### PB-302 — Recovery targets, independent backup and restore drill

*Plan item E3-02.*

- **Objective and scope.** Agree how much may be lost and how long a restore may take. Keep an independent, encrypted copy of the cloud database outside the hosting account. Prove both by restoring.
- **Dependencies.** PR-1. The hosting decision (DR-3).
- **Files and modules.** Backup and restore scripts with the infrastructure code; `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) The owner sets the targets (R: five minutes of loss; two hours to restore). (2) A timed restore into an empty system meets both, from the host's backup and again from the independent copy. (3) The independent copy is encrypted with a key the host does not hold. (4) The restored system passes the integrity check. (5) The drill is repeated every three months (p) and before any pilot, and each run is written up.
- **Automated tests.** The restore script against a disposable database in the test run.
- **Failure scenarios and edge cases.** The key for the independent copy is lost; the newest backup is unreadable and an older one must be used; a restore into the wrong database (the existing guard refuses).
- **Hours.** 16–24
- **Definition of done.** Common definition. Any paid storage is authorised by the owner first.

#### PB-303 — Safe updates

*Plan item E3-03. Focused review: database migration.*

- **Objective and scope.** Update the service during trading hours without a failed command, and go back when an update is bad.
- **Dependencies.** PR-1.
- **Files and modules.** The deployment procedure; migration guidance in `docs/data-model.md` section 9.3; `docs/runbooks/`.
- **Database and API.** A rule, checked in review: each schema change runs under both the old and the new version of the code.
- **Acceptance criteria.** (1) An update is applied during a simulated service with no failed command. (2) The previous version is restored in under ten minutes (p). (3) Open tills notice a new build and reload at a quiet moment, never in the middle of a payment.
- **Automated tests.** The suite of the previous release run against the new schema.
- **Failure scenarios and edge cases.** An update that needs a long data migration; a rollback after new data has been written; a till left open across two updates.
- **Hours.** 14–22
- **Definition of done.** Common definition. A production deployment is authorised by the owner each time.

#### PB-304 — Second internet path in the reference installation

*Plan item E3-04. Documented manual check.*

- **Objective and scope.** A router with a cellular backup in the reference kit, and proof that a sale survives the main line failing.
- **Dependencies.** PB-226. The router and its plan, which need the owner's authorisation.
- **Files and modules.** `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) With the main line unplugged during a sale, the sale completes, or is retried safely, within 60 seconds (p). (2) A card payment in flight at that moment charges once. (3) The till shows which path it is on only if that can be known reliably; otherwise it shows nothing.
- **Automated tests.** None; the drill is written up.
- **Failure scenarios and edge cases.** No cellular coverage in the building (a question of plan section 8.3); the backup path is slow; both paths fail (the outage procedure).
- **Hours.** 12–18
- **Definition of done.** The cloud-only deployment's readiness list (plan section 18.2) can be met.

### 8.2 Hub trial and decision

#### PB-305 — Hub trial and decision record

*Plan item E3-05.*

- **Objective and scope.** At most 30 hours running the product on a small computer with the cable pulled, trying the two hardest rules first. Then a decision record that fixes the hub's design.
- **Dependencies.** PB-304. A small computer, which needs the owner's authorisation to buy.
- **Files and modules.** Throw-away trial code on a branch that is not merged; the decision record.
- **Database and API.** None kept.
- **Acceptance criteria.** (1) Numbering without holes holds under load, and a rolled-back transaction leaves no hole (SY-3). (2) A handover with one till left behind is tried (drill D3). (3) How tills find and trust the hub, and how printers are re-pointed, have a proposed answer (PA-22). (4) Where the hub's independent backup is kept has a proposed answer (PA-24). (5) The decision record (DR-10) is proposed.
- **Automated tests.** None kept.
- **Failure scenarios and edge cases.** The trial shows a rule cannot be met: the record says so and the plan is changed by a proposed change, not worked around.
- **Hours.** 20–30
- **Definition of done.** The decision record is accepted by the owner before PB-306 is written as a task.

### 8.3 Hub: image, trust and updates

#### PB-306 — One build, two modes

*Plan items E3-06; plan section 7.8.*

- **Objective and scope.** The same code and the same migrations run as the cloud or as a hub, told which by configuration. The whole test suite runs in both modes.
- **Dependencies.** PB-305 (DR-10).
- **Files and modules.** `config/`; the test configuration; `.github/workflows/ci.yml`.
- **Database and API.** None.
- **Acceptance criteria.** (1) There is no hub-only copy of any rule. (2) The suite passes in cloud mode and in hub mode on every change. (3) A hub refuses to start without its identity and its cloud address. (4) No provider credential can be configured on a hub.
- **Automated tests.** The suite, twice; start-up refusals.
- **Failure scenarios and edge cases.** A setting valid in one mode and meaningless in the other; a hub started with cloud configuration by mistake.
- **Hours.** 12–20
- **Definition of done.** Common definition. The longer test run is still within GitHub's free allowance.

#### PB-307 — Hub installation image

*Plan item E3-06. Documented manual check.*

- **Objective and scope.** A repeatable way to turn a bare small computer into a hub: operating system, PostgreSQL, the application, two mirrored and encrypted disks.
- **Dependencies.** PB-306.
- **Files and modules.** Image build scripts in the repository; `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) A hub is installed from nothing in under one hour (p). (2) Its disks are mirrored and encrypted, and the founder holds the key apart from the hub. (3) Removing one disk loses nothing. (4) PostgreSQL is reachable only from the hub itself.
- **Automated tests.** The image build in a virtual machine, where practical.
- **Failure scenarios and edge cases.** Power lost during installation; a disk fails after a year; the hub is stolen (the disk is unreadable).
- **Hours.** 18–30
- **Definition of done.** Common definition.

#### PB-308 — Local trust: tills and the hub

*Plan item E3-06. Focused review: authentication.*

- **Objective and scope.** Tills reach the hub over a connection the browser trusts, and the hub and the cloud prove themselves to each other.
- **Dependencies.** PB-307. PA-22.
- **Files and modules.** `web/hub/`; hub configuration; the security design.
- **Database and API.** Mutual credentials issued at installation. Paired devices are accepted by the hub from the cloud's device records.
- **Acceptance criteria.** (1) A till loads the hub's address with no browser warning. (2) A device paired in the cloud works on the hub without pairing again. (3) A hub's credential works for one restaurant only. (4) A revoked hub is refused by the cloud.
- **Automated tests.** Credential checks in both directions; the second-restaurant fixture.
- **Failure scenarios and edge cases.** The certificate expires while the hub is offline; the restaurant's router gives the hub a new address; a device revoked in the cloud while the hub is offline.
- **Hours.** 14–24
- **Definition of done.** Common definition.

#### PB-309 — Hub updates itself safely

*Plan item E3-10.*

- **Objective and scope.** A hub updates only outside service hours, keeps the previous version, and returns to it by itself if a health check fails.
- **Dependencies.** PB-303, PB-307.
- **Files and modules.** Update scripts on the image; the operating system's service manager; `docs/runbooks/`.
- **Database and API.** The hub states the record versions it understands (SY-11).
- **Acceptance criteria.** (1) An update that fails its health check returns to the previous version with no person involved. (2) No update starts with a check open or a drawer session open. (3) Readers are updated before writers: the cloud never sends a hub a version it has not stated.
- **Automated tests.** A deliberately broken update in a virtual machine; the version statement.
- **Failure scenarios and edge cases.** Power lost in the middle of an update; a migration that cannot be undone; a hub offline for a month and several versions behind.
- **Hours.** 16–26
- **Definition of done.** Common definition. The operating system's own tools are used; anything else needs the rule of plan section 7.8.

### 8.4 Hub: menu, order numbers, website pause

#### PB-310 — Reference data to the hub

*Plan item E3-07.*

- **Objective and scope.** Menu, prices, tax, hours, staff, devices and settings travel from the cloud to the hub as whole versions.
- **Dependencies.** PB-308.
- **Files and modules.** `engine/sync/`; `web/hub/`.
- **Database and API.** A version number per kind of reference data. Indicative: `GET /api/hub/reference/{kind}`.
- **Acceptance criteria.** (1) A menu change in the cloud reaches the hub within one minute (p) when connected. (2) An older version never replaces a newer one. (3) An order rung on the hub records the menu revision it was priced against. (4) No credential of any provider is among the data sent.
- **Automated tests.** Versions delivered out of order; a version delivered twice; the planted-credential search over hub data.
- **Failure scenarios and edge cases.** A price changed while the hub was offline (sales made meanwhile keep the price they were rung at); a staff member removed while offline.
- **Hours.** 14–22
- **Definition of done.** Common definition.

#### PB-311 — Order numbers per origin

*Plan item E3-09. Focused review: database migration.*

- **Objective and scope.** Each place that issues order and check numbers has its own series, so two places never issue the same number.
- **Dependencies.** PB-306.
- **Files and modules.** The engine's order-number rule; one migration.
- **Database and API.** A series or prefix per origin. Existing numbers are unchanged.
- **Acceptance criteria.** (1) Numbers issued offline never collide with numbers issued in the cloud. (2) A replacement hub starts a new series. (3) A number printed on a receipt finds its order in either place.
- **Automated tests.** Two origins issuing at once; lookup by number across origins.
- **Failure scenarios and edge cases.** A number read aloud on the phone (the series must be easy to say); a diner address that names an order by number.
- **Hours.** 6–10
- **Definition of done.** Common definition.

#### PB-312 — The website pauses when the store is unreachable

*Plan item E3-11.*

- **Objective and scope.** In hub mode, when the cloud has not heard from the hub, the website and chat stop taking orders and say so. They resume by themselves.
- **Dependencies.** PB-310.
- **Files and modules.** The engine's ordering-open rule; the diner screens and fixed texts.
- **Database and API.** The hub's last-contact time. The diner menu read reports the pause.
- **Acceptance criteria.** (1) After three minutes (p) without contact, ordering pauses with a plain message. (2) It resumes by itself. (3) An order confirmed just before the pause still reaches the kitchen when the hub returns, and the diner's tracking says it has not been seen yet. (4) A cloud-only restaurant is never paused by this rule.
- **Automated tests.** The pause and resume with the clock set; an order straddling the pause.
- **Failure scenarios and edge cases.** A hub that flaps every minute; a diner half-way through checkout when the pause begins.
- **Hours.** 10–18
- **Definition of done.** Common definition.

### 8.5 Hub: synchronisation

#### PB-313 — Origins, the outbox and the transactional counter

*Plan item E3-08; rules SY-1 to SY-3. Focused review: database migration.*

- **Objective and scope.** Every in-store change writes a record in its own transaction, with a durable identifier and a number that has no holes.
- **Dependencies.** PB-306. DR-10.
- **Files and modules.** `engine/sync/outbox.py`; `engine/data_access/sync.py`; one migration.
- **Database and API.** `origins`, `outbox_records`, `origin_counters`. The counter is a table row updated inside the transaction, as its last step — never a PostgreSQL sequence. In the cloud there is one counter for each restaurant's stream.
- **Acceptance criteria.** (1) A change and its record exist together or not at all. (2) A transaction that rolls back leaves no hole. (3) A lower number always commits before a higher one. (4) An identifier never changes when a record is sent again. (5) Outbox records cannot be changed or deleted by the application's role.
- **Automated tests.** Many concurrent writers with random rollbacks, then: count equals highest minus lowest plus one; privilege tests.
- **Failure scenarios and edge cases.** The cost of the counter under a busy service is measured and recorded; a command that writes several records; a record larger than a batch limit.
- **Hours.** 14–22
- **Definition of done.** Common definition. Integrity rule 13 is added to PB-125.

#### PB-314 — Receiving records in order

*Plan item E3-08; rules SY-5 to SY-8. Focused review: database migration.*

- **Objective and scope.** The receiver stores each record under its identifier, applies its effect and moves its position, in one transaction, strictly in order.
- **Dependencies.** PB-313.
- **Files and modules.** `engine/sync/apply.py`; one migration.
- **Database and API.** `applied_records` (unique on identifier, and on origin and number), `stream_positions`.
- **Acceptance criteria.** (1) Record n+1 is applied only after record n. (2) The position is the highest number with every number up to it applied. (3) A record ahead of its turn is not applied, not kept and not acknowledged. (4) A repeat changes nothing, after its identifier is compared with the stored one. (5) A record is stored as a fact: the receiver does not decide again whether the sale was allowed.
- **Automated tests.** Duplicates, gaps and reordering; a stop of the receiver in the middle of an apply.
- **Failure scenarios and edge cases.** A record that refers to something from the other stream that has not arrived (SY-12); a sale of an item since marked unavailable (goes to a list, is not refused).
- **Hours.** 14–22
- **Definition of done.** Common definition.

#### PB-315 — Sending, the handshake and the fork check

*Plan item E3-08; rules SY-4, SY-10, SY-11.*

- **Objective and scope.** The sender asks the receiver for its position and sends from the next number, in batches. At every connection the two sides compare the last acknowledged record.
- **Dependencies.** PB-314, PB-308. DR-7 for where the sender runs.
- **Files and modules.** `engine/sync/`; `web/hub/`.
- **Database and API.** Indicative: `POST /api/hub/streams/{stream}/handshake`, `POST /api/hub/streams/{stream}/records`.
- **Acceptance criteria.** (1) The sender keeps no marker of its own that matters: after losing its memory it resumes correctly. (2) If the receiver is ahead of the sender, or the identifiers differ, the stream halts and nothing is applied. (3) Neither side sends a record version the other has not stated. (4) While connected, 95% of records arrive within five seconds (p).
- **Automated tests.** A sender restarted at every point; a sender brought back from an older copy; a version mismatch.
- **Failure scenarios and edge cases.** A link that drops in the middle of a batch; a day of records to catch up (within five minutes (p), without starving the tills).
- **Hours.** 14–22
- **Definition of done.** Common definition.

#### PB-316 — Stopped streams, set-aside records and health

*Plan items E3-08, E3-16; rule SY-9.*

- **Objective and scope.** A record that cannot be applied stops its stream loudly and never stops the restaurant. A founder may set it aside, on the record.
- **Dependencies.** PB-315, PB-301.
- **Files and modules.** `engine/sync/`; a founder command; `engine/pos/integrity.py`.
- **Database and API.** `set_aside_records`.
- **Acceptance criteria.** (1) A record that cannot be applied stops its stream and alerts within five minutes (p); the till keeps working. (2) Setting a record aside names a person and a reason, keeps the record, and moves the position on. (3) A money record set aside stays on the integrity report until settled (integrity rule 16). (4) Lag over 60 seconds (p) while connected raises an alert.
- **Automated tests.** A deliberately unreadable record; set-aside and resume; the lag alert with the clock set.
- **Failure scenarios and edge cases.** The fix arrives after the record was set aside; two bad records in a row; a full disk on the hub (alert at half; nothing unsent is ever discarded).
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-317 — Fault-injection harness

*Plan item E3-08.*

- **Objective and scope.** A test harness that sits between a hub and a cloud and drops, repeats, reorders, delays and cuts batches, and stops either side at every point of the crash table of plan section 8.7.
- **Dependencies.** PB-315.
- **Files and modules.** `tests/integration/sync/`.
- **Database and API.** None.
- **Acceptance criteria.** After each of 10,000 generated runs (p): (1) hub and cloud hold the same records, each once; (2) positions are equal; (3) no numbering has a hole; (4) the integrity check reports zero. (5) A failing run can be replayed from its seed.
- **Automated tests.** The harness is the test. A short run is part of every change; the long run is started by hand or nightly.
- **Failure scenarios and edge cases.** Every row of the crash table; both sides stopped at once; a clock moved backwards on the hub.
- **Hours.** 18–28
- **Definition of done.** Common definition.

### 8.6 Hub: write mode and fencing

#### PB-318 — Write mode and the epoch

*Plan item E3-13; rules HB-1, HB-2, HB-4. Focused reviews: authentication, database migration.*

- **Objective and scope.** A restaurant is in hub mode or cloud mode. The mode is a record with a number that only rises, signed by the cloud. Changing it is one recorded command.
- **Dependencies.** PB-313. DR-10.
- **Files and modules.** `engine/sync/write_mode.py`; `web/manage/`; one migration.
- **Database and API.** `write_modes` (mode, epoch, who, why). Indicative: `POST /api/manage/write-mode/handover`.
- **Acceptance criteria.** (1) The epoch never falls. (2) No device and no timer can change the mode. (3) A planned handover is refused while a check or a drawer session is open, or while records are unacknowledged. (4) Every change names who made it and why. (5) A statement of the epoch that the cloud did not sign is refused.
- **Automated tests.** Each refusal; a forged epoch; two handovers at once.
- **Failure scenarios and edge cases.** A handover begun and abandoned; a cloud-only restaurant (it is in cloud mode and stays there).
- **Hours.** 12–20
- **Definition of done.** Common definition.

#### PB-319 — Fencing at devices, hub and cloud

*Plan item E3-13; rule HB-3. Focused review: authentication.*

- **Objective and scope.** A place that has lost the right to write cannot go on doing so, and anything it wrote late is caught.
- **Dependencies.** PB-318, PB-314.
- **Files and modules.** `web/register/`, `web/kitchen/`, `web/hub/`; `frontend/src/register/`; `engine/sync/`.
- **Database and API.** Every in-store record carries the epoch it was written under. Every reply to a device carries the current signed epoch.
- **Acceptance criteria.** (1) A till refuses a server that shows a lower epoch than it has seen, and its header says "Hub" or "Cloud". (2) A hub that sees a higher epoch — from the cloud or from any device — accepts no further write, and still delivers its outbox. (3) The cloud does not apply as normal a record from an earlier epoch: it marks it late (integrity rule 14). (4) Nothing fails over by itself.
- **Automated tests.** Drill D3 as an automated scenario; each barrier alone.
- **Failure scenarios and edge cases.** A till that never learns of the change while the hub is cut off (the reason for the manual switch-off step); a hub that restarts after being fenced (it stays stopped).
- **Hours.** 18–30
- **Definition of done.** Common definition.

### 8.7 Hub: failover, failback, replacement, backup and late records

#### PB-320 — Emergency takeover in the cloud

*Plan item E3-14. Includes drill D1.*

- **Objective and scope.** When a hub dies during service and the internet works, a manager moves the restaurant to cloud mode, after confirming the hub is off.
- **Dependencies.** PB-319.
- **Files and modules.** `web/manage/`; `frontend/src/manage/`, `frontend/src/register/`; `docs/runbooks/`.
- **Database and API.** Indicative: `POST /api/manage/write-mode/take-over`, which asks for confirmation that the hub is switched off.
- **Acceptance criteria.** (1) Selling in cloud mode within 15 minutes (p) of the decision. (2) No record is lost beyond the stated lag, and none is doubled. (3) Open checks the cloud had received are usable; those it had not are named as missing. (4) The runbook says how printers are pointed at the cloud, and what the kitchen does meanwhile.
- **Automated tests.** The takeover against a stopped hub; the same against a hub that is in fact alive (it must end fenced).
- **Failure scenarios and edge cases.** The internet is also down (paper procedure); a sale already paid in cash on the dead hub and re-rung in the cloud (PB-324).
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-321 — Planned handover and failback

*Plan item E3-14. Includes drill D5.*

- **Objective and scope.** Move a restaurant to a hub, or back to one, at day close, by the steps of plan section 8.8.
- **Dependencies.** PB-318, PB-310, PB-223.
- **Files and modules.** `web/manage/`; `frontend/src/manage/`; `docs/runbooks/`.
- **Database and API.** None new.
- **Acceptance criteria.** (1) Failback completes in under 30 minutes (p). (2) The new hub holds the reference data and the last 35 days (p) of checks before the handover. (3) A training sale prints, opens the drawer and shows in the kitchen before the handover. (4) If a step before the handover fails, the restaurant stays in cloud mode and nothing has changed. (5) The runbook is followed by someone who did not write it.
- **Automated tests.** The handover refused at each precondition; the sequence end to end against a second database.
- **Failure scenarios and edge cases.** A till left on the old address; a held ticket from yesterday.
- **Hours.** 10–16
- **Definition of done.** Common definition.

#### PB-322 — Hub replacement and recovery mode

*Plan item E3-15; rule HB-5. Includes drills D2 and D4.*

- **Objective and scope.** A replacement hub is a new origin, installed from the cloud. A dead hub's disk delivers its remaining records in a mode that does nothing else.
- **Dependencies.** PB-315, PB-319, PB-307.
- **Files and modules.** `engine/sync/`; a founder command for recovery mode; `docs/runbooks/`.
- **Database and API.** An origin's state: active or retired.
- **Acceptance criteria.** (1) A failed hub is replaced from the cloud, as a new origin, in under one hour (p). (2) Drill D2: after two hours of offline sales, the dead hub's disk delivers every record, each applied once. (3) Drill D4: a hub brought back from an old copy is refused, and nothing is applied. (4) A retired origin can never write again.
- **Automated tests.** Recovery mode against a copied database; the fork check; a retired origin's write.
- **Failure scenarios and edge cases.** The disk is readable only in part; the replacement is installed while the old hub is still switched on.
- **Hours.** 12–20
- **Definition of done.** Common definition.

#### PB-323 — The hub's independent backup

*Plan item E3-15; plan section 8.8, "Three protections". Includes drill D7.*

- **Objective and scope.** A separate, encrypted copy of a hub's unsent records on storage outside its own disks, refreshed at least every minute (p), and a tested recovery from it.
- **Dependencies.** PB-322. PA-24.
- **Files and modules.** A timed command on the hub image; the recovery command of PB-322; `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) With both disks gone, every record up to the last backup is recovered from the backup alone, each once. (2) The loss is no more than the stated interval. (3) The backup is unreadable without a key the founder holds apart from the hub. (4) The backup is never used to start a hub again as the same origin. (5) The recovery is timed, written up, and repeated every three months (p).
- **Automated tests.** Backup and recovery against a disposable database; a recovery attempted with the wrong key.
- **Failure scenarios and edge cases.** The backup storage is full or unplugged (alert); the backup is taken in the middle of a transaction (it holds only committed records).
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-324 — Late records and the gap declaration

*Plan item E3-15; rule HB-6. Includes drill D6.*

- **Objective and scope.** Records from an earlier epoch are settled by rule where that is safe and by a manager where it is not. When records are lost for good, a manager states the gap.
- **Dependencies.** PB-319, PB-322, PB-224.
- **Files and modules.** `engine/sync/`; `web/manage/`; `frontend/src/manage/`; `engine/pos/integrity.py`.
- **Database and API.** `late_records`, `gap_declarations`.
- **Acceptance criteria.** (1) A finished sale on a check nothing has touched since is applied automatically, marked "recovered". (2) A late record that touches a changed check is listed for a manager and never merged; the manager's choice is a recorded override. (3) A closed day is never rewritten: recovered records are a dated addition. (4) Drill D6: a gap declaration produces a day report flagged incomplete, with the exposure stated. (5) A card payment with no closed check appears in reconciliation.
- **Automated tests.** Each row of the late-record table of plan section 8.8; a gap declaration and its report.
- **Failure scenarios and edge cases.** The same sale rung on the dead hub and again in the cloud; a late cash movement on a closed drawer session; late records arriving weeks later.
- **Hours.** 13–23
- **Definition of done.** Common definition.

### 8.8 Hub: card payments and drills

#### PB-325 — Card payments in hub mode

*Plan section 8.4, card payment row. Focused review: payments.*

- **Objective and scope.** In hub mode a card payment goes till → hub → cloud → provider. The hub makes the attempt's label; the cloud is the only place that talks to a provider.
- **Dependencies.** PB-315, PB-113.
- **Files and modules.** `engine/pos/payments.py`; `web/hub/`.
- **Database and API.** Indicative: `POST /api/hub/card-payments`, called by the hub with the label.
- **Acceptance criteria.** (1) The cloud never starts a second payment for a label it has seen. (2) With the internet down, the till says cards are unavailable and offers cash or an external-card tender. (3) The one-attempt-per-terminal rule is enforced in the cloud. (4) A result that reaches the cloud while the hub is cut off reaches the hub when it returns, and the check then closes.
- **Automated tests.** The hub's request repeated; the link cut after the provider approved; a payment whose check record the cloud has not yet received (SY-12).
- **Failure scenarios and edge cases.** The customer paid, the hub lost the answer, and staff took cash as well (shown in reconciliation); a refund requested on the hub while offline.
- **Hours.** 8–14
- **Definition of done.** Common definition.

#### PB-326 — Hub drills and runbooks

*Plan item E3-12. Documented manual checks.*

- **Objective and scope.** Every row of plan section 8.5 and drills D1 to D7 of plan section 8.8, performed on the kit and written up, and the hub's runbooks completed.
- **Dependencies.** PB-320 to PB-325.
- **Files and modules.** `docs/runbooks/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) Each drill has a written result with its times. (2) Each runbook is followed by someone who did not write it. (3) The hardware targets of plan section 7.7 are measured again with tills and printers on the hub.
- **Automated tests.** None; the automated counterparts are in PB-317, PB-319 and PB-322 to PB-324.
- **Failure scenarios and edge cases.** A drill fails: the entry it tests is reopened, and the drill is repeated in full.
- **Hours.** 17–31
- **Definition of done.** The cloud-plus-hub deployment's readiness list (plan section 18.2) can be met.

## 9. E4 — Full service (PB-401 to PB-422, 300–450 hours)

Tables, open checks, rounds, splitting, kitchen stations and ordering from a table. Dine-in is excluded by the product brief today; nothing here can start before PC-1 is approved.

### 9.1 Tables

#### PB-401 — Tables, sections and seats

*Plan item E4-01. Focused review: database migration.*

- **Objective and scope.** The restaurant's tables, the sections they belong to, and the seats at each, managed by a manager.
- **Dependencies.** E2. PC-1.
- **Files and modules.** `engine/pos/` tables module; `web/manage/`; one migration.
- **Database and API.** `dining_tables`, `floor_sections`, `seats`. Indicative: `/api/manage/tables/…`.
- **Acceptance criteria.** (1) A table belongs to one restaurant and one section. (2) A table with an open check cannot be removed; it can be retired when free. (3) Table names are unique within a restaurant.
- **Automated tests.** Constraint tests; the second-restaurant fixture.
- **Failure scenarios and edge cases.** A table renamed while occupied; a section with no tables; two managers editing the layout at once.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-402 — Floor plan and table status

*Plan item E4-01.*

- **Objective and scope.** A screen that shows every table as free, seated, ordered or paid, and opens a table's check on a touch.
- **Dependencies.** PB-401, PB-404.
- **Files and modules.** `frontend/src/register/`; `web/register/`.
- **Database and API.** A read of tables with their status, worked out by the engine from the table's check. A register channel on the stream.
- **Acceptance criteria.** (1) Status is the engine's; the screen works out none. (2) A change made on one device shows on the others within one tick. (3) The layout is usable at the reference sizes.
- **Automated tests.** Component tests for each status; two devices on one floor.
- **Failure scenarios and edge cases.** Sixty tables; a table whose check was split; a stale screen after a reconnection.
- **Hours.** 18–27
- **Definition of done.** Common definition.

#### PB-403 — Layout for carried devices

*Plan item E4-09. Priority: Should.*

- **Objective and scope.** Every server task works on a phone-sized screen.
- **Dependencies.** PB-402, PB-405.
- **Files and modules.** `frontend/src/register/`.
- **Database and API.** None.
- **Acceptance criteria.** (1) Seating, ordering a round, sending, splitting and taking payment each work at the phone reference size. (2) No task needs sideways scrolling. (3) A device carried out of Wi-Fi range shows "Reconnecting" and loses nothing that was sent.
- **Automated tests.** Layout tests at the reference sizes; an end-to-end round on a narrow viewport.
- **Failure scenarios and edge cases.** A device that sleeps in a pocket mid-order; a very long item name.
- **Hours.** 12–18
- **Definition of done.** Common definition.

### 9.2 Open checks, rounds and seats

#### PB-404 — An open check on a table

*Plan items E4-01, E4-02. Focused review: database migration.*

- **Objective and scope.** A table has at most one open check unless it was split. The check stays open across several orders.
- **Dependencies.** PB-401, PB-102.
- **Files and modules.** `engine/pos/checks.py`; one migration; `tests/integration/test_table_checks.py`.
- **Database and API.** `checks.dining_table_id`; a uniqueness rule for one open, unsplit check per table. Indicative: `POST /api/register/tables/{table}/checks`.
- **Acceptance criteria.** (1) A second open check on a table is refused unless it comes from a split. (2) Two servers seating one table at once produce one check. (3) A check records the server who opened it and the number of guests.
- **Automated tests.** Racing opens; the split exception; guest-count boundaries.
- **Failure scenarios and edge cases.** A check opened and never ordered on; a table freed with a check still open.
- **Hours.** 14–20
- **Definition of done.** Common definition.

#### PB-405 — Rounds

*Plan item E4-02.*

- **Objective and scope.** Each round sent to the kitchen is its own order on the table's check. Earlier rounds are untouched.
- **Dependencies.** PB-404, PB-219.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** None new: a round is a cart, a review and an order, as today, attached to an existing check.
- **Acceptance criteria.** (1) A second round creates a second order and changes nothing in the first. (2) What the check owes is the sum of its orders, less adjustments. (3) Each round makes its own kitchen ticket. (4) A round on a check being paid is refused.
- **Automated tests.** Three rounds on one check; a round racing a payment.
- **Failure scenarios and edge cases.** A price that changed between rounds (each round keeps the price it was rung at); a round sent twice by a double tap (the existing confirm rule gives one order).
- **Hours.** 16–24
- **Definition of done.** Common definition.

#### PB-406 — Seats on lines

*Plan item E4-02.*

- **Objective and scope.** A line can carry the seat it is for, so the kitchen and a later split know who ordered what.
- **Dependencies.** PB-405.
- **Files and modules.** The engine's cart and order lines; one migration; `frontend/src/register/`.
- **Database and API.** An optional seat on cart lines, copied to review and order lines by the existing copy.
- **Acceptance criteria.** (1) A seat is optional. (2) The kitchen ticket and the receipt show it. (3) A seat that does not exist at that table is refused. (4) Existing orders without seats are unaffected.
- **Automated tests.** Copy from cart to order; the refusal; tickets with and without seats.
- **Failure scenarios and edge cases.** A guest who moves seats; a shared dish with no seat.
- **Hours.** 10–16
- **Definition of done.** Common definition. A change to approved tables (cart, review and order lines) is approved first.

#### PB-407 — Dine-in orders, paid at the end

*Plan item E4-02. Focused review: payments.*

- **Objective and scope.** The dine-in order type, and closing a table: one or more tenders against a check that holds several orders.
- **Dependencies.** PB-405, PB-204.
- **Files and modules.** `engine/pos/checks.py`; the engine's order types; `web/register/`; `frontend/src/register/`.
- **Database and API.** `dine_in` added to the order types. No pickup fields apply.
- **Acceptance criteria.** (1) A dine-in order needs no pickup time and no contact details. (2) A check with three orders closes when paid exactly. (3) The table shows free only when its check is closed or voided. (4) A dine-in order never appears in the pickup queue.
- **Automated tests.** Open, three rounds, pay, close; the dashboard's queue unchanged.
- **Failure scenarios and edge cases.** Guests leave without paying (a recorded void with an override, or the check stays open and is listed at day close); a tip added at payment.
- **Hours.** 20–30
- **Definition of done.** Common definition.

### 9.3 Transfer, merge and split

#### PB-408 — Transfer

*Plan item E4-03.*

- **Objective and scope.** Move a check to another table, or to another server.
- **Dependencies.** PB-404.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`.
- **Database and API.** A transfer is an appended record; the check's table and server are worked out from the latest. Indicative: `POST /api/register/checks/{check}/transfer`.
- **Acceptance criteria.** (1) A check moves between tables and between servers. (2) A move to an occupied table is refused, and merge is offered. (3) The transfer names who did it. (4) Reports credit sales to the server holding the check when it closes.
- **Automated tests.** Each move; two transfers at once.
- **Failure scenarios and edge cases.** A transfer during a payment; a transfer to a server who is not signed in.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-409 — Merge

*Plan item E4-03.*

- **Objective and scope.** Two checks become one. Orders are never changed; only which check bills them.
- **Dependencies.** PB-408.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`.
- **Database and API.** The orders of one check are attached to the other by appended records; the emptied check is closed as merged.
- **Acceptance criteria.** (1) The merged check owes exactly the sum of the two. (2) Adjustments move with their check. (3) A check with a tender on it cannot be merged away. (4) The merge can be seen in the audit trail.
- **Automated tests.** Totals before and after; the tender refusal; two merges racing.
- **Failure scenarios and edge cases.** Merging a check with itself; merging checks with percentage discounts.
- **Hours.** 12–18
- **Definition of done.** Common definition.

#### PB-410 — Split by item or by seat

*Plan item E4-03.*

- **Objective and scope.** Lines move to a new check before payment, chosen by item or by seat.
- **Dependencies.** PB-406, PB-409.
- **Files and modules.** `engine/pos/checks.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** A check bills lines, not only whole orders: `check_lines` (which check bills which order line), appended. This replaces PB-101's "one check per order" with "one check per line"; DR-4 decides whether to build it that way from the start.
- **Acceptance criteria.** (1) The parts always sum to the whole, to the cent, including tax. (2) A line is billed by exactly one check. (3) A check-level discount is shared between the parts by a stated rule. (4) A split after a tender is refused.
- **Automated tests.** Generated splits that always sum; tax on each part; the one-check-per-line rule under a race.
- **Failure scenarios and edge cases.** One shared item split between two guests; a split of a check with a service charge.
- **Hours.** 16–24
- **Definition of done.** Common definition.

#### PB-411 — Split evenly

*Plan item E4-03.*

- **Objective and scope.** Pay one check in N equal shares, with the odd cent in the first share.
- **Dependencies.** PB-107, PB-407.
- **Files and modules.** `engine/pos/pricing.py`; `frontend/src/register/`.
- **Database and API.** None new. Shares are tenders on one check.
- **Acceptance criteria.** (1) Shares sum to the total. (2) A share already paid is not recalculated when the number of shares changes; only what remains is shared again. (3) A tip is added to its own share.
- **Automated tests.** Generated cases; a change from three shares to four after one is paid.
- **Failure scenarios and edge cases.** Two equal shares on one card within five minutes on Helcim (PA-18); a share that is declined.
- **Hours.** 12–18
- **Definition of done.** Common definition.

### 9.4 Courses and stations

#### PB-412 — Kitchen stations and routing

*Plan item E4-05. Focused review: database migration.*

- **Objective and scope.** An item goes to its station by its category.
- **Dependencies.** PB-219.
- **Files and modules.** `engine/pos/kitchen.py`; `web/manage/`; one migration.
- **Database and API.** `kitchen_stations`; a station per menu category, set by a manager.
- **Acceptance criteria.** (1) Each ticket item reaches exactly one station. (2) An item with no station goes to a default station and is flagged. (3) A routing change affects new tickets only.
- **Automated tests.** Routing table tests; the default; a change mid-service.
- **Failure scenarios and edge cases.** A station removed with items waiting; an item whose category changed.
- **Hours.** 14–20
- **Definition of done.** Common definition.

#### PB-413 — Item status and station screens

*Plan item E4-05.*

- **Objective and scope.** Each item moves waiting → started → ready. Each station sees its own items; an expediter's screen sees the whole ticket.
- **Dependencies.** PB-412, PB-220.
- **Files and modules.** `engine/pos/kitchen.py`; `web/kitchen/`; `frontend/src/kitchen/`.
- **Database and API.** An appended status history per ticket item, in the pattern of order statuses. Kitchen commands: start, ready, recall.
- **Acceptance criteria.** (1) A status change states the status it expects to leave, as staff actions do today. (2) A ticket is ready when all its items are. (3) Changes show on other screens within the targets of plan section 7.7. (4) A station screen can act only on its own station.
- **Automated tests.** Every transition and refusal; two screens acting on one item.
- **Failure scenarios and edge cases.** An item marked ready by mistake; a voided line already started.
- **Hours.** 18–27
- **Definition of done.** Common definition.

#### PB-414 — Ticket timers

*Plan item E4-05.*

- **Objective and scope.** A ticket older than its target time is marked.
- **Dependencies.** PB-413.
- **Files and modules.** `frontend/src/kitchen/`; a target time setting.
- **Database and API.** A target time per station or per restaurant. Ages are worked out from the sent time and the engine's clock, never counted by a timer (ADR-0010 rule 4).
- **Acceptance criteria.** (1) A ticket is marked at its target time, within one tick. (2) A screen hidden for ten minutes shows the right ages when shown again. (3) The mark needs no sound to be noticed.
- **Automated tests.** Ages with the clock set; the hidden-tab case.
- **Failure scenarios and edge cases.** The engine's clock is set backwards in a test; a ticket recalled after being bumped.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-415 — Courses: hold and fire

*Plan item E4-04. Priority: Should.*

- **Objective and scope.** A line can belong to a course. A held course reaches the kitchen only when a server fires it.
- **Dependencies.** PB-405, PB-413.
- **Files and modules.** `engine/pos/kitchen.py`; `web/register/`; `frontend/src/register/`.
- **Database and API.** A course on the line; a "fired" record per course of an order.
- **Acceptance criteria.** (1) A held course makes no kitchen ticket item until fired. (2) Firing twice sends once. (3) A held course is visible on the till, with how long it has been held. (4) The order itself is unchanged by firing.
- **Automated tests.** Hold, fire, double fire; a course fired from a second device.
- **Failure scenarios and edge cases.** A table that leaves before the last course is fired; a held course at day close.
- **Hours.** 16–25
- **Definition of done.** Common definition.

#### PB-416 — Station printers

*Plan item E4-05.*

- **Objective and scope.** A station can have its own printer, and a ticket prints at each station that has items on it.
- **Dependencies.** PB-412, PB-222.
- **Files and modules.** `engine/pos/printing.py`, `engine/pos/kitchen.py`.
- **Database and API.** A printer per station, with a stand-in.
- **Acceptance criteria.** (1) Each station's slip lists only its items, with the ticket number and table. (2) The copy rule for unknown prints applies per station. (3) A station whose printer is offline falls back to its stand-in, and the slip says so.
- **Automated tests.** A ticket across three stations; an offline printer; the copy rule.
- **Failure scenarios and edge cases.** One station's slip prints and another's does not; a station with a screen and no printer.
- **Hours.** 12–18
- **Definition of done.** Common definition.

### 9.5 Tips, service charges and server reports

#### PB-417 — Tips at the table

*Plan item E4-06. Focused review: payments.*

- **Objective and scope.** A tip is entered at payment. Whether a tip can be changed after payment depends on the provider and is settled before this entry is written.
- **Dependencies.** PB-407, PB-107. UD-10.
- **Files and modules.** `engine/pos/tenders.py`; `providers/`; `frontend/src/register/`.
- **Database and API.** None new, unless a later tip change is supported: then an appended tip adjustment on the tender.
- **Acceptance criteria.** (1) A tip is entered at payment, on the terminal where the adapter can and on the till where it cannot. (2) Tips appear in their own report column, never in sales. (3) A cash tip is recorded apart from the sale.
- **Automated tests.** Both tip paths; reports with tips.
- **Failure scenarios and edge cases.** A tip on a split share; a tip larger than the check; a refund of a tipped payment.
- **Hours.** 12–18
- **Definition of done.** Common definition.

#### PB-418 — Automatic service charge

*Plan item E4-06.*

- **Objective and scope.** A service charge is added by itself for parties at or above a set size.
- **Dependencies.** PB-106, PB-404. UD-9 (Q-006: how a service charge is taxed and described).
- **Files and modules.** `engine/pos/pricing.py`; `web/manage/`.
- **Database and API.** The party size and the rate as restaurant settings.
- **Acceptance criteria.** (1) The charge applies at the set size and not below it. (2) It is shown as its own line on the check and the receipt. (3) Removing it needs a permission and a reason. (4) It follows a split in proportion.
- **Automated tests.** The boundary; removal; a split.
- **Failure scenarios and edge cases.** The guest count changed after ordering; a check merged across the threshold.
- **Hours.** 10–15
- **Definition of done.** Common definition.

#### PB-419 — Server and section reports

*Plan item E4-07.*

- **Objective and scope.** Sales, tips, voids and discounts by server and by section. A server sees their own checks; a manager sees all.
- **Dependencies.** PB-224, PB-408.
- **Files and modules.** `engine/pos/reports.py`; `web/manage/`, `web/register/`; `frontend/src/manage/`.
- **Database and API.** Read-only.
- **Acceptance criteria.** (1) Every figure sums to the day's report. (2) A server cannot read another server's checks through any address. (3) A transferred check is credited by the stated rule.
- **Automated tests.** A fixture day with a known answer; the generated permission matrix.
- **Failure scenarios and edge cases.** A server who worked two sections; a check transferred three times.
- **Hours.** 18–27
- **Definition of done.** Common definition.

### 9.6 Ordering from a table's code

#### PB-420 — Table codes

*Plan item E4-08. Priority: Should. Focused review: authentication.*

- **Objective and scope.** Each table has a signed link, printed as a QR code, that opens the diner site for that table.
- **Dependencies.** PB-401. PC-1.
- **Files and modules.** `engine/pos/` tables module; `web/manage/`; the diner web adapter.
- **Database and API.** A code per table that can be replaced. An address the code opens.
- **Acceptance criteria.** (1) A code names one table of one restaurant and cannot be altered to name another. (2) A manager can replace a table's code, and the old one stops working. (3) A code opens ordering only while the restaurant has table ordering on.
- **Automated tests.** Tampered codes; replaced codes; the switch.
- **Failure scenarios and edge cases.** A photographed code used from outside the restaurant (PB-422); a code for a retired table.
- **Hours.** 12–18
- **Definition of done.** Common definition.

#### PB-421 — The diner site in table mode

*Plan item E4-08. Priority: Should.*

- **Objective and scope.** An order sent from a table's code is added to that table's check, and staff see that the table sent it.
- **Dependencies.** PB-420, PB-405.
- **Files and modules.** The diner web adapter and screens; `engine/pos/checks.py`.
- **Database and API.** The order's channel records "table". The diner's cart, review and confirm are unchanged; the confirm attaches the order to the table's open check.
- **Acceptance criteria.** (1) The order appears on the table's check as a round of its own. (2) Staff see it marked as sent from the table. (3) No pickup time or payment is asked for. (4) If the table has no open check, one is opened and staff are told. (5) Allergy statements work as on the website.
- **Automated tests.** A table order end to end; no open check; the existing diner tests unchanged.
- **Failure scenarios and edge cases.** Two guests ordering at once from one table; an order sent as the check is being paid.
- **Hours.** 20–30
- **Definition of done.** Common definition.

#### PB-422 — Safety rules for table ordering

*Plan item E4-08. Priority: Should. Focused review: authentication.*

- **Objective and scope.** Limit what a stranger with a table's code can do.
- **Dependencies.** PB-421.
- **Files and modules.** The diner web adapter; the engine's ordering rules; `web/manage/`.
- **Database and API.** Settings: whether a table order needs a staff member's acceptance; limits per table and per period.
- **Acceptance criteria.** (1) A restaurant can require staff to accept each table order before it reaches the kitchen. (2) Orders from one table beyond a set rate are held for staff. (3) A table order on a free table is always held for staff.
- **Automated tests.** The acceptance setting; the rate limit with the clock set; a free table.
- **Failure scenarios and edge cases.** A code shared online; a guest who has left the table.
- **Hours.** 8–12
- **Definition of done.** Common definition.

## 10. Work the plan makes conditional — not entries, not estimated

Each of these is opened only by a measurement or a decision. Listing them here keeps them out of the backlog until then.

| Work | Opened only by |
|---|---|
| The hub sends print jobs straight to printers (remedy 2 of plan section 7.7) | PB-122 or PB-326 measuring a missed threshold |
| The printer's push mode, which needs a message broker (remedy 3) | The same, and a decision record for the new component |
| The till's browser reaching the printer on the local network (remedy 4) | The same |
| A hardware bridge, in Rust or otherwise (remedy 5) | Remedies 1 to 4 measured and an acceptance threshold still failing, or a required device with no network interface — by the rule of plan section 7.8 |
| Adapters for Stripe Terminal, CardPointe or Finix; embedded payments | The owner's decision (plan section 9.11) |
| E5: kiosk, groups of locations, inventory, analytics, loyalty | A product decision for each |

## 11. Unresolved decisions

Kept apart from the entries, as the owner asked. An entry that names one of these cannot become a `Ready` task until it is settled. **PA-n** and **PC-n** are the plan's own numbers (plan sections 19.1 and 19.4).

### 11.1 The owner's decisions

| # | Decision | Plan reference | Blocks |
|---|---|---|---|
| UD-1 | Whether and when Stage E starts, and the numbers in its gate | PA-1; plan section 15.2 | Everything |
| UD-2 | The six proposed changes to approved documents | PC-1 to PC-6 | E1 (PC-2, PC-3); every E4 entry (PC-1); the hosting decision (PC-4) |
| UD-3 | Whether Stage C takes online payment | PA-9; PR-7; brief D-1, M-3 | When PB-101, PB-104 and PB-112 to PB-116 are built; PB-H13 |
| UD-4 | Whether the restaurant is always the merchant, on its own account (recommended: yes) | PA-7; PC-6 | PB-117, PB-118, PB-H08 |
| UD-5 | Pricing, and whether the product takes a fee on Square payments or a profit share from Helcim | PA-8; brief D-7 | The platform-revenue part of PB-215; PB-H12 |
| UD-6 | Founder support hours when a restaurant depends on the till | PA-11; brief D-11 | PB-301; the sole-till readiness list |
| UD-7 | Stage E first, or integration with the restaurant's existing till (F-6) | PA-10 | Everything |
| UD-8 | When EH is built: straight after E2, or when a restaurant that wants Helcim is known | PA-19 | PB-H01 to PB-H14 |
| UD-9 | Legal answers: payments, tax by item, tips, service charges, receipts, the product's own PCI position (Q-006); customer data and messages (Q-002, Q-004); pilot terms (Q-007) | PA-6; PR-6 | PB-105, PB-106, PB-221, PB-418, PB-229, PB-230; any real payment |
| UD-10 | Whether a tip may be changed after payment. The plan says it "depends on the provider — to be confirmed" | Plan item E4-06 | PB-417 |
| UD-11 | Every number marked (p): the hardware targets, the times of plan section 8.8, lock-out and override thresholds | PA-23 | The acceptance criteria that quote them |
| UD-12 | When the hub part of E3 is built: with the rest of E3, or when the first restaurant whose requirements call for a hub is known. *Identified while writing this backlog; the plan supports both deployments and does not say.* | Plan section 8.3 | PB-305 to PB-326 |

### 11.2 Decision records to be proposed and accepted

None exists yet. The workflow allows a decision record only after the capability's requirements are approved.

| # | Decision record | Needed before | Entries |
|---|---|---|---|
| DR-1 | Staff and device authentication | Stage C; extended at E1 | PB-108 to PB-110, PB-124, PB-308 |
| DR-2 | Enforced separation between restaurants | Stage C | Every entry that stores money (PR-3) |
| DR-3 | Hosting, with PC-4 as a criterion | Stage C | PB-301 to PB-303 |
| DR-4 | The check, tender and payment-attempt model. Labels on money commands, beside ADR-0008. How a register's ticket holds a cart, beside ADR-0009. Whether a check bills whole orders or order lines from the start — E4's split by item needs lines | E1, or Stage C under UD-3 | PB-101 to PB-104, PB-113, PB-116, PB-203, PB-410 |
| DR-5 | The payment boundary: its operations, declared capabilities, where provider adapters sit in the dependency rule, and Square as the first provider | E1 | PB-112, PB-114, PB-118 |
| DR-6 | How provider credentials are stored, encrypted and renewed | E1 | PB-117, PB-118, PB-H08 |
| DR-7 | Timed jobs and any long-running sender: a departure from ADR-0006's "nothing else" if they run inside the application | E1 | PB-115, PB-118, PB-213, PB-H06, PB-301, PB-315, PB-323 |
| DR-8 | The printing path, from the hardware trial's measurements | E2 | PB-219 to PB-222, PB-416 |
| DR-9 | Helcim as the second provider, with the answers to PA-12 to PA-15 | EH | PB-H02 to PB-H11 |
| DR-10 | The store hub: synchronisation, the transactional counter, write mode, fencing, recovery, the independent backup, local trust, and a version for the hub's API (ADR-0011 rule 8 expects one when a client is not built from the same commit) | The hub part of E3 | PB-306 to PB-326 |
| DR-11 | Taking money from payments, after UD-5 | PB-H12, or any fee on Square | PB-215 in part; PB-H12 |
| DR-12 | Two additions beside ADR-0011. **(a)** Amounts typed by staff. Rule 6 says "No request contains an amount". A till must send what a person typed: cash handed over, a counted drawer, a tip, a paid-out, a discount. The rule's purpose — the browser never computes money — is kept. **(b)** New API groups beside the three of rule 1: register, kitchen, print, provider, manage, hub. *Identified while writing this backlog.* | E1 | PB-104, PB-106, PB-107, PB-111, PB-204, PB-208 to PB-210, PB-217, PB-218 |

### 11.3 Questions for providers, vendors, tests and counsel

| Plan reference | Question | Answered by | Entries |
|---|---|---|---|
| PA-2 | What this till must do better than the provider's own | Restaurants; then the owner | The gate (UD-1) |
| PA-3 | Each provider's written confirmation that a third-party till may drive its terminal; what the product itself must validate under PCI DSS | Square; Helcim; Q-006 | PB-118, PB-211, PB-H02 |
| PA-4 | Offline card payments for a third-party till | Square; Helcim | PB-211, PB-325 |
| PA-5, PA-20 | Whether fetching printers meet the targets; the shortest asking interval; the exact retry behaviour of the chosen model and firmware when it reports a result; whether a model accepts jobs sent directly | The printers' manuals; then PB-122 | PB-121, PB-122, PB-219, PB-221 |
| PA-12 to PA-15 | Helcim: tips on the terminal; the cancel notification, time-out and asking a request's state; fees per payment; a limited token | Helcim | PB-H03, PB-H04, PB-H07, PB-H08, PB-H09 |
| PA-16 | Whether to apply to Helcim's partner programme, and on what terms | Owner; then Helcim | PB-H12 |
| PA-17 | Whether a Square application that takes a fee needs a review by Square | Square | PB-215 in part |
| PA-18 | Whether Helcim declines two equal payments on one card at a terminal within five minutes | A test in PB-H11 | PB-212, PB-411 |
| PA-21 | The Helcim Card Reader driven by API | Helcim; then PB-H14 | PB-H14 |
| PA-22 | How tills find and trust a hub; how printers are re-pointed in an emergency | PB-305; the security design | PB-308, PB-320 |
| PA-24 | Where a hub's independent backup is kept | PB-305 | PB-323 |

### 11.4 Real-world actions that will need the owner's authorisation at the time

Not decisions to take now. Each is a purchase, an account or an acceptance of terms, and none is authorised by this backlog.

| Action | First needed by |
|---|---|
| The development kit: receipt printer, cash drawer, kitchen printer | PB-121, PB-122 |
| A Square developer account, and a Square Terminal | PB-118, PB-211 |
| A Helcim developer test account; a Smart Terminal, bought or lent; a Card Reader | PB-H01, PB-H14 |
| Any application to a provider's partner programme, and any agreement | PB-H12 |
| A small computer, a second disk, backup storage and a battery backup for the hub trial | PB-305, PB-307 |
| A router with a cellular backup, and its plan | PB-304 |
| Hosting, paid storage for the independent backup, and every production deployment | PR-1, PB-302, PB-303 |
| Any test with a real card or real money | PB-211, PB-H03 |

## 12. Traceability and totals

### 12.1 Plan items to entries

| Plan item | Entries | Plan item | Entries |
|---|---|---|---|
| E1-01 | PB-101, PB-102, PB-104 | E1-08 | PB-123, PB-124 |
| E1-02 | PB-103, PB-111 | E1-09 | PB-119, PB-120, PB-121 |
| E1-03 | PB-105, PB-106, PB-107 | E1-10 | PB-111 |
| E1-04 | PB-108, PB-110 | E1-11 | PB-125 |
| E1-05 | PB-109 | E1-12 | PB-121, PB-122 |
| E1-06 | PB-112, PB-113, PB-114, PB-115 | E1-13 | PB-118 |
| E1-07 | PB-116 | E1-14 | PB-117 |
| E2-01 | PB-201, PB-202 | E2-12 | PB-206 |
| E2-02 | PB-203 | E2-13 | PB-207 |
| E2-03 | PB-204, PB-209 | E2-14 | PB-213 |
| E2-04 | PB-211, PB-214 | E2-15 | PB-226 |
| E2-05 | PB-204, PB-212 | E2-16 | PB-227 |
| E2-06 | PB-221, PB-222 | E2-17 | PB-228 |
| E2-07 | PB-208, PB-210 | E2-18 | PB-229 |
| E2-08 | PB-217, PB-218 | E2-19 | PB-230 |
| E2-09 | PB-219, PB-220, PB-222 | E2-20 | PB-215 |
| E2-10 | PB-205 | E2-21 | PB-216 |
| E2-11 | PB-223, PB-224, PB-225 | EH-01 | PB-H01 |
| EH-02 | PB-H02 | EH-08 | PB-H09 |
| EH-03 | PB-H03, PB-H04 | EH-09 | PB-H10 |
| EH-04 | PB-H05 | EH-10 | PB-H12 |
| EH-05 | PB-H06 | EH-11 | PB-H13 |
| EH-06 | PB-H07 | EH-12 | PB-H14 |
| EH-07 | PB-H08 | EH exit | PB-H11 |
| E3-01 | PB-301 | E3-09 | PB-311 |
| E3-02 | PB-302 | E3-10 | PB-309, PB-322 |
| E3-03 | PB-303 | E3-11 | PB-312 |
| E3-04 | PB-304 | E3-12 | PB-326 |
| E3-05 | PB-305 | E3-13 | PB-318, PB-319 |
| E3-06 | PB-306, PB-307, PB-308 | E3-14 | PB-320, PB-321 |
| E3-07 | PB-310 | E3-15 | PB-322, PB-323, PB-324 |
| E3-08 | PB-313 to PB-317 | E3-16 | PB-316 |
| Plan 8.4, card row | PB-325 | E4-05 | PB-412, PB-413, PB-414, PB-416 |
| E4-01 | PB-401, PB-402, PB-404 | E4-06 | PB-417, PB-418 |
| E4-02 | PB-404 to PB-407 | E4-07 | PB-419 |
| E4-03 | PB-408 to PB-411 | E4-08 | PB-420, PB-421, PB-422 |
| E4-04 | PB-415 | E4-09 | PB-403 |

Every plan item from E1-01 to E4-09 has at least one entry. No entry lacks a plan item: PB-325 comes from the card-payment row of plan section 8.4, which the plan's backlog did not list as an item of its own.

**Payment requirements (plan section 9.10).** PY-1: PB-112. PY-2: PB-117. PY-3: PB-104, PB-107, PB-204. PY-4: PB-113, PB-204, PB-H03. PY-5: PB-218, PB-H06, PB-H10. PY-6: PB-113, PB-115, PB-116. PY-7: PB-118, PB-214, PB-H05. PY-8: PB-H10. PY-9: PB-215. PY-10: PB-117, PB-H08. PY-11: PB-H10. PY-12: PB-216. PY-13: PB-101, PB-211, PB-221. PY-14: PB-213, PB-H09.

**Integrity rules (plan section 10.3).** Rules 1 to 3: PB-101, PB-104, PB-106. Rule 4: PB-113. Rule 5: PB-218. Rule 6: PB-208. Rule 7: PB-124. Rule 8: every entry (ADR-0007). Rule 9: PB-218. Rule 10: PB-113. Rule 11: PB-117. Rule 12: PB-107. Rule 13: PB-313. Rule 14: PB-319. Rule 15: PB-209. Rule 16: PB-316, PB-324. Each is added to the one check command of PB-125.

### 12.2 Hours, against plan section 16

| Group | Entries | Hours | Plan |
|---|---|---|---|
| E1 Checks and tenders | PB-101 to PB-104 | 40–60 | 40–60 |
| E1 Pricing | PB-105 to PB-107 | 30–50 | 30–50 |
| E1 Staff, roles, devices | PB-108 to PB-111 | 35–55 | 35–55 |
| E1 Payment boundary and simulator | PB-112 to PB-116 | 40–60 | 40–60 |
| E1 Provider accounts, credentials, Square sandbox | PB-117, PB-118 | 15–25 | 15–25 |
| E1 Print queue, lost confirmations, hardware trial | PB-119 to PB-122 | 25–40 | 25–40 |
| E1 Audit, overrides, integrity check | PB-123 to PB-125 | 20–30 | 20–30 |
| **E1** | 25 | **205–320** | 205–320 |
| E2 Register screens | PB-201 to PB-207 | 70–110 | 70–110 |
| E2 Cash and drawer sessions | PB-208 to PB-210 | 30–45 | 30–45 |
| E2 Square Terminal and reconciliation | PB-211 to PB-214 | 45–70 | 45–70 |
| E2 Fees, effective rate, terminal replacement | PB-215, PB-216 | 10–20 | 10–20 |
| E2 Voids and refunds | PB-217, PB-218 | 20–30 | 20–30 |
| E2 Kitchen and printing | PB-219 to PB-222 | 40–65 | 40–65 |
| E2 Reports and day close | PB-223 to PB-225 | 35–50 | 35–50 |
| E2 Runbooks, outage procedure, training mode | PB-226 to PB-228 | 25–40 | 25–40 |
| **E2** | 28 | **275–430** | 275–430 |
| **EH** | 11 | **125–200** | 125–200 |
| E3 Monitoring, restore, safe updates, second line | PB-301 to PB-304 | 60–90 | 60–90 |
| E3 Trial and decision record | PB-305 | 20–30 | 20–30 |
| E3 Hub: image, trust, updates | PB-306 to PB-309 | 60–100 | 60–100 |
| E3 Hub: menu, order numbers, website pause | PB-310 to PB-312 | 30–50 | 30–50 |
| E3 Hub: synchronisation and harness | PB-313 to PB-317 | 70–110 | 70–110 |
| E3 Hub: write mode and fencing | PB-318, PB-319 | 30–50 | 30–50 |
| E3 Hub: failover, failback, replacement, backup, late records | PB-320 to PB-324 | 55–90 | 55–90 |
| E3 Hub: card payments, drills and runbooks | PB-325, PB-326 | 25–45 | 25–45 (the plan calls this group "drills and runbooks") |
| **E3** | 26 | **350–565** | 350–565 |
| E4 Tables | PB-401 to PB-403 | 40–60 | 40–60 |
| E4 Open checks, rounds, seats | PB-404 to PB-407 | 60–90 | 60–90 |
| E4 Transfer, merge, split | PB-408 to PB-411 | 50–75 | 50–75 |
| E4 Courses and stations | PB-412 to PB-416 | 70–105 | 70–105 |
| E4 Tips, service charges, server reports | PB-417 to PB-419 | 40–60 | 40–60 |
| E4 Table codes | PB-420 to PB-422 | 40–60 | 40–60 |
| **E4** | 22 | **300–450** | 300–450 |
| **Total** | **112** | **1,255–1,965** | 1,255–1,965 |

The hours are the plan's, divided. They are no more certain for being divided: plan section 16 says how far to trust them, and they should be scaled once Stage A's own estimate has been tested against a finished slice.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-18 | First draft, at the owner's request of that day, from `pos-plan.md` at commit `029dca4` | — |
