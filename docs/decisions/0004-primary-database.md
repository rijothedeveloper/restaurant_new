# ADR-0004: Primary database — PostgreSQL, run locally in Stage A

| | |
|---|---|
| **Status** | Proposed |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect (`database-architect` to confirm when `docs/data-model.md` is drafted) |
| **Decided by** | Product owner |
| **Requirements** | REQ-016, REQ-024, REQ-025, REQ-081, BR-032, BR-040, NFR-006, NFR-011, NFR-012, NFR-022, NFR-030, NFR-033; EVAL-030; brief G-10 |
| **Review group** | 2 — the core stack. Depends on ADR-0002 |

## Context — the decision and the problem it solves

**Decision needed:** which database holds the product's data, and where that database runs during Stage A.

The data is the menu, carts, orders with their status history, conversations, and the records the integrity check and the evaluation need. The requirements are strict about it:

- a cart survives a restart of the product (NFR-011); no confirmed order is lost or duplicated by an interruption, including one that falls between a confirmation and its result (NFR-012);
- one confirmation creates exactly one order, however often it is pressed or retried, from one view or two (REQ-025);
- an order is created only if what the rules hold still equals what the diner was shown (REQ-024), and is then a fixed copy that never changes (BR-032);
- two views may change one cart at the same moment (REQ-016); a staff action pressed twice makes one change (BR-040);
- at least fifty tests are written to break these rules, and one failure blocks a milestone (EVAL-030).

Stage A runs only on the founder's own equipment (NFR-033) at a load of thirty orders an hour (NFR-006). The owner's candidate is PostgreSQL.

## Options considered

### Option A — PostgreSQL 18, installed on the founder's machine (recommended)

*PostgreSQL* is an open-source relational database that runs as its own small server program; the application connects to it.

Verified on 2026-12-13: each major version is supported for five years. Version 18 (current release 18.7) was first released on 2025-09-25 and is supported until November 2030. Version 19.0 was released on 2026-11-19 — less than a month ago. Google's managed PostgreSQL service lists 18 as its default and does not yet list 19. The licence is the PostgreSQL Licence, "a liberal Open Source license, similar to the BSD or MIT licenses".

- **For:** transactions (a group of changes that is saved entirely or not at all), constraints the database itself enforces (for example "at most one order per cart"), and row-level locks, which let a confirmation and a simultaneous cart change take turns on one cart while other diners are unaffected. Exact number types for money and time-zone-aware timestamps. The same database is offered as a managed service by every large cloud, so the integrity tests proven in Stage A remain valid when the product is hosted — the locking behaviour they exercise does not change.
- **Against:** a server program to install, start and keep at a known version; a test database to create and reset; some operating knowledge (users, connections). Heavier than a file.

### Option B — SQLite (the simpler alternative)

A complete relational database in a single file, used through a library inside the application. Nothing to install or run.

- **For:** the least possible operation — a reset is deleting a file. It has real transactions and constraints. Its own documentation says "any site that gets fewer than 100K hits/day should work fine with SQLite"; Stage A is far below that. It allows "only … one writer at any instant in time", which at this load makes simultaneous changes *easier* to reason about, not harder.
- **Against:** the same one-writer rule means the tests for simultaneous confirmation and concurrent cart changes would prove the rules under SQLite's whole-database lock, not under the row-level locking of the database a hosted product would use. With native SQL (ADR-0005, as proposed) every query is written in one database's dialect. And SQLite's own checklist reads "Is the data separated from the application by a network? → choose client/server" — which is what hosting normally means.
- **Cost to migrate later:** ESTIMATE: 2–4 tasks, about 10–30 founder hours, to convert the schema and queries — plus re-proving every concurrency and integrity test and reassessing the milestones accepted on them (EVAL-030). That work would land at the start of Stage C, just as real orders are about to depend on it.

### Option C — MySQL or MariaDB

- Able to do this job. No advantage for it here, and the owner's other candidates assume PostgreSQL.

### Option D — A hosted document database

- **Against:** an order with lines, options and a status history is relational data with rules that span several records — the kind of rule a relational database enforces itself and a document store leaves to the application (architect's judgement). It would also be a hosted service in a stage that must run on the founder's equipment.

### Option E — A managed PostgreSQL service during Stage A

- **Against:** the same engine as A, but a paid service that needs an account and the owner's authorisation, to hold fictional data that a laptop holds perfectly well. Firebase's SQL Connect pricing page states that "Cloud SQL pricing starts as low as $9.37 / month", without saying for what configuration. Not needed before external deployment.

### Where it runs in Stage A

On the founder's machine, accepting connections from that machine only. Two ways to do that:

| | Installed directly (recommended) | In a container (alternative) |
|---|---|---|
| How | The operating system's package manager; on macOS, Homebrew's `postgresql@18` formula (18.7) | The official PostgreSQL image, version pinned in a file in the repository |
| For | One fewer tool. Reachable from the same machine only, by default: "The default value is localhost, which allows only local TCP/IP 'loopback' connections" | The exact version is recorded in the repository; the data is disposable; the same image can serve CI later |
| Against | The version is set on the machine, not in the repository | Needs a container runtime. Docker Desktop is free for "small businesses (fewer than 250 employees AND less than $10 million in annual revenue)" but installing it means agreeing to Docker's Subscription Service Agreement — the owner's act (an open-source runtime such as Colima is the other route). Docker's documentation warns: "Publishing container ports is insecure by default" — a published port is opened on every network address of the machine unless the loopback address is named — so one omitted setting would expose the database to the local network (NFR-033) |
| To switch later | Under an hour either way — the application sees only a connection address | |

Docker is on the owner's list, and containers are the usual way to package an application for hosting. That is a reason to adopt it when the product is first deployed (Group 5) — no Stage A requirement needs it, and under the brief's rule L-2 learning value does not justify a component no requirement needs. ASSUMPTION: the founder's machine is a Mac; the install method is an implementation detail for the foundations task.

### Comparison

| | A — PostgreSQL, local | B — SQLite | E — managed PostgreSQL now |
|---|---|---|---|
| Development complexity | Low | Lowest | Low |
| Operational complexity (one person) | One local server to keep running | None | An account, a network path, a bill |
| Order integrity (I-1…I-4) | Proven on the engine that production would use | Proven under different locking; re-proved on moving | As A |
| Cost to move away later | Between PostgreSQL hosts: copy the data. Away from PostgreSQL: rewrite the SQL | 10–30 founder hours plus re-proving integrity (ESTIMATE) | — |

## Decision — recommendation and justification

We propose **PostgreSQL 18, installed directly on the founder's machine and listening on the loopback address only**, as the product's one database for Stage A. No hosted database is used.

SQLite would carry Stage A's load with ease, and that is said without reservation. PostgreSQL is recommended over it for one reason: Stage A's most valuable output, after the working product, is the proof that the integrity rules hold under simultaneous use — and that proof is specific to how a database locks. Proving it once, on the engine the product would keep, costs one local install now; proving it twice costs a migration at the worst moment.

PostgreSQL 18 and not 19: version 19.0 was released on 2026-11-19, less than a month before this ADR. Version 18 has had more than a year of maintenance releases (now 18.7), is supported until November 2030, and is the default on Google's managed PostgreSQL service, which does not yet list 19.

## Estimated costs

- **Stage A:** $0 — open source, run locally. Founder time, ESTIMATE: 1–2 hours to install it and learn the handful of commands (start, stop, connect, reset), against none for SQLite.
- **Indicative, later:** a managed instance is the usual way to run it for real customers. The only figure verified is the statement on Firebase's SQL Connect pricing page that "Cloud SQL pricing starts as low as $9.37 / month", which does not say what configuration it covers; Google Cloud's own Cloud SQL price table could not be read. ESTIMATE: $10–$40 a month for one small instance with backups — to be replaced by published prices in the hosting decision (Group 5). It would sit inside the brief's $150–$300 monthly planning budget.

## Learning value

Database engineering where it matters most: transactions, constraints, locking and isolation, seen at work on a real integrity problem. Learning did not need to influence this recommendation; it points the same way.

## Vendor lock-in and reversibility

PostgreSQL is open source and offered by many suppliers, so there is no *vendor* lock-in: moving between hosts is a copy of the data. There is *dialect* lock-in: with native SQL (ADR-0005), leaving PostgreSQL later would mean rewriting queries and re-proving integrity. That is accepted deliberately — it is the same cost Option B would incur, paid never instead of once.

## Consequences

- **Gains:** the invariants that must never break can be stated in the database itself; one engine from the first test to production.
- **Costs:** a local server to look after; tests need a real database and a way to reset it.
- **Future voice and messaging channels:** more interfaces mean more simultaneous writers to the same carts and orders, which is where row-level locking earns its keep. Nothing is added for them now (NFR-032).
- **Follow-up:** `database-architect` writes `docs/data-model.md` for PostgreSQL 18; the foundations task installs it, creates the development and test databases, and sets up the migration check.

## Revisit when

- PostgreSQL 19 has had two or more maintenance releases and the chosen host offers it: plan the upgrade.
- The product is first deployed externally: a managed instance, backups and a restore target are decided then (Group 5).
- Load is not a trigger in sight: one small PostgreSQL instance serves volumes far beyond NFR-006. Serving many restaurants reopens the data-ownership decision (Group 3), not this one.

## Background for the owner

**What problem it solves.** Keeping the product's facts safe and consistent when things happen at the same moment or stop half-way. Two examples from the requirements: a diner presses Confirm five times in two seconds (REQ-025.1), and the product is stopped between a confirmation and its result (NFR-012.1). In both, exactly one order for RO-1 must exist afterwards.

**How it works.** Three ideas carry most of the weight. A *transaction* wraps several changes — create the order, copy its three lines, record "Submitted", mark the cart as submitted — so that either all are saved or none is; a crash in the middle leaves nothing half-done. A *constraint* is a rule the database refuses to break, whoever asks: "one order per cart" means a second order for the same cart is rejected by the database even if the application has a bug. A *row lock* makes two requests for the same cart wait their turn:

```mermaid
sequenceDiagram
    participant P1 as Confirm (1st press)
    participant P2 as Confirm (2nd press)
    participant DB as PostgreSQL
    P1->>DB: begin, lock this cart's row
    P2->>DB: begin, lock this cart's row
    Note over P2,DB: waits — the row is locked
    P1->>DB: create order for RO-1 at $31.18, mark cart submitted, commit
    DB-->>P2: lock granted — cart is already submitted
    P2->>DB: read the existing order, commit
    Note over P1,P2: both presses are answered with the same single order
```

**Why it is appropriate here.** The product's hardest promises are exactly the ones a relational database with transactions exists to keep. Putting them in the database means they hold for every interface and every future adapter without each having to remember them.

**What would happen without it.** If orders were kept in files or in the program's memory, a restart would lose carts (NFR-011), and a crash at the wrong instant could leave an order created but its cart still open — and the diner's next press would create a second one.

**When we would outgrow the simpler solution.** SQLite stops being the simpler choice the moment the database must live on a different machine from the application, or more than one copy of the application must write at once — which is the first external deployment, not a traffic figure.

**Sources** (all checked 2026-12-13). PostgreSQL versioning policy — <https://www.postgresql.org/support/versioning/>. Licence — <https://www.postgresql.org/about/licence/>. Row-level locks — <https://www.postgresql.org/docs/current/explicit-locking.html>. Default `listen_addresses` — <https://www.postgresql.org/docs/18/runtime-config-connection.html>. SQLite, "Appropriate Uses" — <https://www.sqlite.org/whentouse.html>. Homebrew formula, registry metadata — <https://formulae.brew.sh/api/formula/postgresql@18.json>. Colima, an MIT-licensed open-source container runtime for macOS, as an alternative to Docker Desktop — <https://github.com/abiosoft/colima>. Cloud SQL supported versions — <https://docs.cloud.google.com/sql/docs/postgres/db-versions>. Cloud SQL starting price, as quoted on Firebase's SQL Connect pricing page — <https://firebase.google.com/docs/sql-connect/pricing>. Docker Desktop licence — <https://docs.docker.com/subscription/desktop-license/>. Docker port publishing — <https://docs.docker.com/engine/network/port-publishing/>.
