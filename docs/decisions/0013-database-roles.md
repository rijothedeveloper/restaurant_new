# ADR-0013: Database roles in Stage A — bootstrap, migration and runtime are three roles

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | Main session (`docs/security.md` section 4, SD-1), from the comparison in `docs/data-model.md` section 10.5 |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | BR-032, BR-040, NFR-022, NFR-033; ADR-0004 arrangement items 4, 5 and 7; ADR-0005; ADR-0012; workflow (ADR trigger: a departure from an accepted ADR) |
| **Review group** | 2 — the database. Refines ADR-0004, arrangement item 5; supersedes nothing else in it |

## Context — the decision and the problem it solves

**Decision needed:** which database role each part of the product connects as in Stage A.

ADR-0004, arrangement item 5, accepted one role: "The application connects as the image's one built-in user, a superuser … a separate role with fewer rights is decided with hosting (Group 5)." With one superuser, nothing in the database limits the application: it could alter a table, switch off the status trigger, or rewrite a confirmed order, and BR-032 ("never change afterwards") rests on code review alone (`docs/data-model.md`, finding F-8). The owner asked for three roles on 2026-12-13 (Q-027).

## Options considered

### Option A — three roles from the foundations milestone (chosen)

| Role | Used by | May |
|---|---|---|
| `postgres` — the image's built-in superuser | The one set-up command, and the founder for administration | Create the other two roles and the database. Nothing in the running product connects as it |
| `app_migrator` — owns the database and every table | dbmate; the loader; the reset and a participant's deletion (NFR-022); test clean-up | Create and change the schema; everything on its own tables |
| `app_runtime` — owns nothing; not a superuser; cannot create roles or databases | The FastAPI process, and nothing else | Only what `GRANT` statements give it, table by table |

- **For:** the application cannot change the schema, disable the trigger of ADR-0012 or the foreign keys, or alter an order's fixed copy — the database refuses. A missing grant fails a test in Stage A and not at hosting.
- **Against:** a set-up command, a `GRANT` in each migration that creates a table, and three credentials instead of one (ESTIMATE 2–4 founder hours, `docs/data-model.md` section 10.5).

### Option B — one superuser, as ADR-0004 item 5 (the simpler alternative)

- **For:** nothing to build.
- **Against:** the three rules above rest on review.
- **Cost to migrate later:** one migration of `GRANT`s and a changed setting; no data moves. Cheap — which is why the data model first recommended deferring it.

### Option C — two roles (owner and application)

The form drafted as AM-3 in the data model. Dbmate would connect as the superuser. It is Option A without separating bootstrap from migration; rejected because the migrations would then be able to do what only a superuser may, and would not run unchanged on a hosted database.

## Decision — recommendation and justification

We will use Option A, under these rules.

1. **`app_runtime` holds explicit grants only**, written in the migration that creates each table. No blanket or default privileges. The starting table of rights is `docs/data-model.md` section 10.5.
2. **Order history is immutable by privilege.** `app_runtime` has no `UPDATE` or `DELETE` on `order_lines`, `order_line_options`, `order_status_events` or the three review tables, no `DELETE` on `orders` or `carts`, and no `TRUNCATE` anywhere.
3. **Legitimate status changes are preserved.** `app_runtime` may update exactly three columns of `orders`: `status`, `confirmed_pickup_at` and `allergy_reviewed_at`. Which changes of status are legitimate is still decided by the conditional update of ADR-0008 rule 7 and refused otherwise by the trigger of ADR-0012; the privilege only fences the columns.
4. **The two founder deletions and the loader run as `app_migrator`**, from the terminal. Menu and settings commands and the clock run as `app_runtime`.
5. **Credentials are separate, and the application receives only its own.** The FastAPI process is given the `app_runtime` connection setting and no other database credential. The `postgres` and `app_migrator` passwords are in a second local file that the application's settings never read. Both files are ignored by Git; a committed example of each holds placeholders.
6. **Roles are not schema.** They carry passwords, so one repeatable set-up command creates them; they are in no migration and not in the image's first-start scripts (ADR-0004 item 7).
7. **The test server has the same three roles under test names.** Engine tests connect as the test runtime role; clean-up and the migration check connect as the test migrator, which alone may create databases. The destructive-operation guard recognises the test role names.
8. **Timeouts belong to the role.** The application's three timeouts (`docs/security.md` section 17) are set for `app_runtime`. `app_migrator` does not inherit them; its own are decided when a migration first runs against a database in use.

**Stated limit.** Both credential files are readable by the founder's account, so this does not protect against a program or person acting as the founder on the Mac. It protects against a defect in the application and against a credential reaching a place it should not. A secret store is a hosting decision (Group 5) and is not introduced.

## Estimated costs

No money. ESTIMATE 2–4 founder hours in the foundations task; one `GRANT` line per later table.

## Learning value

*Least privilege* — giving each program only the rights its job needs — seen working: a test tries to alter an order line as the application and is refused. Learning value supported the decision; the alternatives were independently reasonable.

## Vendor lock-in and reversibility

Standard PostgreSQL roles and grants. Returning to one role is a changed connection setting.

## Consequences

- **Gains:** BR-032 is enforced by the database for the application (closes finding F-8 for `app_runtime`); migrations use nothing only a superuser can do, so they run unchanged on a managed database later.
- **Costs:** three credentials; a forgotten grant is a failing test; the founder's deletion commands need the second credential file.
- **Future voice and messaging channels:** no effect; a new adapter connects as `app_runtime`. Nothing is built for them (NFR-032).
- **Follow-up:** `docs/data-model.md` sections 9.5, 9.6 and 10.5; `docs/security.md` sections 4 and 12; the foundations task.

## Revisit when

Hosting is chosen (Group 5): passwords move to the platform's secret store and the superuser loses network login. Or staff sign-in arrives: the founder's deletion commands may need a fourth, narrower role.

## Background for the owner

- **What problem it solves.** A defect — or text typed into a form that somehow became SQL — could otherwise do anything to the database.
- **How it works.** Suppose a faulty statement tried `UPDATE order_lines SET quantity = 1` on order 1042. As `app_runtime` PostgreSQL answers "permission denied"; the engine never had that right. Accepting order 1042 still works, because `status` is one of the three columns it may change.
- **Why it is appropriate here.** Small cost, and the same arrangement production needs.
- **What would happen without it.** The rule would hold only while every statement in the engine is correct.
- **When we would outgrow it.** Many restaurants in one database: separation by restaurant then needs row-level rules as well (ADR-0007).

**Sources** — to be verified in the foundations task before being relied on (`docs/security.md` section 4): that the database's owner may create tables in the `public` schema on PostgreSQL 18 without further grants; that inserting into a table with an identity column needs no right on its sequence; that a trigger owned by `app_migrator` fires for `app_runtime`, which can neither disable it nor set `session_replication_role`.

## Acceptance

Accepted by the product owner on 2026-12-13. The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's approval of the security design, and the three database roles (2026-12-13)":

> Approve the introduction of three database roles from the foundations milestone … Record ADR-0013 and update the affected sections of the approved data model through the established change-control process.

| Owner's direction | Where it is met |
|---|---|
| "must not own the schema, have superuser privileges or have permission to modify immutable historical order data" | Option A's table; rules 1 and 2 |
| "Preserve legitimate order status transitions" | Rule 3 |
| "Separate bootstrap, migration and runtime credentials. The FastAPI process should receive only its required runtime credentials" | Rule 5 |
| "Keep credentials outside version control" | Rule 5 |
| "Document the limitations of local credential isolation without introducing unnecessary secret-management infrastructure" | "Stated limit" |
| "Keep migration timeout settings separate" | Rule 8 |
