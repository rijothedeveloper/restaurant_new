# ADR-0005: Data access and schema migrations — native SQL, and plain-SQL versioned migrations

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect (`database-architect` to confirm when `docs/data-model.md` is drafted) |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-024, REQ-025, REQ-067, REQ-081, BR-032, BR-040, NFR-012, NFR-022, NFR-030; EVAL-030; workflow (automated quality checks: migration validation; focused review of migrations) |
| **Review group** | 2 — the core stack. Depends on ADR-0003 and ADR-0004 |

## Context — the decision and the problem it solves

**Decision needed:** how the application's code reads and writes the database, and how the database's structure is changed over time.

Two things make this more than a library choice. First, the statements that create an order and move its status *are* the implementation of the integrity rules (REQ-024, REQ-025, BR-040): how visible they are decides how well they can be reviewed. Second, the workflow makes database migrations a focused-review area and requires an automated check that migrations apply cleanly to an empty database and to one at the previous version. A *migration* is a small, numbered script that changes the database's structure — add a table, add a column — so that every copy of the database can be brought to the same shape in the same order.

The owner's candidates are "native SQL and asyncpg". This ADR assumes Python (ADR-0003) and PostgreSQL (ADR-0004), both as proposed; if either is decided differently it is redrafted.

## Options considered

### Option A — Native SQL through the asyncpg driver; migrations as plain SQL files applied by dbmate (recommended)

The application's queries are written as SQL text, kept in the ordering engine's data-access modules, and sent by a *driver* (the library that speaks the database's network protocol). Each query is a named function that takes typed values and returns typed objects. Migrations are `.sql` files, applied in order by a small command-line tool that records which have run.

Verified on 2026-12-13: asyncpg 0.32.0 was released on 2026-10-06 under Apache-2.0, is marked Production/Stable, ships builds for Python 3.9 to 3.15, and states support for PostgreSQL 9.5 to 19. dbmate 2.39.0 was released on 2026-12-09 under MIT; it is a single program (installable with Homebrew) that applies plain SQL files and can write the resulting schema to a `schema.sql` file.

- **For:** the statements that carry I-1 to I-4 — lock this cart; insert the order once; move a status only from the status expected — are written out and reviewed exactly as they will run. Nothing generates, reorders or delays them. The schema in `docs/data-model.md`, the migrations and the queries are all the same language, so a migration is a near-mechanical copy of the specification, and the dumped `schema.sql` gives a reviewer one file to compare with it. Fewer layers between a bug and its cause. It is the owner's preference.
- **Against:** more hand-written code turning rows into objects. Nothing checks at build time that a query matches the schema — a misspelt column fails only when that query runs, so every query needs an integration test against a real database (the workflow requires those anyway). Queries with many optional parts become awkward; Stage A has almost none. asyncpg works only in asynchronous code and has its own interface, not Python's common database interface.

In moving parts this is also the simplest option: a driver and SQL, with nothing in between. Option B is simpler in a different sense — less code to write.

### Option B — SQLAlchemy with Alembic (the conventional alternative: least hand-written code)

*SQLAlchemy* is the long-established, very widely used Python database toolkit; as an *ORM* (object-relational mapper) it lets the code work with objects and generates the SQL. *Alembic* is its migration tool. Verified: SQLAlchemy 2.1.10 and Alembic 1.20.1, both MIT.

- **For:** the default most Python teams and most AI-written code reach for; the most documentation; tables declared once drive both queries and generated migrations; far less mapping code.
- **Against:** the ORM decides when SQL is sent and in what order, and can fetch related rows on its own initiative — convenient in general, and the wrong kind of convenience for confirm-what-was-shown, where the order of statements inside the transaction is the point. A reviewer must know the ORM to know what SQL runs. The table definitions in code become a second statement of the schema to keep in agreement with `docs/data-model.md`.
- **Cost to migrate later (A to B):** days, done one module at a time, because all SQL sits behind the engine's data-access functions. The reverse is the same size.

### Option C — Native SQL through psycopg 3 instead of asyncpg

Verified: psycopg 3.3.10, Production/Stable, licensed LGPL-3.0-only, with both ordinary and asynchronous modes.

- **For:** the long-established PostgreSQL driver family for Python; works with or without async. **Against:** no requirement separates the two drivers at this load, so nothing argues for it over the owner's candidate. **Cost to switch later:** about a day — placeholder style and connection handling inside the data-access modules.

### Option D — For migrations only: no migration history in Stage A (the simplest thing that could work)

One `schema.sql`, and the database rebuilt from it whenever the structure changes — reasonable on its face, since Stage A holds only test data that can be reset (NFR-022.1).

- **For:** no migration tool at all. **Against:** conversations and evaluation records are kept until the founder removes them (NFR-022), so the first structural change after A3 would either destroy them or need a migration anyway; and the habit and the check are needed before any real data exists. **Cost to migrate later:** small in hours, but it would arrive in the middle of Stage A.

### Migration tool: dbmate or Alembic

Alembic would work with hand-written SQL, and its documentation describes running it on an asynchronous driver such as asyncpg through SQLAlchemy's async engine, so no second driver is needed. But it brings SQLAlchemy along only to run scripts, and its headline feature — generating migrations from ORM table definitions — would go unused. dbmate does one thing, in the language the specification is written in. Other plain-SQL migration tools exist and were not compared in this pass; the choice among them is reversible in hours.

### Comparison

| | A — native SQL + asyncpg + dbmate | B — SQLAlchemy + Alembic | C — native SQL + psycopg 3 |
|---|---|---|---|
| Development complexity | More code to write; nothing hidden | Least code; a large library to understand | As A |
| Operational complexity (one person) | One extra command-line tool | None extra | As A |
| Order integrity (I-1…I-4) | Critical statements reviewed as written | Reviewed through what the ORM will generate | As A |
| Cost to move away later | To B: days | To A: days | To A: about a day |

## Decision — recommendation and justification

We propose **Option A**: native SQL through asyncpg, with numbered plain-SQL migrations applied by dbmate, under five rules:

1. SQL exists only in the ordering engine's data-access modules, and adapters cannot import the driver: the engine is the only code that reads or writes the database, so no adapter can read or write ordering data except by an engine command. Records that are not ordering data — a conversation's messages, its handovers and outcome, its AI usage and cost — are composed by the conversation adapter and stored through engine commands; the engine keeps them as given (ADR-0002, rule 2).
2. Every value reaches a query as a parameter. SQL text is never assembled from input.
3. One engine command is one transaction, opened in one place.
4. Every query is exercised by an integration test against real PostgreSQL.
5. Migrations are applied in order by the tool; the resulting schema is written to a file in the repository so that it can be compared with `docs/data-model.md`. How to write a migration safely is that document's subject.

The justification is reviewability: in a project where an AI writes the code and independent reviewers must confirm that an order cannot be created twice, the exact SQL is the evidence. The price — more mapping code and the need to test every query — is paid mostly by the implementer and the test suite, not by the owner.

One pitfall the foundations task must close: dbmate skips its schema dump silently when PostgreSQL's `pg_dump` program is not found, and Homebrew does not put a versioned PostgreSQL's programs on the command path by default. The migration check must fail loudly if the dump was not produced.

## Estimated costs

- **Stage A:** $0 — both tools are open source (Apache-2.0, MIT). Founder time, ESTIMATE: a few hours across Stage A, as more SQL to read in implementation notes and reviews than Option B would produce — judgement, not measurement.
- **Indicative, later:** none attributable to this choice.

## Learning value

Database engineering at first hand: the owner reads the real statements, sees which lock is taken and why, and learns migrations as plain SQL before any tool's abstraction. **Learning value did influence this recommendation** (L-5), alongside reviewability: B is independently reasonable and is the more conventional choice.

## Vendor lock-in and reversibility

No vendor. Each piece can be replaced separately: the driver in about a day; native SQL by an ORM in days, module by module; dbmate by any migration tool in hours, since its files are plain SQL. The SQL itself is PostgreSQL's dialect — the lock-in already accepted in ADR-0004.

## Consequences

- **Gains:** integrity-critical statements in plain view; one language from specification to database; a small, inspectable toolchain.
- **Costs:** more code per query; discipline on rules 1 to 4; one more command-line tool to install.
- **Future voice and messaging channels:** none directly. Every interface goes through the engine (ADR-0002), so SQL still lives in exactly one place however many adapters exist. Nothing is built for them now (NFR-032).
- **Follow-up:** the foundations task sets up the driver, the migration tool and the migration-validation check; `docs/data-model.md` is written as PostgreSQL definitions that migrations copy.

## Revisit when

- The number of hand-written queries passes roughly 150, or reporting with many optional filters arrives (Stage C, M-14) — consider a query builder for those queries only. The figure is an ESTIMATE of where mapping code starts to cost more than it teaches.
- Hosting places a connection pooler between application and database in a mode that asyncpg's prepared statements do not support (its documentation gives the setting that avoids this) — settle it in the hosting decision.
- Reviews keep finding row-to-object mapping mistakes.

## Background for the owner

**What problem it solves.** The application has to ask the database questions ("what is in this cart?") and give it instructions ("mark this order accepted"), and the database's structure has to grow as the product does without losing what is already stored.

**How it works.** A *query* is a sentence in SQL. A *parameter* is a blank in that sentence, filled in separately and safely. This is how staff accepting an order can be written so that pressing Accept twice changes the order once (REQ-067.4, BR-040) — an illustration only; the real table and column names are `docs/data-model.md`'s to define:

```sql
UPDATE orders
   SET status = 'accepted', confirmed_pickup_at = $2
 WHERE id = $1 AND status = 'submitted'
RETURNING id;
```

The first press finds the order still `submitted`, changes it and returns its identifier. The second finds no order that is both this one and still `submitted`, so it changes nothing and returns nothing — and the engine reports the order as already accepted. The values `$1` and `$2` travel apart from the SQL text, so nothing a person types can ever be read as part of the command.

An ORM would let the code say something like "set `order.status` to accepted, then save", and would compose a statement itself. A migration, by contrast, is structure, not data: when same-day scheduled pickup arrives at A4, migration number *n* adds a "requested pickup time" column, and applying it to the founder's database leaves A3's evaluation orders exactly as they were.

**Why it is appropriate here.** The product's most important guarantees are a handful of statements like the one above. Writing them by hand costs little and makes each one something the owner and a reviewer can point at.

**What would happen without it.** With an ORM, the same guarantee is achievable, but a reviewer confirms it by reasoning about what the library will emit. With no migration discipline, the founder's database and the test database drift apart, and the first change after real data exists becomes a hand operation on live data.

**When we would outgrow the simpler solution.** Hand-written SQL is outgrown when there are so many routine queries that writing the mapping is the bulk of the work — a Stage C or D concern, addressed by adding a query builder beside it, not by replacing it.

**Sources** (all checked 2026-12-13). asyncpg 0.32.0, package index metadata — <https://pypi.org/pypi/asyncpg/0.32.0/json>; supported versions — <https://github.com/MagicStack/asyncpg>; pooler and prepared statements — <https://magicstack.github.io/asyncpg/current/faq.html>. psycopg 3.3.10 — <https://pypi.org/pypi/psycopg/json>. SQLAlchemy 2.1.10 — <https://pypi.org/pypi/SQLAlchemy/json>. Alembic 1.20.1 and its dependencies — <https://pypi.org/pypi/alembic/json>; "Using Asyncio with Alembic" — <https://alembic.sqlalchemy.org/en/latest/cookbook.html>. dbmate — <https://github.com/amacneil/dbmate>; release 2.39.0 — <https://api.github.com/repos/amacneil/dbmate/releases/latest>. Homebrew's versioned PostgreSQL formula is "keg-only" — <https://formulae.brew.sh/api/formula/postgresql@18.json>.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" in the Decision section reads as "We will". The owner's words for this record, as recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0002 to ADR-0006, and directions for the next pass (2026-12-13)":

> ADR-0005 — ACCEPTED
>
> Native SQL through asyncpg, with dbmate for migrations.
>
> Preserve explicit SQL, parameterized queries, clear transaction ownership and version-controlled migrations.
>
> Include migration testing and database initialization in the subsequent design.

| Owner's direction | Where it will be met |
|---|---|
| Preserve explicit SQL | Rule 1 above, kept as written |
| Preserve parameterised queries | Rule 2 above, kept as written |
| Preserve clear transaction ownership | Rule 3 above; detailed in ADR-0008 (order submission integrity) |
| Preserve version-controlled migrations | Rule 5 above: numbered SQL files in the repository, with the resulting schema committed beside them |
| "Include migration testing … in the subsequent design" | The workflow's automated quality check for migrations — they apply cleanly to an empty database and to one at the previous schema version — set up in the foundations task; `docs/data-model.md`, migration guidance; architecture.md section 8.5 |
| "Include … database initialization in the subsequent design" | architecture.md section 8.5 (how a new development or test database is created, brought to the current schema and given the reference menu); the foundations task; `docs/data-model.md` |

One detail in the Decision section depends on a record still open. The pitfall described there — dbmate skipping its schema dump when `pg_dump` is not found — is stated for a Homebrew installation. How PostgreSQL is run in Stage A, and so where `pg_dump` comes from, is settled by ADR-0004. The obligation stands either way: the migration check fails loudly if no schema dump was produced.
