# Data model — Stage A

| | |
|---|---|
| **Status** | Approved |
| **Owner** | database-architect |
| **Approved by / on** | Product owner, 2026-12-13 |
| **Last changed** | 2026-12-13 (ADR-0013) |

What data Stage A holds and the rules it must always obey: tables, constraints, locks, transactions, indexes, restaurant scoping, migrations and data handling. It is written for PostgreSQL 18 (ADR-0004), native SQL and dbmate migrations (ADR-0005), restaurant-owned records (ADR-0007), the confirmation mechanism of ADR-0008 and the holder key of ADR-0009. It does not repeat those records; it points to them.

**How to read it.**

- **Specification, not code.** The `CREATE TABLE` text below is the specification a migration copies. Statements shown in section 6 are illustrations of the required order of operations; the real queries are the implementer's (ADR-0005, rule 1).
- **Nothing here is decided.** The document is `Draft` until the owner approves it. Points that need the owner, or another document, are collected in section 13 as DM-1 to DM-18. Every place where this document differs from, or adds to, an accepted decision record is listed, quoted and classified in section 15, with proposed wording where a note against the record is needed.
- **This is the second draft.** The owner reviewed the first on 2026-12-13, approved its direction, kept it in Draft and asked for seven refinements (`docs/discovery-notes.md`, section 2). Where each was done: (1) the change stamp — section 6.7; (2) locks, the deadlock claim and the concurrency tests — sections 6.10 to 6.12; (3) backward status changes — sections 4.8 and 5.2; (4) the line-by-line review — its corrections are listed in the change log; (5) scope — section 1.1; (6) security and privacy — section 10; (7) the decision records — section 15.
- **`ASSUMPTION`** marks something assumed in order to proceed. **Not verified** marks PostgreSQL behaviour relied on but not found on the documentation pages read (section 14).
- **Words.** As in the requirements: *diner*, *review* (the presentation before confirming — not the *allergy review*), *interface*. **Ordering core** means everything except conversations and AI records, which are outlined in section 11 and completed with `docs/ai-design.md`.
- **The running example** is RO-1 (requirements §5.1): one Butter Chicken (Medium, Regular) $15.95, two Garlic Naan $7.90, one Mango Lassi $4.95 — $28.80 + $2.38 tax = $31.18, confirmed at 6:00 pm.

## 1. The model in one page

Twenty-five tables in the ordering core. The first draft had twenty-six; section 1.1 accounts for every one of them.

| Group | Tables | Purpose | Driven by |
|---|---|---|---|
| Product-wide | `dietary_labels`, `product_settings` | The fixed list of dietary labels; the settable clock | BR-009; NFR-031 |
| Restaurant | `restaurants`, `opening_periods` | The restaurant, its settings, and the record every lock on "the menu" is taken on | BR-012, BR-020…BR-022, BR-028; ADR-0007; ADR-0008 rule 9 |
| Menu | `menu_categories`, `menu_items`, `menu_item_dietary_labels`, `modifier_groups`, `modifier_options`, `menu_item_modifier_groups` | What can be ordered and at what price | REQ-001…REQ-004; BR-001…BR-009 |
| Change history | `menu_revisions`, `menu_item_versions`, `modifier_option_versions` | The independent witness of "the menu at the moment of confirmation" | REQ-081.2 (I-2); ADR-0008 follow-up |
| Cart | `carts`, `cart_lines`, `cart_line_options`, `cart_unresolved_allergy_texts` | The diner's order in the making | REQ-010…REQ-016, REQ-020, REQ-021, REQ-033, REQ-035, REQ-036; NFR-011; ADR-0009 |
| Review | `cart_reviews`, `cart_review_lines`, `cart_review_line_options` | The engine's record of exactly what it presented | REQ-023, REQ-024, REQ-081.1; ADR-0008 rule 3 |
| Order | `order_counters`, `orders`, `order_lines`, `order_line_options`, `order_status_events` | The fixed copy, its number, its history, and the counter that tells open screens something changed | REQ-025…REQ-031, REQ-060…REQ-074; BR-031, BR-032, BR-040; NFR-030.1; ADR-0010 rule 2 |

No entity exists without a requirement or an accepted decision record. Restaurant scoping rests on ADR-0007, the owner-granted exception, and cites it instead of a requirement.

### 1.1 Which tables the first slice needs — scope and complexity

The owner asked for every table of the first draft to be classified, for each first-slice table to justify itself, and for anything that is abstraction without a need to be removed. **First slice** means created by the first slice's migrations (architecture §5). **Later slice** means created by a later Stage A migration, named. **Deferred** would mean after Stage A. **Removed** means taken out in this revision.

| # | Table | Class | Why it is needed, and what needs it |
|---|---|---|---|
| 1 | `restaurants` | First slice | The owner of every record (ADR-0007) and the one row every menu lock is taken on (ADR-0008 rule 9). Holds the tax rate, time zone and preparation duration the first slice prices and estimates with (BR-011, BR-020 in part, BR-022) |
| 2 | `dietary_labels` | First slice | BR-009 is in the first slice's rules: labels are "drawn from a fixed list" and "shown and repeated exactly". A list whose members have approved wording is data, so it is a small table (see the note below) |
| 3 | `menu_categories` | First slice | REQ-002: the menu "grouped by category" |
| 4 | `menu_items` | First slice | REQ-001, REQ-002; BR-001, BR-008: what can be ordered, its price, whether it is available |
| 5 | `menu_item_dietary_labels` | First slice | BR-009: which labels an item carries — a many-to-many fact (an item has several labels; a label is on several items) |
| 6 | `modifier_groups` | First slice | BR-002, REQ-003: a group with its minimum and maximum. A row of its own because REQ-001.2 requires one group "used by 8 or more items" |
| 7 | `modifier_options` | First slice | BR-002…BR-004: the choices and their price adjustments |
| 8 | `menu_item_modifier_groups` | First slice | Which groups an item offers — the many-to-many link that sharing a group requires (REQ-001.2) |
| 9 | `menu_revisions` | First slice | REQ-081.2's I-2, in the first slice with REQ-081: the independent witness of the menu at confirmation (ADR-0008 follow-up). Also carries the tax rate each order is checked against (BR-012) |
| 10 | `menu_item_versions` | First slice | The same: each item's price at each revision. REQ-005's price change by founder command is first-slice, so prices do change |
| 11 | `modifier_option_versions` | First slice | The same, for option adjustments, which are part of a line's price (BR-004) |
| 12 | `tax_rate_versions` | **Removed** | Folded into a column of `menu_revisions` (section 4.4). It was one more table for one value per revision |
| 13 | `carts` | First slice | REQ-010…REQ-013; NFR-011 (the cart survives a reload); ADR-0009 rule 4 (the open cart held by a key); ADR-0008 rules 2 and 6 (the row that is locked; the change count) |
| 14 | `cart_lines` | First slice | REQ-010…REQ-012: what the diner has chosen |
| 15 | `cart_line_options` | First slice | REQ-003, BR-002: the options chosen on a line, tied by reference to what that item actually offers |
| 16 | `cart_unresolved_allergy_texts` | Later slice — the next slice (free text and allergy handling) | REQ-036; no free text reaches the first slice (architecture §5) |
| 17 | `cart_reviews` | First slice | REQ-023, REQ-081.1; ADR-0008 rule 3: the engine's record of what it presented, which a confirmation must name |
| 18 | `cart_review_lines` | First slice | The same: the lines as presented, with the prices shown |
| 19 | `cart_review_line_options` | First slice | The same: the options as presented, with the adjustments shown |
| 20 | `order_counters` | First slice | BR-031 (order numbers per restaurant, no gaps from failures — section 6.6) and ADR-0010 rule 2 (the change stamp — section 6.7) |
| 21 | `orders` | First slice | REQ-025…REQ-027; BR-032; ADR-0008 rules 5 and 6: the fixed copy, at most one per cart |
| 22 | `order_lines` | First slice | BR-032; ADR-0008 rule 5 ("a copy of the stored review … written with its lines") |
| 23 | `order_line_options` | First slice | The same |
| 24 | `order_status_events` | First slice | NFR-030.1, BR-040; REQ-067, REQ-069: each status change with its time, reason and who caused it |
| 25 | `opening_periods` | Later slice — widening within A2 | BR-020, BR-021, REQ-022; opening hours are left out of the first slice (architecture §5) |
| 26 | `product_settings` | Later slice — widening within A2; gains the AI settings at A3 | NFR-031's settable clock, left out of the first slice with the hours. Until it exists the engine's clock is the database server's time |

**Counts:** 22 first slice · 3 later slice · 0 deferred · 1 removed — 25 remain.

**Why twenty-two tables for one thin slice is not over-building.** The count follows from three things already decided, not from generality added here: the menu's own shape (eight tables, forced by REQ-001.2's modifier patterns and BR-009); the review and the order being two separate fixed copies (three and four tables — ADR-0008 rules 3 and 5); and the witness (three tables — REQ-081.2). Each could be made smaller only by changing what was decided:

| To remove | Would save | Would cost |
|---|---|---|
| The order's own lines — let an order point at its review (section 4.7, "the simpler alternative") | `order_lines`, `order_line_options` | ADR-0008's rule 5 says the order is "a copy … written with its lines"; a new decision record. The dashboard would read cart-side tables |
| The option tables of reviews and orders — keep each frozen line's options as a JSON list on the line | `cart_review_line_options`, `order_line_options` | Untyped amounts; no reference to `modifier_options` (which section 12's first sentence relies on); "unit price = base + adjustments" checked by unpacking documents |
| Two of the witness tables | Section 4.4, "Is there a cheaper witness?" | As stated there |

None is proposed. They are listed so that the owner can see where the tables come from and choose differently.

**What this revision removed or simplified as abstraction without a need:**

1. `tax_rate_versions` — a table for one value; now a column (section 4.4).
2. The change history's "only what changed" design and its `change_kind` column — replaced by a whole price list per revision, which is fewer tables and a simpler check. `change_kind` classified changes for a reader; no requirement or check read it.
3. `menu_item_versions.is_available` — recorded "in case"; no check reads it.
4. `cart_reviews.built_at` — a timestamp no rule reads, against this document's own "no columns by habit" (section 2).
5. Defaults on copied and safety-relevant columns — not complexity but a hazard: section 2, Defaults.

**What was examined and kept:**

- `dietary_labels` as a table and not a `CHECK` list. BR-009 calls the list "fixed" but gives it "in the example data" and requires the wording to be repeated exactly; a list with wording is data. A `CHECK` would put example data into the schema and the diner-visible wording into code. How the list is loaded stays DM-7, unchanged.
- `product_settings`, a table that can hold one row. The clock is product-wide (ADR-0007), must outlive a restart, and is set from the founder's terminal while the application runs; a row is the simplest shared, durable place. A column on `restaurants` would make it a per-restaurant clock, which ADR-0007 says is not built.
- `opening_periods` — rows, because a day has zero, one or two periods (BR-021).
- `order_counters` — a separate row from `restaurants` because of L-4 (section 6.2): a counter on the restaurant's row would deadlock two confirmations. It now carries both counters.
- The composite keys of restaurant scoping (five extra unique indexes) — the owner's direction on ADR-0007: "restaurant-scoped database constraints where practical".
- `orders.payment_state`, a column with one permitted value. REQ-030 says every order "shall be recorded as payable at pickup"; the column is that record.
- `CHECK` lists that already name `'chat'`, `'scheduled'` and all six statuses in the first slice — architecture §5: the full lifecycle "is in the design from this slice … so that later slices add actions and do not reshape the lifecycle".

**Migration order for the first slice** — so that no later-slice table is created early. Guidance; the split into tasks is `software-architect`'s:

1. Restaurant and menu: `restaurants` (without `ordering_cutoff_minutes`), `dietary_labels` with its rows, `menu_categories`, `menu_items`, `menu_item_dietary_labels`, `modifier_groups`, `modifier_options`, `menu_item_modifier_groups`.
2. Change history: `menu_revisions`, `menu_item_versions`, `modifier_option_versions`.
3. Cart: `carts`, `cart_lines`, `cart_line_options` — without the note, allergy, contact and scheduled-pickup columns (section 9.1).
4. Review: `cart_reviews`, `cart_review_lines`, `cart_review_line_options`.
5. Order: `order_counters`, `orders`, `order_lines`, `order_line_options`, `order_status_events`, then `orders_status_has_history` and, if DM-13 is accepted, the trigger.

Not in the first slice: `cart_unresolved_allergy_texts` (created by the next slice's migration, with the columns that slice adds), `opening_periods` and `product_settings` (created by the A2 widening). *The alternative* — create all twenty-five at once — would save two later migrations and would leave three empty tables and some twenty unused columns in the first slice for reviewers and tests to wonder about. It is not recommended: section 9.1's rule is that a table or column arrives with the slice that first writes it.

## 2. Conventions

**Names.** Tables are plural `snake_case` (`orders`, `cart_lines`), which also avoids the reserved word `order`. Columns are singular `snake_case`; a foreign key is `<thing>_id`; a boolean reads as a statement (`is_available`); money ends in `_cents`; an instant ends in `_at`. Constraints are given names by the migration in the form `<table>_<what>` so that an error names the rule that was broken.

**Primary keys.** `bigint GENERATED ALWAYS AS IDENTITY`: the database hands out 1, 2, 3 … and refuses a value supplied by the code. Chosen because identifiers are small, ordered and easy to read in a log, and nothing in Stage A needs more: an address may carry a cart or review identifier (ADR-0011, rule 3), but the cookie decides who may act on it (ADR-0009, rule 6), so a guessable identifier opens nothing. *The alternative* is a random 128-bit UUID, needed when identifiers are created outside the database or must be unguessable; that day is Stage C ("tracking that … cannot be guessed by someone else", requirements §7). Like every sequence, an identity column leaves gaps after a failed transaction; nothing may depend on identifiers being consecutive. The diner-facing **order number** is a different thing with its own rule (section 6.6).

**Money.** Every diner-facing amount is a whole number of US cents in an `integer` column: $15.95 is `1595`. *The problem:* a floating-point number cannot hold 0.10 exactly, so sums drift by a cent. *Why cents and not PostgreSQL's exact `numeric(10,2)`:* both are exact; whole cents are also exactly what travels to the page (ADR-0011, rule 6: "exact whole cents"), so storage, engine and contract share one representation and no conversion exists to get wrong. This reconciles ADR-0003's "money is never a floating-point number" with ADR-0011. The **tax rate** is not money: it is `numeric(5,3)`, a percentage with three exact decimals (`8.250`), because real rates such as 9.375% exist. The engine computes tax (BR-011); the database independently refuses a stored review or order whose tax is not that rounding (section 4.6). *Outgrown when* a second currency appears — a currency column is added then, not now (BR-010: US dollars). One stated exception: AI cost per conversation is a fraction of a cent and is not diner money; it is outlined as `numeric` in section 11.

**Time.** An instant is `timestamptz`, which stores one absolute moment (internally in UTC) whatever zone it is shown in. Each restaurant has a `time_zone` (an IANA name such as `America/Los_Angeles`); the engine converts every instant to that zone before showing it or applying an opening rule (BR-020; REQ-021.5). Opening periods are wall-clock `time` values per day of the week, because "dinner opens at 5:00 pm" is a local fact that does not move with daylight saving. Three rules follow from the founder's settable clock (NFR-031):

1. **Times that rules read come from the engine's clock, never from a column default.** `submitted_at`, status-change times and review times are passed in by the engine, which reads its clock once per command (ADR-0008, rule 9). A `DEFAULT now()` would ignore a clock the founder has set.
2. **Order is never inferred from time.** The clock can be set backwards, so "which happened first" comes from a counter (`menu_revision`, `change_count`) or from the status chain — not from comparing timestamps.
3. Database sessions run in UTC; no query relies on the session's time-zone setting.

**Text.** Always `text` with a `CHECK (char_length(...) ...)` — never `varchar(n)`, because a cast to `varchar(n)` silently cuts, and the requirements forbid cutting (REQ-010.4, REQ-036). Limits come from the business rules (note 140, BR-007; allergy declaration 500, BR-034; name 50, BR-030); where the requirements give none, a generous technical limit is marked *(technical)*. `char_length` counts Unicode characters, as Python's `len` does; a browser's JavaScript `length` counts differently for some emoji, which is one reason the page only anticipates and the engine decides (ADR-0011, rule 6). An absent text is `NULL`; an empty string is refused, so "no note" has one representation (BR-006 compares notes).

**Fixed lists.** A closed list that the engine's code branches on — order status, interface, pickup kind, reasons — is a `text` column with a `CHECK (... IN (...))` holding stable lowercase codes (`'too_busy'`); the wording shown to people ("Too busy") is the engine's. *Alternatives:* a PostgreSQL `ENUM` type is more compact but awkward to change — a value can be added, not removed; a **lookup table** is right when the list is data with attributes of its own or will be edited per restaurant. `dietary_labels` is a lookup table for that reason: each label has approved wording that is shown word for word (BR-009). *Outgrown when* a list becomes each restaurant's own (ADR-0007, Consequences, item 8): that list moves to a lookup table then. Because the requirements call every number provisional, changing a limit or a list is a one-line migration — deliberate and reviewed, which is the intent.

**Nullable checks are written null-safe.** A `CHECK` passes when its expression is true *or unknown* (`NULL`), so a rule that involves a nullable column uses `IS NULL`, `IS NOT NULL` or `IS NOT DISTINCT FROM`, never a bare `=`.

**The same check wherever a value is stored.** A text that is copied — a note from the cart into its review and its order, a dish's name out of the menu — carries the same `CHECK` in every table that holds it. The copy statement cannot produce a value its source refused, so these checks are a second line, not the first; they are there so that "a note is at most 140 characters" is a property of every stored note. The price: a limit that changes is changed in each of those tables, in one migration (section 9.3).

**Defaults.** A column has a default only where that value is *the* true value of every new row: a new cart is unsubmitted and its change count is 0. A column whose value the engine must decide each time has none — above all a copied or safety-relevant one, such as an allergy flag or a review's blocking reasons — so that a statement which forgets the column fails, instead of storing a value that looks reasonable and is wrong. Where a column is added to a table that already has rows, the migration may give it a default to fill those rows and removes the default in the same file (section 9.3).

**No soft delete, and no columns by habit.** Nothing has a `deleted_at`. An item off the menu is marked unavailable, not removed (REQ-004.1 shows it); an order is never removed by the product (BR-032). The only deletions are the founder's reset and a trial participant's request (NFR-022), both real deletions (section 10). There are no `created_at` / `updated_at` columns added by habit: a time is stored where a rule or a record needs it.

**Delete behaviour.** Every foreign key is `ON DELETE NO ACTION` (the default: deleting a row that is still referenced is an error) with one exception, `cart_line_options`, which goes with its line. Deletion is therefore always explicit, child before parent, and only the two founder commands do it.

## 3. Entities and relationships

```mermaid
erDiagram
    restaurants ||--o{ opening_periods : "is open during"
    restaurants ||--o{ menu_categories : "has"
    menu_categories ||--o{ menu_items : "contains"
    menu_items ||--o{ menu_item_dietary_labels : "carries"
    dietary_labels ||--o{ menu_item_dietary_labels : "labels"
    restaurants ||--o{ modifier_groups : "has"
    menu_items ||--o{ menu_item_modifier_groups : "offers"
    modifier_groups ||--o{ menu_item_modifier_groups : "is offered on"
    modifier_groups ||--|{ modifier_options : "has"
    restaurants ||--|{ menu_revisions : "is changed in"
    menu_revisions ||--|{ menu_item_versions : "records"
    menu_revisions ||--|{ modifier_option_versions : "records"
    restaurants ||--o{ carts : "owns"
    carts ||--o{ cart_lines : "holds"
    menu_items ||--o{ cart_lines : "is chosen in"
    cart_lines ||--o{ cart_line_options : "with"
    modifier_options ||--o{ cart_line_options : "is chosen as"
    carts ||--o{ cart_unresolved_allergy_texts : "is blocked by"
    carts ||--o{ cart_reviews : "was presented as"
    cart_reviews ||--o{ cart_review_lines : "lists"
    cart_review_lines ||--o{ cart_review_line_options : "with"
    carts ||--o| orders : "becomes at most one"
    cart_reviews ||--o| orders : "was confirmed as"
    restaurants ||--|| order_counters : "counts orders and their changes with"
    menu_revisions ||--o{ orders : "was current for"
    orders ||--|{ order_lines : "lists"
    order_lines ||--o{ order_line_options : "with"
    orders ||--|{ order_status_events : "moved through"
```

**Reading guide.** `||--o{` reads "one … to zero or more"; `||--|{` "one to one or more"; `||--o|` "one to at most one". Read it in three bands:

1. **The menu** hangs from the restaurant. A modifier group ("Spice level") is a record of its own that many items offer, so the link between items and groups is a table (`menu_item_modifier_groups`).
2. **The cart side** changes freely: a cart, its lines, each line's chosen options. A *review* is a frozen photograph of the cart as priced and presented.
3. **The order side** never changes: an order is a copy of one review, with a number and a history. The two "at most one" lines into `orders` are the heart of REQ-025: one cart, at most one order.

`product_settings` (one row, the clock) relates to nothing and is not drawn.

## 4. Schema

Order of presentation is also the order of creation (section 9). The comment on each constraint names the rule it enforces.

### 4.1 Product-wide

```sql
CREATE TABLE dietary_labels (
    code   text PRIMARY KEY CHECK (code ~ '^[a-z_]{1,40}$'),           -- stable code, e.g. 'contains_dairy'
    label  text NOT NULL UNIQUE CHECK (char_length(label) BETWEEN 1 AND 40)  -- BR-009: the approved wording, shown exactly
);

CREATE TABLE product_settings (
    id            boolean PRIMARY KEY DEFAULT true CHECK (id),          -- a table that can hold only one row
    clock_offset  interval NOT NULL DEFAULT interval '0'                -- NFR-031: the settable clock
);
```

`dietary_labels` is reference data seeded by migration with the four labels of BR-009 (DM-7). `product_settings` is created with its one row. The engine's clock is the database server's time plus `clock_offset`; setting the clock to "Saturday 6:00 pm" stores the difference, and the clock keeps running from there, which the escalation timings need (NFR-031.2). `ASSUMPTION` DM-3. It is product-wide, as ADR-0007 assumes. The AI provider choice and spending ceiling join this table with section 11.

### 4.2 Restaurant and its settings

```sql
CREATE TABLE restaurants (
    id                           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    code                         text NOT NULL UNIQUE CHECK (code ~ '^[a-z0-9-]{1,40}$'),  -- ADR-0007: the one configuration value names a restaurant by this
    name                         text NOT NULL CHECK (char_length(name) BETWEEN 1 AND 80), -- (technical)
    phone                        text NOT NULL CHECK (phone ~ '^[0-9]{10}$'),              -- the contact option, REQ-029.1, REQ-034.5
    time_zone                    text NOT NULL CHECK (char_length(time_zone) BETWEEN 1 AND 64), -- BR-020; an IANA name; (technical); the loader checks PostgreSQL knows it
    tax_rate_percent             numeric(5,3) NOT NULL
                                 CHECK (tax_rate_percent >= 0 AND tax_rate_percent < 100), -- BR-011, BR-012
    default_preparation_minutes  integer NOT NULL
                                 CHECK (default_preparation_minutes BETWEEN 1 AND 240),    -- BR-022
    ordering_cutoff_minutes      integer NOT NULL
                                 CHECK (ordering_cutoff_minutes BETWEEN 0 AND 240),        -- BR-028; not checked against the duration (A-48)
    menu_revision                bigint NOT NULL CHECK (menu_revision >= 1)                -- section 4.4; advanced by every menu or settings command
);

CREATE TABLE opening_periods (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id  bigint NOT NULL REFERENCES restaurants (id),
    day_of_week    smallint NOT NULL CHECK (day_of_week BETWEEN 1 AND 7),                  -- 1 = Monday
    opens_at       time NOT NULL,
    closes_at      time NOT NULL,
    CHECK (opens_at < closes_at),                                                          -- BR-021: none runs past midnight
    CHECK (extract(second FROM opens_at) = 0 AND extract(second FROM closes_at) = 0),      -- BR-020: compared to the minute
    UNIQUE (restaurant_id, day_of_week, opens_at)
);
```

The settings are columns of the restaurant's row, not a separate table: there is exactly one value of each per restaurant (BR-022: "one value for the whole restaurant"), and ADR-0008's rule 9 takes its lock on this one row. A day with no rows in `opening_periods` is a closed day (BR-021).

*Enforced by the engine, not the database:* that two periods of one day do not overlap (BR-021). PostgreSQL can enforce it with an *exclusion constraint*, but that needs an extension and a range expression for a table of about fourteen rows written only by a founder command that already holds the exclusive menu lock; the loader validates it and a test proves it. Revisit if anything other than a founder command ever writes hours.

### 4.3 Menu

```sql
CREATE TABLE menu_categories (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id  bigint NOT NULL REFERENCES restaurants (id),                            -- ADR-0007
    name           text NOT NULL CHECK (char_length(name) BETWEEN 1 AND 60),               -- (technical)
    UNIQUE (restaurant_id, name),
    UNIQUE (restaurant_id, id)                                                             -- target of the scoped reference below
);

CREATE TABLE menu_items (
    id                bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id     bigint NOT NULL,
    category_id       bigint NOT NULL,
    name              text NOT NULL CHECK (char_length(name) BETWEEN 1 AND 80),            -- (technical)
    description       text NOT NULL CHECK (char_length(description) BETWEEN 1 AND 500),    -- BR-001; (technical)
    base_price_cents  integer NOT NULL CHECK (base_price_cents > 0),                       -- REQ-001.3
    is_available      boolean NOT NULL,                                                    -- BR-008
    FOREIGN KEY (restaurant_id, category_id) REFERENCES menu_categories (restaurant_id, id), -- ADR-0007: an item's category is its own restaurant's
    UNIQUE (restaurant_id, name),                                                          -- one "Garlic Naan" per restaurant
    UNIQUE (restaurant_id, id)
);

CREATE TABLE menu_item_dietary_labels (
    menu_item_id        bigint NOT NULL REFERENCES menu_items (id),
    dietary_label_code  text NOT NULL REFERENCES dietary_labels (code),
    PRIMARY KEY (menu_item_id, dietary_label_code)                                         -- BR-009: an item carries a label or does not
);

CREATE TABLE modifier_groups (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id  bigint NOT NULL REFERENCES restaurants (id),                            -- ADR-0007
    name           text NOT NULL CHECK (char_length(name) BETWEEN 1 AND 60),               -- (technical)
    min_choices    integer NOT NULL CHECK (min_choices >= 0),                              -- BR-002
    max_choices    integer NOT NULL CHECK (max_choices >= 1),                              -- BR-002
    CHECK (min_choices <= max_choices),
    UNIQUE (restaurant_id, id)
);

CREATE TABLE modifier_options (
    id                      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    modifier_group_id       bigint NOT NULL REFERENCES modifier_groups (id),
    name                    text NOT NULL CHECK (char_length(name) BETWEEN 1 AND 60),      -- (technical)
    price_adjustment_cents  integer NOT NULL CHECK (price_adjustment_cents >= 0),          -- BR-002: never negative
    UNIQUE (modifier_group_id, name),
    UNIQUE (modifier_group_id, id)                                                         -- target of section 4.5's reference
);

CREATE TABLE menu_item_modifier_groups (
    restaurant_id      bigint NOT NULL,
    menu_item_id       bigint NOT NULL,
    modifier_group_id  bigint NOT NULL,
    PRIMARY KEY (menu_item_id, modifier_group_id),
    FOREIGN KEY (restaurant_id, menu_item_id)      REFERENCES menu_items (restaurant_id, id),      -- ADR-0007: item and group
    FOREIGN KEY (restaurant_id, modifier_group_id) REFERENCES modifier_groups (restaurant_id, id)  -- belong to one restaurant
);
```

Notes on the modelling:

- **"Required" is not stored.** BR-002 defines a required group as one whose minimum is 1 or more, so `min_choices` says it. A separate `is_required` column could disagree with the minimum; a fact stored once cannot contradict itself. Likewise single-select is `max_choices = 1`.
- **Groups are shared.** REQ-001.2 asks for one group "used by 8 or more items". Spice level is one row offered on many items, so renaming "Extra hot" is one change. The price of sharing is the link table.
- **Options are records of their own**, each with an identifier (architecture §10's request). See section 12 for what that keeps open.
- **Presentation order is load order.** Categories, items, groups and options are shown in the order of their identifiers, which is the order the loader inserted them. No `display_order` column exists because no requirement asks to reorder a menu (DM-9).
- *Enforced by the engine (the loader), not the database:* `max_choices` not exceeding the number of options in the group; a time zone that PostgreSQL knows.

### 4.4 Menu and settings change history — the witness

**The problem.** REQ-081.2 requires a check, runnable at any time, that reports "orders whose prices differ from the menu at confirmation" (I-2). The menu changes; next month the current price of Garlic Naan says nothing about what it was when order 1042 was confirmed. And comparing the order with what the engine computed at confirmation "would only compare the engine with itself" (ADR-0008, follow-up).

**How it works.** Every restaurant has a counter, `menu_revision`. Every menu or settings command — a price, an availability, the tax rate, the hours — adds one to it, inside the same transaction and under the exclusive menu lock (section 6.2), and then records **the whole price list as it now stands**: one `menu_revisions` row carrying the tax rate, one `menu_item_versions` row for every item of that restaurant and one `modifier_option_versions` row for every option — each written by a single `INSERT … SELECT` from the menu tables themselves. An order records the revision that was current when it was confirmed. "The menu at the moment of confirmation" is then a precise thing: the rows at exactly that revision.

```sql
CREATE TABLE menu_revisions (
    restaurant_id  bigint NOT NULL REFERENCES restaurants (id),
    revision       bigint NOT NULL CHECK (revision >= 1),
    tax_rate_percent  numeric(5,3) NOT NULL
                      CHECK (tax_rate_percent >= 0 AND tax_rate_percent < 100),            -- BR-012: the rate in force at this revision
    recorded_at    timestamptz NOT NULL DEFAULT now(),                                     -- real time, for a person reading the history
    PRIMARY KEY (restaurant_id, revision),
    UNIQUE (restaurant_id, revision, tax_rate_percent)                                     -- target of orders' reference (section 4.7)
);

CREATE TABLE menu_item_versions (
    restaurant_id     bigint NOT NULL,
    menu_item_id      bigint NOT NULL,
    revision          bigint NOT NULL,
    base_price_cents  integer NOT NULL CHECK (base_price_cents > 0),
    PRIMARY KEY (menu_item_id, revision),
    FOREIGN KEY (restaurant_id, menu_item_id) REFERENCES menu_items (restaurant_id, id),
    FOREIGN KEY (restaurant_id, revision)     REFERENCES menu_revisions (restaurant_id, revision)
);

CREATE TABLE modifier_option_versions (
    restaurant_id           bigint NOT NULL,
    modifier_option_id      bigint NOT NULL REFERENCES modifier_options (id),
    revision                bigint NOT NULL,
    price_adjustment_cents  integer NOT NULL CHECK (price_adjustment_cents >= 0),
    PRIMARY KEY (modifier_option_id, revision),
    FOREIGN KEY (restaurant_id, revision) REFERENCES menu_revisions (restaurant_id, revision)
);
```

**Example.** The loader creates the menu at revision 1: Garlic Naan 395, tax 8.250. The founder sets the naan to $4.25: the command updates the item, makes revision 2 (tax 8.250) and writes a row for every item and option as they then stand — Garlic Naan 425, everything else as before. RO-1 confirmed before that carries `menu_revision = 1`; the check joins each of its lines to the item's row *at revision 1* and finds 395, which must equal the order line's `base_price_cents`. Illustration of the check for item prices:

```sql
SELECT o.order_number
  FROM orders o
  JOIN order_lines l ON l.order_id = o.id
  LEFT JOIN menu_item_versions v
         ON v.menu_item_id = l.menu_item_id AND v.revision = o.menu_revision
 WHERE l.base_price_cents IS DISTINCT FROM v.base_price_cents;   -- expected: no rows (REQ-081.2); a missing row counts as a difference
```

The option adjustments are checked the same way against `modifier_option_versions`. The tax rate needs no query: the order's reference to `menu_revisions` includes the rate (section 4.7), so an order whose rate is not its revision's rate cannot be stored. The check still runs that count, expecting 0 (as F-7).

**Why the whole list, and not only what changed** (the first draft recorded only the changed rows, in four tables):

- *The check is an equality.* "The rows at revision 5" is a plain join. The first draft's "the latest row at or before revision 5" was a sub-query per line and the place a mistake would hide.
- *A menu command cannot record the wrong thing.* It does not say which item it changed; one statement copies the list from the menu itself. A command that skipped the copy altogether would leave a revision with no rows — and the check above would then report every order confirmed at that revision.
- *The tax rate fits on the revision's own row*, which removes a table (`tax_rate_versions`) and lets a foreign key do part of the checking.
- *The cost* is rows: every founder command writes one row per item and per option — some tens of each on the reference menu (ESTIMATE) — so a hundred commands are a few thousand small rows. *Outgrown when* the menu is edited often or grows to many hundreds of items (menu management, Stage C): record only what changed then, and accept the "latest at or before" lookup.

**Why a revision number and not "the time it committed"** (the ADR's words): a transaction cannot know its own commit time, and the founder's clock can be set backwards, so times cannot order changes reliably. The revision is assigned under the lock that makes changes take turns, so it orders them exactly. `recorded_at` keeps a real time for a person reading the history.

**Why it is independent.** The history is written by menu commands; the order is priced by the confirm command; the check reads only the history and the order. A pricing defect in confirmation cannot also falsify the history.

**The simpler alternative, and its cost.** No history: verify each order only against its review and against arithmetic. That cannot answer "was $3.95 the menu's price then?", so REQ-081.2's I-2 count could not be produced after the fact. **A stricter alternative:** keep prices *only* as version rows, with the current price being the latest one — then a change could never be made without leaving history. It makes every menu read a "latest version" query. Chosen instead: the current value on the menu row, a copy in the history, and one more count in the integrity check — "current prices or tax rate that differ from the rows at the restaurant's current `menu_revision`; restaurants whose `menu_revision` is not their highest revision" — expected 0. That is a deliberate duplication: it buys simple menu reads; it costs one rule the engine must keep, which that count verifies.

**Is there a cheaper witness?** The owner asked. Three were weighed:

| Cheaper form | Saves | Why not |
|---|---|---|
| No history; trust the order and its review | All three tables | Cannot answer "was $3.95 the menu's price then?" at all. REQ-081.2's I-2 count could not be produced, and REQ-081 is in the first slice |
| One row per revision holding the whole price list as a JSON document | Two tables | The list would be untyped and unreferenced: no foreign key to the items, no `CHECK` on a price, and a check query that digs values out of a document. The witness is the one thing that must be easy to trust |
| Have the order remember "the menu's price" itself | All three | That is the engine comparing its answer with its own answer — the reason ADR-0008's follow-up asks for an *independent* witness |

Three small tables written by two `INSERT … SELECT` statements is the least that keeps the witness typed, referenced and independent.

**What is not recorded.** Rows exist for what REQ-081.2 checks: item price, option price, tax rate. Availability is no longer recorded here (the first draft did): I-2 is about prices, and no check reads "was it available at that revision". A change of availability, hours, cutoff or preparation duration still makes a new revision — it advances `menu_revision`, so every open page learns of it (section 6.7) — but leaves no before-and-after value. *Outgrown when* a requirement asks to audit who changed what — Stage C, with staff sign-in.

### 4.5 Cart

```sql
CREATE TABLE carts (
    id                             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id                  bigint NOT NULL REFERENCES restaurants (id),            -- ADR-0007
    holder_key                     text NOT NULL CHECK (holder_key ~ '^[0-9a-f]{64}$'),    -- ADR-0009 rules 3, 4: a fingerprint, never the token
    is_submitted                   boolean NOT NULL DEFAULT false,                         -- requirements §2.1: Submitted is terminal
    change_count                   integer NOT NULL DEFAULT 0 CHECK (change_count >= 0),   -- ADR-0008 rule 2
    pickup_kind                    text CHECK (pickup_kind IN ('asap', 'scheduled')),      -- BR-024
    pickup_scheduled_for           timestamptz,                                            -- BR-024 ‡ (A4)
    contact_name                   text CHECK (char_length(contact_name) BETWEEN 1 AND 50
                                               AND btrim(contact_name) <> ''),             -- BR-030
    contact_phone                  text CHECK (contact_phone ~ '^[0-9]{10}$'),             -- BR-030: ten digits, stored unformatted
    allergy_declaration            text CHECK (char_length(allergy_declaration) BETWEEN 1 AND 500), -- BR-034: at most one, verbatim
    allergy_declaration_interface  text CHECK (allergy_declaration_interface IN ('cart', 'chat')),  -- REQ-073.4: where it was declared
    CHECK ((pickup_kind IS NOT DISTINCT FROM 'scheduled') = (pickup_scheduled_for IS NOT NULL)),
    CHECK ((allergy_declaration IS NULL) = (allergy_declaration_interface IS NULL)),
    UNIQUE (restaurant_id, id)
);

CREATE UNIQUE INDEX carts_one_open_per_holder
    ON carts (restaurant_id, holder_key) WHERE NOT is_submitted;                           -- ADR-0008 rule 6; ADR-0009 rule 4

CREATE TABLE cart_lines (
    id                         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id              bigint NOT NULL,
    cart_id                    bigint NOT NULL,
    menu_item_id               bigint NOT NULL,
    quantity                   integer NOT NULL CHECK (quantity BETWEEN 1 AND 20),         -- BR-005
    note                       text CHECK (char_length(note) BETWEEN 1 AND 140),           -- BR-007: verbatim, never cut
    note_is_allergy_statement  boolean NOT NULL,                                           -- REQ-033; BR-047. No default: section 2, Defaults
    CHECK (note IS NOT NULL OR NOT note_is_allergy_statement),
    FOREIGN KEY (restaurant_id, cart_id)      REFERENCES carts (restaurant_id, id),        -- ADR-0007: the cart's restaurant …
    FOREIGN KEY (restaurant_id, menu_item_id) REFERENCES menu_items (restaurant_id, id),   -- … is the item's restaurant
    UNIQUE (id, menu_item_id)                                                              -- target of the reference below
);

CREATE TABLE cart_line_options (
    cart_line_id        bigint NOT NULL,
    menu_item_id        bigint NOT NULL,
    modifier_group_id   bigint NOT NULL,
    modifier_option_id  bigint NOT NULL,
    PRIMARY KEY (cart_line_id, modifier_option_id),                                        -- BR-002: an option once per line
    FOREIGN KEY (cart_line_id, menu_item_id)
        REFERENCES cart_lines (id, menu_item_id) ON DELETE CASCADE,                        -- options go with their line (REQ-012)
    FOREIGN KEY (menu_item_id, modifier_group_id)
        REFERENCES menu_item_modifier_groups (menu_item_id, modifier_group_id),            -- BR-002: the group is one this item offers
    FOREIGN KEY (modifier_group_id, modifier_option_id)
        REFERENCES modifier_options (modifier_group_id, id)                                -- the option belongs to that group
);

CREATE TABLE cart_unresolved_allergy_texts (
    id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cart_id       bigint NOT NULL REFERENCES carts (id),
    kind          text NOT NULL CHECK (kind IN ('declaration', 'note', 'message')),        -- REQ-036.1, .5 ('message' from A3)
    entered_text  text NOT NULL CHECK (char_length(entered_text) >= 1)                     -- REQ-036.2: kept whole; upper bound: DM-5
);
```

Notes on the modelling:

- **`Empty` and `Open` are not stored.** Requirements §2.1 defines them by whether the cart has lines, so they are derived by counting lines. Only the one irreversible fact is stored: `is_submitted`.
- **The holder key is a column, not a table.** Nothing else is known about a holder — no name, no account (A-21) — so a table of holders would have one column. The cart stores the key "as given" (ADR-0009, rule 4). What is given is a SHA-256 fingerprint of the cookie's token, computed by the adapter: the database, its dumps and anyone at a SQL prompt then never hold a value that works as a cookie (DM-6). The format check proves the column holds 64 hexadecimal characters; it cannot prove the adapter hashed.
- **A partial unique index** is a uniqueness rule that applies only to rows matching a condition. Here: among carts *not yet submitted*, one per restaurant and holder. Priya's browser can have any number of submitted carts (her past orders) but one open cart — and two tabs opening at the same instant cannot create two, because the second insert waits for the first and is then refused (section 6.3).
- **Chosen options are rows, tied to the menu by three references.** Together they make a wrong state impossible to store: a Garlic Naan line cannot carry "Large", because Garlic Naan offers no Size group. *Enforced by the engine:* the counts (Butter Chicken needs exactly one Spice level; up to 2 of 3 Extras — BR-002) and merging identical lines (BR-006). Both need to see several rows at once, which a `CHECK` cannot; they are safe because every cart change holds the cart's lock (section 6.2), and they are re-validated when a review is built.
- **Allergy statements have three homes, one per kind** (BR-047). The *declaration* is one optional text on the cart (BR-034: at most one). A *note that is an allergy statement* is the note itself, flagged — storing its text a second time elsewhere would create two copies that could differ, which is exactly REQ-081.2's "statement differs from what the diner typed". A *statement said in conversation* (REQ-055, A3) is outlined in section 11. The flag is stored, not recomputed, because it records what the diner was shown at the time.
- **The over-limit mark is derived.** A cart "holds an unresolved allergy statement" (REQ-036.1) exactly when it has a row in `cart_unresolved_allergy_texts`; the row keeps the diner's whole text so that it survives a reload (REQ-036.2). Resolving or withdrawing deletes the row (REQ-036.3).

### 4.6 The stored review

```sql
CREATE TABLE cart_reviews (
    id                             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cart_id                        bigint NOT NULL REFERENCES carts (id),
    cart_change_count              integer NOT NULL CHECK (cart_change_count >= 0),        -- ADR-0008 rule 3: the cart version reviewed
    subtotal_cents                 integer NOT NULL CHECK (subtotal_cents >= 0),
    tax_rate_percent               numeric(5,3) NOT NULL,
    tax_cents                      integer NOT NULL CHECK (tax_cents >= 0),
    total_cents                    integer NOT NULL,
    pickup_kind                    text CHECK (pickup_kind IN ('asap', 'scheduled')),
    pickup_scheduled_for           timestamptz,
    estimated_pickup_at            timestamptz,                                            -- the estimate as shown (BR-022)
    contact_name                   text,
    contact_phone                  text,
    allergy_declaration            text,
    allergy_declaration_interface  text,
    blocking_reasons               text[] NOT NULL,                                        -- ADR-0008 rule 3: why it cannot be confirmed. No default:
                                                                                           -- a forgotten value must not read as "confirmable"
    CHECK (total_cents = subtotal_cents + tax_cents),                                      -- BR-011
    CHECK (tax_cents = round(subtotal_cents * tax_rate_percent / 100)),                    -- BR-011: half a cent goes up
    CHECK (estimated_pickup_at IS NULL OR pickup_kind IS NOT DISTINCT FROM 'asap'),
    CHECK ((pickup_kind IS NOT DISTINCT FROM 'scheduled') = (pickup_scheduled_for IS NOT NULL)),   -- as carts
    CHECK ((allergy_declaration IS NULL) = (allergy_declaration_interface IS NULL)),       -- as carts
    CHECK (tax_rate_percent >= 0 AND tax_rate_percent < 100),                              -- as restaurants
    CHECK (char_length(contact_name) BETWEEN 1 AND 50 AND btrim(contact_name) <> ''),      -- BR-030, wherever a name is stored
    CHECK (contact_phone ~ '^[0-9]{10}$'),                                                 -- BR-030
    CHECK (char_length(allergy_declaration) BETWEEN 1 AND 500),                            -- BR-034
    CHECK (allergy_declaration_interface IN ('cart', 'chat')),                             -- REQ-073.4
    UNIQUE (cart_id, id)                                                                   -- target of orders' reference; finds the latest
);

CREATE TABLE cart_review_lines (
    id                         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    review_id                  bigint NOT NULL REFERENCES cart_reviews (id),
    menu_item_id               bigint NOT NULL REFERENCES menu_items (id),
    item_name                  text NOT NULL,
    quantity                   integer NOT NULL CHECK (quantity BETWEEN 1 AND 20),
    base_price_cents           integer NOT NULL CHECK (base_price_cents > 0),
    unit_price_cents           integer NOT NULL CHECK (unit_price_cents >= base_price_cents), -- BR-004: base + adjustments
    line_total_cents           integer NOT NULL,
    note                       text,
    note_is_allergy_statement  boolean NOT NULL,                                               -- no default: section 2, Defaults
    is_available               boolean NOT NULL,                                           -- REQ-005.2: shown as no longer available
    CHECK (char_length(item_name) BETWEEN 1 AND 80),                                       -- as menu_items.name
    CHECK (char_length(note) BETWEEN 1 AND 140),                                           -- BR-007, wherever a note is stored
    CHECK (note IS NOT NULL OR NOT note_is_allergy_statement),                             -- as cart_lines
    CHECK (line_total_cents = unit_price_cents * quantity)                                 -- BR-004
);

CREATE TABLE cart_review_line_options (
    review_line_id          bigint NOT NULL REFERENCES cart_review_lines (id),
    modifier_option_id      bigint NOT NULL REFERENCES modifier_options (id),
    group_name              text NOT NULL,
    option_name             text NOT NULL,
    price_adjustment_cents  integer NOT NULL CHECK (price_adjustment_cents >= 0),
    CHECK (char_length(group_name) BETWEEN 1 AND 60 AND char_length(option_name) BETWEEN 1 AND 60), -- as the menu's names
    PRIMARY KEY (review_line_id, modifier_option_id)
);
```

A review is written once and never altered (ADR-0008, rule 3). Its nullable columns reflect that a review may be of a cart that cannot yet be confirmed; `blocking_reasons` then lists why, and the review is confirmable exactly when the list is empty — one fact, not a flag beside a list. The reason codes the requirements imply are: no lines; contact details missing (REQ-020); pickup choice missing or no longer eligible (REQ-021, BR-025); ordering closed (REQ-022); a line unavailable (REQ-004); an unresolved allergy text (REQ-036). Their spellings are fixed with `docs/api.md`, since the same codes travel in the contract; the migration then adds a `CHECK` on the list.

The **latest** review of a cart is the one with the greatest `id` for that `cart_id`. That is well defined because reviews are only ever inserted while the cart's lock is held, and it needs no "latest" pointer to keep in step. The names and prices are copied into the review — it must keep showing "Garlic Naan $3.95" after the menu says $4.25 — while `menu_item_id` and `modifier_option_id` are kept so that the rebuilt review can be compared by identity and the witness of section 4.4 can be consulted.

The tax `CHECK` is a second, independent statement of BR-011 in the database: `round` on PostgreSQL's exact `numeric` type breaks ties away from zero, which for positive amounts is "a half cent rounds up". For RO-3, 200 × 8.250 / 100 = 16.5 → 17. The engine remains the one place that *computes* tax; the database only refuses a stored review or order that disagrees. A migration test asserts the constraint against RO-1, RO-2, RO-3 and REQ-013.5's $2.95 case (section 14, not verified item 3).

### 4.7 Order

```sql
CREATE TABLE order_counters (
    restaurant_id      bigint PRIMARY KEY REFERENCES restaurants (id),
    last_order_number  integer NOT NULL CHECK (last_order_number BETWEEN 0 AND 999999),    -- BR-031; section 6.6
    order_revision     bigint NOT NULL CHECK (order_revision >= 0)                         -- ADR-0010 rule 2; section 6.7: advanced by every
                                                                                           -- transaction that creates, changes or deletes an order
);

CREATE TABLE orders (
    id                             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    restaurant_id                  bigint NOT NULL,
    order_number                   integer NOT NULL CHECK (order_number BETWEEN 1 AND 999999), -- BR-031: at most 6 characters
    cart_id                        bigint NOT NULL,
    review_id                      bigint NOT NULL,                                        -- ADR-0008 rule 6: no order without a review
    interface                      text NOT NULL CHECK (interface IN ('cart', 'chat')),    -- BR-033
    submitted_at                   timestamptz NOT NULL,                                   -- engine clock; BR-045 counts from it
    menu_revision                  bigint NOT NULL,                                        -- section 4.4: the menu it was priced against
    status                         text NOT NULL CHECK (status IN
                                   ('submitted', 'accepted', 'ready', 'collected', 'rejected', 'cancelled')), -- BR-040: six, no others
    subtotal_cents                 integer NOT NULL CHECK (subtotal_cents > 0),
    tax_rate_percent               numeric(5,3) NOT NULL,                                  -- BR-012: the rate as confirmed
    tax_cents                      integer NOT NULL CHECK (tax_cents >= 0),
    total_cents                    integer NOT NULL,
    payment_state                  text NOT NULL DEFAULT 'due_at_pickup'
                                   CHECK (payment_state = 'due_at_pickup'),                -- REQ-030; requirements §2.3
    pickup_kind                    text NOT NULL CHECK (pickup_kind IN ('asap', 'scheduled')),
    requested_pickup_at            timestamptz,                                            -- BR-027 ‡ (A4)
    estimated_pickup_at            timestamptz,                                            -- BR-022, recalculated at confirmation (BR-025)
    confirmed_pickup_at            timestamptz,                                            -- BR-026: set on accepting
    contact_name                   text CHECK (char_length(contact_name) BETWEEN 1 AND 50
                                               AND btrim(contact_name) <> ''),             -- BR-030, as carts
    contact_phone                  text CHECK (contact_phone ~ '^[0-9]{10}$'),
    allergy_declaration            text CHECK (char_length(allergy_declaration) BETWEEN 1 AND 500),
    allergy_declaration_interface  text CHECK (allergy_declaration_interface IN ('cart', 'chat')),
    has_allergy_statement          boolean NOT NULL,                                       -- REQ-073: fixed at creation. No default: section 2, Defaults
    allergy_reviewed_at            timestamptz,                                            -- REQ-074.2: recorded with the acceptance
    UNIQUE (cart_id),                                                                      -- REQ-025: one cart, at most one order
    UNIQUE (restaurant_id, order_number),                                                  -- BR-031 as accepted: unique within its restaurant
    UNIQUE (restaurant_id, id),
    FOREIGN KEY (restaurant_id, cart_id) REFERENCES carts (restaurant_id, id),             -- ADR-0007
    FOREIGN KEY (cart_id, review_id)     REFERENCES cart_reviews (cart_id, id),            -- the review is of this cart
    FOREIGN KEY (restaurant_id, menu_revision, tax_rate_percent)
        REFERENCES menu_revisions (restaurant_id, revision, tax_rate_percent),             -- BR-012; I-2: the rate is that revision's rate
    CHECK (total_cents = subtotal_cents + tax_cents),                                      -- BR-011
    CHECK (tax_cents = round(subtotal_cents * tax_rate_percent / 100)),                    -- BR-011
    CHECK ((pickup_kind = 'scheduled') = (requested_pickup_at IS NOT NULL)),               -- BR-027
    CHECK ((pickup_kind = 'asap') = (estimated_pickup_at IS NOT NULL)),                    -- BR-027
    CHECK ((confirmed_pickup_at IS NOT NULL)
           = (status IN ('accepted', 'ready', 'collected', 'cancelled'))),                 -- REQ-031.3: nothing "confirmed" before staff accept
    CHECK ((contact_name IS NULL) = (contact_phone IS NULL)),                              -- REQ-020 arrives whole (AS-1; DM-11)
    CHECK ((allergy_declaration IS NULL) = (allergy_declaration_interface IS NULL)),
    CHECK (allergy_declaration IS NULL OR has_allergy_statement),
    CHECK ((allergy_reviewed_at IS NOT NULL)
           = (has_allergy_statement AND status IN ('accepted', 'ready', 'collected', 'cancelled'))) -- REQ-074.6; BR-048
);

CREATE TABLE order_lines (
    id                         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_id                   bigint NOT NULL REFERENCES orders (id),
    review_line_id             bigint NOT NULL UNIQUE REFERENCES cart_review_lines (id),   -- the review line this is a copy of
    menu_item_id               bigint NOT NULL REFERENCES menu_items (id),
    item_name                  text NOT NULL,
    quantity                   integer NOT NULL CHECK (quantity BETWEEN 1 AND 20),
    base_price_cents           integer NOT NULL CHECK (base_price_cents > 0),
    unit_price_cents           integer NOT NULL CHECK (unit_price_cents >= base_price_cents),
    line_total_cents           integer NOT NULL,
    note                       text,
    note_is_allergy_statement  boolean NOT NULL,                                               -- no default: section 2, Defaults
    CHECK (char_length(item_name) BETWEEN 1 AND 80),                                       -- as menu_items.name
    CHECK (char_length(note) BETWEEN 1 AND 140),                                           -- BR-007, wherever a note is stored
    CHECK (note IS NOT NULL OR NOT note_is_allergy_statement),                             -- as cart_lines
    CHECK (line_total_cents = unit_price_cents * quantity)                                 -- BR-004
);

CREATE TABLE order_line_options (
    order_line_id           bigint NOT NULL REFERENCES order_lines (id),
    modifier_option_id      bigint NOT NULL REFERENCES modifier_options (id),
    group_name              text NOT NULL,
    option_name             text NOT NULL,
    price_adjustment_cents  integer NOT NULL CHECK (price_adjustment_cents >= 0),
    CHECK (char_length(group_name) BETWEEN 1 AND 60 AND char_length(option_name) BETWEEN 1 AND 60), -- as the menu's names
    PRIMARY KEY (order_line_id, modifier_option_id)
);
```

**The order as a fixed copy — a significant decision.**

- *The problem.* BR-032: an order's lines, prices, tax and total "never change afterwards, whatever happens to the menu". If an order line merely pointed at the menu item, raising Garlic Naan to $4.25 would silently reprice last week's orders.
- *How it works.* The order holds its own copy of every name and amount. The copy is made inside the confirming transaction by statements of the form `INSERT INTO order_lines (...) SELECT ... FROM cart_review_lines WHERE review_id = $1` — the database copies its own stored review; nothing passes through the request, the page or a model (ADR-0008, rule 5). Each order line names the review line it copies (`review_line_id`), which carries the options across and turns REQ-081.2's "orders that differ from what was confirmed" (I-1) into a column-by-column comparison of two rows.
- *The simpler alternative.* Let the order point at its review and have no lines of its own: three fewer tables, and I-1 could not fail at all. It is not proposed, for three reasons: ADR-0008's rule 5 is accepted as "a copy … written with its lines"; REQ-081.1 asks for a record of what was presented *and* an order checked against it; and separate tables let the dashboard read orders without touching cart-side data, and let unconfirmed reviews be cleared one day without touching orders. Taking it would need a new decision record.
- *Cost.* The same shape exists twice (review and order), and names are duplicated out of the menu on purpose. This is *denormalisation* — storing a fact in more than one place — and it is correct here because the copies are meant to stop following the original.
- *Outgrown when* editing a confirmed order is brought into scope (D-14): orders then need versions of their own (ADR-0008, "Revisit when").

**What "the confirmation record" is.** ADR-0008's rule 5 and REQ-081.1 ask for a record of the confirmation. It is the order's own mandatory columns — which review (`review_id`), through which interface, when (`submitted_at`) — plus the first history row. A separate one-row-per-order table would add nothing: an order without those columns cannot be stored, so REQ-081.2's "orders with no recorded confirmation" (I-4) cannot exist. From A3 the confirming chat message is linked as well (section 11).

**Fields that staff actions set.** Only three columns of an order ever change, each set once: `status`, `confirmed_pickup_at`, `allergy_reviewed_at`. The last `CHECK` makes REQ-074.6 a property of the table: a row that says "accepted, carries an allergy statement, no allergy review recorded" cannot be stored, by any code path. `has_allergy_statement` is a stored summary of the order's content (declaration, flagged notes, and from A3 attached statements); it can never go stale because the content never changes. The database ties it to the declaration (`CHECK (allergy_declaration IS NULL OR has_allergy_statement)`) but cannot tie it to flagged notes, which are other rows; so the column has no default (section 2), and the integrity check counts "orders whose `has_allergy_statement` is not exactly: a declaration, or a flagged note, or (A3) an attached statement" — expected 0. That count matters more than most: a `false` that should be `true` is an allergy order the dashboard does not flag (REQ-073).

*Enforced by the engine and verified by the integrity check, not by constraint:* that subtotal is the sum of the lines and `unit_price_cents` is base plus the options' adjustments (several rows); that the copied rows equal the review's; and that nothing ever updates the copied columns. On the last point, said plainly: PostgreSQL could refuse such updates through access rights, but in Stage A the application connects as a superuser (ADR-0004, arrangement item 5), whom access rights do not bind. Immutability therefore rests on the engine containing no statement that updates those columns, on tests, and on the integrity check. Two ways to make it a database guarantee exist — refusing triggers (section 5.2, DM-14) or a role with fewer rights (section 10.5, DM-15); neither is proposed for the first slice.

### 4.8 Order status history

```sql
CREATE TABLE order_status_events (
    restaurant_id        bigint NOT NULL,
    order_id             bigint NOT NULL,
    from_status          text,
    to_status            text NOT NULL,
    occurred_at          timestamptz NOT NULL,                                             -- engine clock; NFR-030.1
    actor                text NOT NULL,
    reason               text,
    preparation_minutes  integer,
    order_revision       bigint NOT NULL CHECK (order_revision >= 1),                      -- section 6.7: the counter value this change took
    PRIMARY KEY (order_id, to_status),                                                     -- BR-040: a status is entered, and recorded, once
    UNIQUE (restaurant_id, order_revision),                                                -- section 6.7: no change without a fresh revision
    UNIQUE (order_id, from_status),                                                        -- an order leaves a status once: accepted or rejected, never both
    FOREIGN KEY (restaurant_id, order_id) REFERENCES orders (restaurant_id, id),           -- ADR-0007
    FOREIGN KEY (order_id, from_status)
        REFERENCES order_status_events (order_id, to_status),                              -- it can only leave a status it entered
    CHECK (CASE to_status
             WHEN 'submitted' THEN from_status IS NULL
             WHEN 'accepted'  THEN from_status IS NOT DISTINCT FROM 'submitted'
             WHEN 'rejected'  THEN from_status IS NOT DISTINCT FROM 'submitted'
             WHEN 'ready'     THEN from_status IS NOT DISTINCT FROM 'accepted'
             WHEN 'cancelled' THEN from_status IS NOT DISTINCT FROM 'accepted'
             WHEN 'collected' THEN from_status IS NOT DISTINCT FROM 'ready'
             ELSE false END),                                                              -- requirements §2.2: the permitted changes, no others
    CHECK (actor = CASE WHEN to_status = 'submitted' THEN 'diner' ELSE 'staff' END),       -- NFR-030.1; BR-044: never the product
    CHECK (CASE to_status
             WHEN 'rejected'  THEN reason IS NOT NULL AND reason IN
                  ('too_busy', 'item_unavailable', 'cannot_meet_pickup_time',
                   'closing_soon', 'cannot_meet_allergy_request', 'other')                 -- BR-041
             WHEN 'cancelled' THEN reason IS NOT NULL AND reason IN
                  ('item_unavailable', 'cannot_meet_pickup_time',
                   'kitchen_problem', 'diner_asked_to_cancel', 'other')                    -- BR-046
             ELSE reason IS NULL END),
    CHECK (CASE WHEN to_status = 'accepted'
                THEN preparation_minutes IS NOT NULL AND preparation_minutes IN (10, 15, 20, 30, 45, 60) -- BR-026
                ELSE preparation_minutes IS NULL END)
);

ALTER TABLE orders ADD CONSTRAINT orders_status_has_history
    FOREIGN KEY (id, status) REFERENCES order_status_events (order_id, to_status)
    DEFERRABLE INITIALLY DEFERRED;                                                         -- NFR-030.1: no status without its record

-- Proposed (DM-13; section 5.2, layer 4; section 15, C-5). The one trigger in the schema: it refuses, and does nothing else.
CREATE FUNCTION refuse_illegal_order_status_change() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    IF NOT (CASE NEW.status                                    -- the same table as the history CHECK above, read old -> new
              WHEN 'accepted'  THEN OLD.status = 'submitted'
              WHEN 'rejected'  THEN OLD.status = 'submitted'
              WHEN 'ready'     THEN OLD.status = 'accepted'
              WHEN 'cancelled' THEN OLD.status = 'accepted'
              WHEN 'collected' THEN OLD.status = 'ready'
              ELSE false END) THEN
        RAISE EXCEPTION 'order %: status cannot change from % to %', OLD.id, OLD.status, NEW.status
              USING ERRCODE = 'check_violation', CONSTRAINT = 'orders_status_moves_forward';
    END IF;
    RETURN NEW;                                                -- the row, unchanged
END;
$$;

CREATE TRIGGER orders_status_moves_forward
    BEFORE UPDATE ON orders
    FOR EACH ROW
    WHEN (OLD.status IS DISTINCT FROM NEW.status)              -- BR-040; requirements §2.2: only the five permitted changes
    EXECUTE FUNCTION refuse_illegal_order_status_change();
```

The transition rule is written as a `CASE` so that it is null-safe (section 2): the obvious form — `(from_status = 'submitted' AND to_status IN (…)) OR …` — evaluates to *unknown* for a row with no `from_status` and a `to_status` of `'accepted'`, and an unknown `CHECK` passes. The history is append-only (BR-032: "only ever added to"). It has no surrogate identifier: `(order_id, to_status)` is its natural key, because an order enters each status at most once. Because the clock can be set backwards, the order of an order's history is the chain itself — each row names the status it left — not the timestamps. How these constraints work together is section 5.2.

## 5. State machines

### 5.1 Cart

```mermaid
stateDiagram-v2
    [*] --> Empty: first read by a browser (ADR-0009 rule 4)
    Empty --> Empty: declaration, contact or pickup details
    Empty --> Open: a line is added
    Open --> Open: any change
    Open --> Empty: last line removed
    Open --> Submitted: confirmation creates the order
    Submitted --> [*]
```

| Rule (requirements §2.1) | Enforced by |
|---|---|
| `Empty` / `Open` | Derived from the lines; not stored, so cannot be wrong |
| One unsubmitted cart per browser and restaurant | **Constraint:** `carts_one_open_per_holder` |
| A `Submitted` cart never produces a second order | **Constraint:** `UNIQUE (cart_id)` on `orders` |
| A `Submitted` cart never changes | **Engine:** every cart command locks the cart and refuses if `is_submitted`. **Test:** each cart command against a submitted cart writes nothing. No constraint — a `CHECK` cannot see the parent row |
| `is_submitted` is true exactly when an order exists for the cart | **Engine:** both written in the confirming transaction. **Integrity check:** carts submitted with no order, and orders whose cart is not submitted — expected 0 |
| An `Empty` cart, a cart with an unavailable line, or one with an unresolved allergy text is never submitted | **Engine:** such a review has blocking reasons and is refused (ADR-0008 rule 4). **Integrity check:** orders whose review has blocking reasons; orders whose cart has a row in `cart_unresolved_allergy_texts` (REQ-036.6) — expected 0. The second works at any time because a submitted cart is frozen |
| `is_submitted` never returns to false | **Engine:** no statement sets it false. **Test** |

### 5.2 Order

```mermaid
stateDiagram-v2
    [*] --> Submitted: the diner confirms
    Submitted --> Accepted: staff accept (preparation time; allergy review)
    Submitted --> Rejected: staff reject (reason)
    Accepted --> Ready: staff mark ready
    Accepted --> Cancelled: staff cancel (reason)
    Ready --> Collected: staff mark collected
    Rejected --> [*]
    Cancelled --> [*]
    Collected --> [*]
```

**How the database refuses an illegal change — a significant decision.** Four layers, each catching what the one before cannot. The first three are constraints and one engine statement; the fourth is proposed in this revision and needs the owner (DM-13).

1. **A conditional update in the engine decides.** A staff action is one statement that names the status it expects to leave (ADR-0008, rule 7): `UPDATE orders SET status = 'accepted', … WHERE id = $1 AND status = 'submitted'`. If the order has moved on, the statement matches nothing and changes nothing. This is what makes a double press and two racing tabs safe (section 6.5).
2. **Constraints on the history make an illegal history impossible to store.** Taken together: the `CHECK` admits only the six permitted pairs; the primary key lets an order enter a status once; `UNIQUE (order_id, from_status)` lets it leave a status once; and the self-reference means the status being left must be one this order actually entered. So the rows for one order can only ever form a legal path — `submitted → accepted → ready → collected`, or a shorter one ending in `rejected` or `cancelled`. `submitted → ready` is refused by the `CHECK`; a second `accepted` by the primary key; `accepted` followed by `rejected` by the `CHECK`; both `accepted` and `rejected` from `submitted` by the unique rule.
3. **A deferred reference ties the order's status to its history.** `orders_status_has_history` says: the order's current status must have a history row. *Deferred* means it is checked at commit, not statement by statement — necessary because an order and its first history row are created together. A transaction that changes a status and forgets the history row cannot commit.

4. **A refusing trigger closes the one gap the first three leave** (proposed, DM-13). The gap, said plainly: an update that set an order's status *back* to one it had already been through — `ready` to `accepted` — satisfies layers 2 and 3, because that history row exists; and a `CHECK` can only look at a row as it will be, never at what it was. A *trigger* is a small procedure the database runs by itself when a row changes; it is handed both the old row and the new one. `orders_status_moves_forward` (section 4.8) runs before any update that changes `status`, compares old and new against the same five pairs as the history's `CHECK`, and raises an error for anything else. It writes nothing, reads no other table and takes no lock.

With layer 4, the status of an order can only ever move along a permitted arrow, whoever issues the statement — the engine, a future second program, or a person at a SQL prompt. Without it, "no going back" rests on layer 1 (every status update in the engine is one of five forward moves) and is *detected*, not prevented, by the integrity check ("orders whose status is not the end of their history chain", expected 0 — a count that stays in the check either way).

**Can the database prevent a backward change, and what is the simplest reliable way? The options compared.**

| Option | How it would work | Reliability | Reviewability | Complexity | Test burden |
|---|---|---|---|---|---|
| **A. The engine only** (the first draft) | Five conditional updates, each forward. The integrity check detects a status that is not the end of its chain | Holds while every statement that ever touches `status` is one of the five. A sixth, written later by a person or an AI implementer, is not stopped — it is found afterwards, at the next check | Good: five statements in one module | None added | A test per action, plus the check |
| **B. A refusing trigger on `orders`** (proposed) | Section 4.8: about fifteen lines, one `CASE` | The database refuses every illegal change from any writer. Can be switched off only by a deliberate superuser act (`ALTER TABLE … DISABLE TRIGGER`, or a session setting that also switches off every foreign key), which no engine statement does | The function's text is in this document and in the committed `db/schema.sql`; it is the same table as the `CHECK` beside it. The cost: it is procedural code that runs unseen from the engine's SQL, in a second language (PL/pgSQL) | One function, one trigger. A second statement of the status table to keep in step with the history `CHECK` — both in one migration file | Small and mechanical: all 30 changes from one status to a different one, tried by direct SQL (CT-29) — 5 accepted, 25 refused |
| **C. No `status` column: derive the status from the history** | The current status is the history row nothing follows. A staff action becomes one `INSERT` of a history row; "back" has no meaning because nothing is updated | The strongest: the wrong state cannot be written at all | Good once understood; but every read of a status becomes a "latest row" lookup — the queue, tracking, the allergy and pickup-time `CHECK`s (which would have to move onto history rows) | Large: reshapes `orders`, the queue read and two `CHECK`s; replaces ADR-0008's rule 7 ("a staff action states the status it expects to leave", illustrated in ADR-0005 as a conditional `UPDATE`) with a different mechanism — a superseding decision record | Every integrity test re-proved |
| **D. A rank column with a `CHECK`** | Number the statuses 1…; require the rank to rise | Does not work: a `CHECK` sees one version of the row. It cannot compare the new rank with the old one | — | — | — |
| **E. Tie `orders.status` to "the latest history row" by a composite key or exclusion constraint** | A flag `is_latest` on history rows, unique per order, and the order's reference pointing at the flagged row | Works only if each staff action also *updates* the previous history row to clear its flag — so the history stops being append-only (against BR-032's "only ever added to") | Poor: the rule is spread over a flag, a partial unique index and a three-column reference | More than B, and it weakens another rule | More than B |
| **F. Take away the right to update** | `REVOKE UPDATE` on `orders`, or on the `status` column | Cannot tell forward from back: it forbids both or neither. And in Stage A the application connects as a superuser, whom rights do not bind (section 10.5) | — | — | — |

**Recommendation: B.** It is the smallest thing that makes the database itself refuse the change. A is simpler by fifteen lines and leaves the rule to convention; C is more elegant and is a redesign of an accepted mechanism for a gap that fifteen lines close. Database-level and application-level enforcement are not rivals here: the conditional update (layer 1) stays, because it is what turns a double press into "already accepted" instead of an error; the trigger is the backstop that holds when some later code path is wrong — the same division as "one order per cart", where the lock gives the good answer and the unique constraint guarantees it (section 6.9).

**What it costs, and the decision record it touches.** ADR-0005 chose native SQL so that "integrity-critical statements [are] in plain view", and its rule 1 says "SQL exists only in the ordering engine's data-access modules". A trigger is code in the database that no engine statement shows. Section 15 (C-5) sets out why this is a refinement and not a reversal — the engine's own statement is unchanged and still in view; the trigger is a constraint that `CHECK` syntax cannot express, written in the specification, copied by a migration and visible in the schema dump — and proposes the wording of an amendment, with three limits that keep triggers from spreading: **a trigger in this schema may only refuse; it never writes, never reads another table and never takes a lock; and its full text is in this document.** If the owner prefers not to touch ADR-0005, option A stands as the first draft had it and nothing else in this document changes.

*Not verified, and covered by a test:* that when two staff actions race, the loser's update — whose condition no longer matches once the winner commits — is skipped *before* the trigger is consulted, so the loser is told "already accepted" and never sees the trigger's error. That is how PostgreSQL's re-check after a lock wait is understood to work. *Tests:* CT-27 and CT-28 (section 6.12) run with the trigger in place.

| Rule (requirements §2.2; BR-040) | Constraint | Conditional update | Test / check |
|---|---|---|---|
| Six statuses, no others | `CHECK` on `status` | — | — |
| Only the permitted changes; no skipping | History `CHECK` | The `WHERE status = …` | EVAL-030 |
| No re-entering; an action pressed twice records once | History primary key | Second press matches nothing | EVAL-030: two accepts, accept racing reject |
| No going back | The refusing trigger (layer 4, proposed — DM-13). Without it: none | Only forward moves exist | CT-29: all 30 changes by direct SQL; the integrity check |
| Reject only from `submitted`, cancel only from `accepted` (REQ-068.3, REQ-071.4) | History `CHECK` | The `WHERE` | Tests |
| A reason for every rejection and cancellation, from the right list (BR-041, BR-046) | History `CHECK` | — | — |
| A preparation time on every acceptance (BR-026; REQ-067.2) | History `CHECK` | — | — |
| No "confirmed" time before acceptance (REQ-031.3) | `orders` `CHECK` | — | — |
| No acceptance of an allergy order without the review (REQ-074.6) | `orders` `CHECK` | `AND (NOT has_allergy_statement OR $reviewed)` | EVAL-034 |
| The product never changes a status (BR-044) | `actor` `CHECK` | — | Test: no timer or read changes an order |
| Status has its history row (NFR-030.1) | Deferred reference | — | Test: a status update without a history row fails at commit |
| Overdue is not a status (REQ-072.3) | Not stored at all: derived from `submitted_at` and the clock | — | — |

**The same tool could also fix an order's copied columns — offered, not proposed (DM-14).** BR-032 says an order's lines, prices, tax and total "never change afterwards". Two more refusing triggers, sharing one three-line function, would make that a database rule: one refusing any `UPDATE` that names a copied column of `orders`, one refusing every `UPDATE` of `order_lines`, `order_line_options` and `order_status_events`. They are not proposed for the first slice: an altered copy is already *detected* — the integrity check compares every order with its review, column by column (I-1) — and the owner asked for this revision to remove what is not needed. They become worth their few lines if that check ever reports a difference, or together with the restricted database role of section 10.5, which can do the same job by access rights.

## 6. Transactions, concurrency and order integrity

ADR-0008 decides the mechanism; this section fixes it in terms of rows, locks and statements.

### 6.1 The four ideas

- A **transaction** saves a group of changes entirely or not at all. One engine command is one transaction (ADR-0005, rule 3).
- **Read Committed** is PostgreSQL's default *isolation level* (how much one transaction sees of others in flight). Each *statement* sees everything committed before that statement began — so two statements in one transaction can see different states of a table another transaction is changing. Nothing sets another level (ADR-0008, rule 1).
- A **row lock** makes other transactions that want to change or lock the same row wait. PostgreSQL has four strengths; three are used here, deliberately:

  | Statement | Lock | Used for | Waits for / makes wait |
  |---|---|---|---|
  | `SELECT … FOR UPDATE` | Strongest | The **cart lock** | Every other locker of that cart |
  | `SELECT … FOR SHARE` | Shared | The **shared menu lock**, by cart commands, on the `restaurants` row | Compatible with other `FOR SHARE`; conflicts with the exclusive menu lock |
  | `SELECT … FOR NO KEY UPDATE` | Exclusive, but does not block foreign-key checks | The **exclusive menu lock**, by menu and settings commands, on the `restaurants` row | Conflicts with `FOR SHARE` and with itself |

  A plain read takes no lock and is never blocked by any of these: "Row-level locks do not affect data querying; they block only writers and lockers to the same row."
- A **deadlock** is two transactions each waiting for a lock the other holds. PostgreSQL detects one and cancels a transaction. The design's aim is that none forms between engine commands; section 6.11 says exactly what is claimed about that, on what assumptions, and what happens if one occurs anyway.

*A refinement of ADR-0008's rule 9, stated openly.* The rule says menu commands take the menu lock "exclusively". PostgreSQL offers two exclusive row locks. `FOR NO KEY UPDATE` is used because it excludes exactly what the rule needs excluded — cart commands holding the shared lock, and other menu commands — without also making unrelated inserts wait: starting a cart or recording a staff action inserts a row that refers to the restaurant, and such a reference check is blocked only by the stronger `FOR UPDATE`. (That reference checks take the weakest lock, `FOR KEY SHARE`, was not verified in the first draft and now is: PostgreSQL's 9.3 release notes — "foreign key checks use the new KEY SHARE lock mode, which does not conflict with NO KEY UPDATE" — section 14.)

### 6.2 The lock-ordering rule

Every command takes its locks in this order and never in another:

| Level | Lock | Taken by |
|---|---|---|
| 0 | Table locks on `carts` and `orders` | Only the reset and the participant-deletion command (section 6.8) |
| 1 | One cart's row, `FOR UPDATE` | Every command that changes, reviews or confirms a cart |
| 2 | The restaurant's row — `FOR SHARE` by cart commands; `FOR NO KEY UPDATE` by menu and settings commands | As named |
| 3 | The restaurant's row in `order_counters` (taken by an ordinary `UPDATE`) | The confirm command, on the path that creates an order; a staff action, after its conditional update changed a row; the reset and participant deletion. Always the **last** lock a transaction takes (L-7) |

With these rules, which each need a test:

- **L-1. The cart lock is a statement of its own, on the cart's row alone, and is the first statement that reads anything mutable** — `SELECT … FROM carts WHERE id = $1 FOR UPDATE`, selecting by primary key only, joined to nothing (ADR-0008, follow-up caution). Everything else about the cart is read by later statements, which under Read Committed see whatever the transaction it waited for has committed. One read may precede it: the confirm command looks up which cart a review belongs to. That is safe because a review's `cart_id` never changes.
- **L-2. No command locks two carts.** (ADR-0008, rule 2.)
- **L-3. A menu or settings command takes the exclusive menu lock as its first statement, and never locks or writes a cart, a review or an order.** (ADR-0008, rule 9.)
- **L-4. Nothing but a menu or settings command ever updates the `restaurants` row.** This is why the order-number counter and every other counter live elsewhere. If a confirm command updated the restaurant's row while holding the shared lock on it, two confirmations would each hold the shared lock and each wait for the other to release it — a deadlock on the busiest path.
- **L-5. A staff action locks one order's row, then — only if it changed that row — the counter row, and nothing else**; its conditional update names the order's row and expected status directly — no subquery, no join (ADR-0008, follow-up caution). Facts about the order that never change (`has_allergy_statement`, `requested_pickup_at`) may be read beforehand and passed as values; the one fact that changes (`status`) is tested only inside the statement that changes it.
- **L-6. No transaction waits for a person or a network call.** The AI provider is never called inside an engine command (ADR-0002), so a lock is held for milliseconds.
- **L-7. The counter row is the last lock.** After its `UPDATE order_counters` a transaction takes no lock that another transaction could hold: it only inserts new rows and updates rows it locked earlier (the confirm command's `UPDATE carts SET is_submitted` is of the cart it locked at step 2). A transaction waiting for the counter can therefore only be waiting for one that needs nothing more.

**What the order is for.** A cart command holds a cart (level 1) and waits at most for the restaurant (2) or the counter (3). A menu command holds the restaurant and waits for no cart, by L-3. A staff action holds one order and waits at most for the counter. A transaction holding the counter waits for nothing further (L-7). Nobody holds a later lock while waiting for an earlier one. The reset is the one command that touches both carts and the menu; section 6.8 says how it stays inside the rule.

The first draft concluded here that "no deadlock can form". That was more than this table can support: it lists only the locks the engine *asks* for, and PostgreSQL takes others by itself — one on a table for every statement, one on a referenced row for every foreign-key check, a wait for every clash on a unique key. Section 6.10 lists all of them, command by command; section 6.11 then states the claim that can be justified.

### 6.3 Every writing command

Every transaction is Read Committed. "Clock" means the engine reads its clock once, after its locks are held, so that time spent waiting for a lock does not backdate the command (`ASSUMPTION` DM-3).

| Command | Transaction: locks in order, then work | What a concurrent command sees |
|---|---|---|
| **Start a cart** (a browser's first read) | No explicit lock. `INSERT INTO carts … ON CONFLICT (restaurant_id, holder_key) WHERE NOT is_submitted DO NOTHING`, then read the open cart. **If that read finds no open cart, the pair is repeated** (in practice once): the cart that blocked the insert was submitted by a confirmation that committed between the two statements | Two tabs at once: the second insert waits for the first to commit, then does nothing; both read the same cart (ADR-0009, rule 4). If the first is rolled back instead, the second inserts |
| **Add, change or remove a line; empty the cart; set pickup choice, contact details, allergy declaration; record or resolve an over-limit text** | Cart lock → refuse if submitted → shared menu lock → clock → read lines and menu → validate (BR-002…BR-008) → write → `change_count + 1` → commit | Another change to the same cart waits at the cart lock, then applies its intention to the cart as it now stands: different lines both survive; the later change to one line wins (REQ-016.2, .3). Readers see the old cart until commit, then the new one |
| **Build a review** | Cart lock → refuse if the cart is submitted, writing nothing (section 5.1) → shared menu lock → clock → read cart, menu, settings → price and check → if the latest review has the cart's current `change_count` and equals the rebuilt one, return it; else insert a new review → commit. Does not advance `change_count` | Two tabs reviewing at once take turns and receive the same review (ADR-0008, rule 3) |
| **Confirm** | Section 6.4 | — |
| **Accept, reject, mark ready, mark collected, cancel** | One conditional `UPDATE orders … WHERE id = $1 AND status = $expected` → if it changed a row: advance the restaurant's `order_revision` (`UPDATE order_counters … RETURNING order_revision`), then insert the history row carrying that value → commit. If it changed nothing, read the order and report it as it stands (BR-040); the counter is not touched | A second action on the same order waits for the first to commit, then re-checks its condition against the new row and matches nothing. An action on a *different* order of the same restaurant waits for a moment at the counter row (section 6.7) |
| **Menu and settings commands** (price, availability, tax rate, preparation duration, cutoff, opening periods; load) | Exclusive menu lock → `menu_revision + 1` → `menu_revisions` row → the change → version rows → commit | Waits for cart commands in flight. Cart commands that arrive while it holds the lock wait at their shared lock, then see the new menu. Readers see the old menu until commit. Open carts are not rewritten; they are re-priced when next read (ADR-0008, rule 9) |
| **Set the clock** | Update the one row of `product_settings`. No other lock | A command reads the clock once, so it sees the old time or the new, never a mixture |
| **Reset; delete a participant's records** | Section 6.8 | — |

*Reads* — the menu, a cart, an order, the queue, the change stamp — take no lock and write nothing.

### 6.4 Confirm, statement by statement

```sql
BEGIN;                                                        -- Read Committed
SELECT cart_id FROM cart_reviews WHERE id = $review;          -- 1  which cart? (never changes)
SELECT restaurant_id, holder_key, is_submitted, change_count
  FROM carts WHERE id = $cart FOR UPDATE;                     -- 2  THE CART LOCK (L-1)
--    not this holder's cart          -> "not found"; nothing written (ADR-0009 rule 6)
--    is_submitted                    -> read the order of this cart, reply with it; nothing written
SELECT menu_revision, tax_rate_percent, default_preparation_minutes, ordering_cutoff_minutes, time_zone
  FROM restaurants WHERE id = $restaurant FOR SHARE;          -- 3  THE SHARED MENU LOCK
SELECT clock_timestamp() + clock_offset FROM product_settings; -- 4  the clock, once
--  5  read the cart's lines, options and unresolved texts; the menu rows they name; the opening
--     periods; the cart's latest review. The engine rebuilds the review and compares.
--  6a NOT (the named review is the latest AND its cart_change_count = the cart's change_count
--          AND the rebuilt review equals it AND it has no blocking reasons):
--        insert the rebuilt review if it is new;  COMMIT;  reply "not created — here is what changed"
--  6b otherwise:
UPDATE order_counters SET last_order_number = last_order_number + 1,
                          order_revision    = order_revision + 1
 WHERE restaurant_id = $restaurant
RETURNING last_order_number, order_revision;                             -- 7  the number (6.6) and the revision (6.7): THE LAST LOCK (L-7)
INSERT INTO orders (…)      SELECT … FROM cart_reviews             WHERE id = $review;   -- 8  the copy
INSERT INTO order_lines (…) SELECT … FROM cart_review_lines        WHERE review_id = $review;
INSERT INTO order_line_options (…) SELECT … FROM cart_review_line_options …;
INSERT INTO order_status_events (…) VALUES (…, NULL, 'submitted', $clock, 'diner', $order_revision); -- 9
UPDATE carts SET is_submitted = true WHERE id = $cart;                                   -- 10
COMMIT;                                                       -- everything above, or none of it
```

Three details the outline hides:

- **The comparison treats the "as soon as possible" estimate as not a difference** (BR-025); the order's `estimated_pickup_at` is the clock of step 4 plus the default preparation duration, the one stated exception to "copy" (ADR-0008, rule 5).
- **"Nothing differs" includes the cart's change count.** If the cart went 2 → 3 → 2 Garlic Naan, the rebuilt content equals the stored review but the count does not. A *new* review row is stored carrying the new count; otherwise the latest review would carry the old count for ever and the diner could never confirm.
- **Step 7 runs only on the creating path.** The "not created" path commits (it stores a review), so taking a number earlier would waste one.

### 6.5 The cases, walked with RO-1

Priya's cart 81 holds RO-1; review 300 shows $28.80 + $2.38 = $31.18, recorded at cart change count 7 and built while `menu_revision` was 4.

| Case | What happens, in terms of the statements above | Result |
|---|---|---|
| **Double-click on Confirm** | Two transactions name review 300. Both run step 1. One takes the cart lock at step 2; the other waits there. The first creates order 1042 and commits. The second's step 2 now returns cart 81 with `is_submitted = true` — the lock statement returns the row as committed — so it reads order 1042 and replies with it | One order; both replies name it (REQ-025.1) |
| **Reply lost, browser retries** | Same as the second press, seconds later: step 2 finds the cart submitted. Had the product stopped *before* `COMMIT`, nothing at all was saved — no order, no number used, cart still open — and the retry creates the order | Never neither, never two (NFR-012.2; REQ-025.2) |
| **Garlic Naan becomes $4.25 after the review** | The founder's command took the exclusive lock, made revision 5 and committed before the confirmation's step 3. Step 5 reads 425; the rebuilt review totals $29.40 + $2.43 = $31.83, not $31.18. Path 6a: review 301 is stored and returned with what changed. A confirmation of review 301 creates the order at $31.83 with `menu_revision = 5` | REQ-024.1 |
| **The mixed-snapshot case** | Review 300 showed naan 395 and lassi 495. The lassi went to 545 (revision 5). Now one founder command sets naan 425 and lassi back to 495 (revision 6) while Priya confirms. *Without the menu lock*, the confirmation could read the naan's price just before that command committed (395) and the lassi's just after (495): every price equals the review, and an order is created at $31.18 — a total that matched the menu at no moment (against BR-010). *With it*, either the confirmation holds the shared lock first, and the founder's command waits until the order (naan 395, lassi 545 → differs → no order) is decided; or the founder's command holds the lock first, and the confirmation waits at step 3, then reads naan 425 and lassi 495 together → differs → no order | No order matching no menu (REQ-024.1; BR-010) |
| **Cart changed and changed back (2 → 3 → 2)** | The other tab's two changes each ran under the cart lock and advanced the count 7 → 8 → 9. The confirmation's step 2 returns count 9; review 300 says 7. Path 6a, although every line and amount is equal; review 301 is stored with count 9 | No order; the review is shown again (REQ-024.4; REQ-051) |
| **Website and chat change the cart together** | The chat adds a Samosa while the cart view sets Garlic Naan to 3. Both commands reach step-2-style cart locks; one waits. Each applies its intention to the cart as it then stands | Both changes survive; count advances twice (REQ-016.3) |
| **Website confirms while the chat adds a Samosa** | Whichever takes the cart lock first. Chat first: count is 8, not 7 → no order, new review with four lines. Confirm first: order 1042 is created; the chat's command then finds `is_submitted` and is refused | Never an order she did not see (REQ-024.4) |
| **Two dashboard tabs accept, with 20 and with 30 minutes** | Both run `UPDATE orders SET status = 'accepted', confirmed_pickup_at = … WHERE id = $1 AND status = 'submitted'`. One locks the row and changes it; the other waits. When the first commits, PostgreSQL re-evaluates the second's `WHERE` against the new row: status is `accepted`, no match, nothing changed. It reads the order and reports "already accepted for 6:25 pm" | One acceptance, one time, one history row (REQ-067.4) |
| **Accept races reject** | The same, with different target statuses. The loser matches nothing. Even if the engine were wrong, the history table would refuse a second row leaving `submitted` | One outcome (BR-040) |
| **A confirmation races a menu command** | The mixed-snapshot case in general: the two cannot overlap between step 3 and commit. The order's `menu_revision` is therefore one definite revision, and section 4.4's check has a single state to verify against | REQ-081.2 is well defined |

### 6.6 Order numbers

**The problem.** BR-031: unique, at most six characters, shown to diner and staff. The accepted reading: unique *within its restaurant* (ADR-0007, Acceptance), so each restaurant has its own run.

**How it works.** `order_counters` holds one row per restaurant, with two counters: `last_order_number`, described here, and `order_revision`, described in section 6.7. Step 7 of the confirmation adds one to the number and takes the result, inside the confirming transaction. The update locks that row until commit, so two confirmations for one restaurant take numbers one after the other; if the transaction fails, the addition is undone with everything else.

**Gaps.** None from failures: a number is used only by an order that committed. Numbers follow the order in which confirmations commit. A gap appears only where the founder later deletes an order (NFR-022.4); numbers are never handed out twice. Whether numbers restart after a reset, and where they start, are DM-1 and DM-2.

**Uniqueness** is guaranteed by `UNIQUE (restaurant_id, order_number)`, not by the counter: if any path produced a duplicate, the insert would fail and the transaction with it.

**The simpler alternative** is a PostgreSQL *sequence* (the mechanism behind identity columns). It never makes transactions wait, but "the value obtained by `nextval` is not reclaimed for re-use if the calling transaction later aborts", so it leaves gaps; and one sequence would give all restaurants a single shared run, where a run for each needs a sequence created per restaurant — schema change as data. The counter row costs a moment's wait between two simultaneous confirmations at one restaurant, which is nothing at thirty orders an hour (NFR-006). *Outgrown when* one restaurant confirms many orders a second — far beyond any stage planned — or at order 999,999, where BR-031's six characters run out and the confirm command fails by constraint rather than issue a seventh digit.

### 6.7 The change stamp (ADR-0010)

**The problem.** Each open tab asks once a second, "has anything I show changed?" The answer must be cheap, must come from committed data, and must never miss a change.

**What the first draft did, and why it was wrong.** It kept no stored value: the dashboard's stamp was the restaurant's `menu_revision` plus a *count* of its history rows. A count goes down when rows are deleted. If the founder deletes a participant's order (one history row removed) and a new order is confirmed (one row added) between two ticks, the count is where it was, the stamp does not move, and an open dashboard never shows the new order (open-questions Q-026, the main session's review finding). Counting is the wrong tool wherever rows can be deleted.

**What the stamp must guarantee.** Four properties, each of which a design can be tested against:

1. Every committed order creation, status change, order deletion and reset changes it.
2. It never returns to a value it had before — so "different from what I last saw" always means "something happened".
3. Both hold whatever order transactions commit in.
4. Reading it is cheap: once a second for every open tab.

**How it works — a significant decision.** `order_counters` holds, beside the order number, a second counter per restaurant: `order_revision`. *Every* transaction that creates, changes or deletes an order adds one to it, inside that same transaction, by an ordinary `UPDATE` of the counter row:

| Transaction | Where it advances `order_revision` |
|---|---|
| Confirm, on the creating path | Step 7 of section 6.4 — the same statement that takes the order number |
| Accept, reject, mark ready, mark collected, cancel | Between the conditional update and the history row; only when the update changed a row |
| Delete a participant's records | Once, for the restaurant, after the deletions (section 6.8) |
| Reset | Once for each restaurant, after the deletions |

The stamp is then read with one primary-key lookup per ingredient:

| Tab | Ingredients |
|---|---|
| Dashboard | The restaurant's `menu_revision`; the restaurant's `order_revision` |
| Diner | The restaurant's `menu_revision`; the open cart's `id` and `change_count`; the restaurant's `order_revision` |

The engine joins the values into one opaque string; its format is `docs/api.md`'s.

**Why each property holds.**

- *Transactional.* The addition is part of the transaction: if the transaction fails, the addition is undone with it; until it commits, no reader sees it (Read Committed). The stamp therefore changes exactly when the change becomes visible — never before (which is ADR-0008's rule 8), never without.
- *Commit order is counter order.* An `UPDATE` locks the counter row until the transaction ends, so a second order-writing transaction at the same restaurant waits for the first to commit and then adds to the committed value. Two transactions can never hold the values 10 and 11 at once and commit 11 first. This is what a sequence cannot give (below).
- *Only rises.* No statement subtracts. A deletion *adds* one. The reset keeps the counter row and its values (section 6.8), so a stamp cannot repeat across a reset either.
- *Cheap.* Two single-row reads by primary key for a dashboard, three for a diner tab — the same cost at order 10 and at order 100,000.

**A structural guard for creations and status changes.** Each history row carries the `order_revision` it took, `NOT NULL`, and `UNIQUE (restaurant_id, order_revision)`. Follow the chain: an order cannot commit a status without a history row (the deferred reference of section 4.8); a history row cannot be stored without a revision no other row has used; and the only source of such a value is the counter. A code path that changed a status and "forgot" the counter would have nothing to put in the column. The integrity check adds one count — history rows whose `order_revision` is greater than their restaurant's counter — expected 0. The column also gives the status changes of a restaurant an order that does not depend on the settable clock (section 2, Time, rule 2).

**What is not structurally forced, said plainly.** A deletion leaves no row behind to carry a revision, so nothing in the schema *makes* the two founder commands advance the counter; that rests on those two commands and on a test for each (CT-22, section 6.12). The stronger alternative is a database trigger that advances the counter whenever a history row is inserted or deleted. It would make forgetting impossible for every writer, including a person at a SQL prompt. It is not proposed: it would be a *hidden write that takes a lock* — the counter row would be locked at a moment no statement in the engine names, which is exactly what the lock-ordering rule needs to see (section 6.2) — and it is a different kind of thing from the one refusing trigger proposed in section 5.2, which writes nothing and locks nothing. Logged as DM-16 for the owner.

**The alternatives considered.**

| Alternative | Does it meet the four properties? | Why not chosen |
|---|---|---|
| The first draft: count the history rows | Fails 1 and 2 on deletion | The defect above |
| Count the rows **and** a counter that only deletions advance | Yes | Still reads every history row on every tick of every tab, a cost that grows with history; and it needs the counter row anyway. Two mechanisms where one does |
| Advance `menu_revision` when orders are deleted (the fix suggested in Q-026) | Repairs the reported case | The stamp would still be a count; and `menu_revision` would then mean "the menu changed *or* an order was deleted", which muddies the witness of section 4.4 — revisions at which no price changed — and makes an order deletion take the exclusive menu lock for no menu reason |
| A PostgreSQL sequence, its current value read as the stamp | Fails 1 | A sequence is deliberately *not* transactional: its value moves at once, before the transaction commits, and stays moved if the transaction fails. A tick could show the new value while the order is still invisible; the page re-reads, sees nothing new, and remembers the new stamp — and when the order then commits, nothing moves again. The order is missed |
| A sequence value stored on each history row; the stamp is the greatest stored value | Fails 3 | Values are handed out before commit. If action A takes 10 and is slow, and B takes 11 and commits first, the stamp is 11 before and after A commits — the dashboard never learns of A. (This is the "newest identifier" trap, and the reason the first draft counted instead) |
| PostgreSQL's `NOTIFY` | — | ADR-0010's next step, not this one |
| **The counter row (chosen)** | Yes | — |

**What it costs — the locking, honestly.** One more row lock, level 3 of section 6.2, held from the `UPDATE` to the commit — a few statements, some milliseconds. Its effect: confirmations and staff actions at one restaurant now take turns at that row. In the first draft a staff action locked only its own order and never waited for an action on a different order; now it waits for at most the one order-writing transaction in flight. At NFR-006's load — thirty orders an hour, so about one order-writing transaction every twenty to thirty seconds (ESTIMATE) — two rarely meet, and when they do the wait is milliseconds. Confirmations already took turns here for the order number, so for them nothing changes. It adds no way for two transactions to wait on each other: the counter is always the last lock (L-7; section 6.11). *Outgrown when* one restaurant writes orders many times a second, or a lock on this row is measured to be held long: move the stamp to `NOTIFY` (ADR-0010) and keep the counter for numbers only.

**The diner's stamp is deliberately coarse.** It moves when *any* order at the restaurant is created or changes, not only this diner's. The cost is an unnecessary re-read of one small cart-and-order view per open diner tab each time some order changes — at Stage A's load, once or twice a minute per tab (ESTIMATE). It is never a missed change. *The precise alternative* is a counter per cart that each staff action on that cart's order advances. It would have a staff action lock a cart row after an order row — the reverse of the order ADR-0008's rule 2 fixes ("none locks an order before a cart") — to save a re-read that costs a millisecond. *Outgrown when* hundreds of diner tabs are open at once.

Two rules for the implementer, each of which looks optional and is not:

- **The counter, never a count and never "the newest identifier".** Both of those fail, for the reasons in the table above.
- **An ordinary read computes its stamp before it reads its data.** Under Read Committed the two statements may see different moments. Stamp first: the data is at least as new as the stamp, and the worst case is one unnecessary re-read. Data first: the page could hold old data with a new stamp and stay wrong until something else changed.

**The stamp is per restaurant.** A change at the second restaurant never moves the first one's stamp (scoping test 1, section 8).

### 6.8 Reset and participant deletion

These two founder commands (NFR-022.1, NFR-022.4) are the only ones that delete, and the reset is the only command that touches carts *and* the menu — outside ADR-0008's command table and, read literally, against its rule that a menu command never writes a cart (section 13, finding F-2). They stay inside the lock order by taking a stronger lock first:

1. `LOCK TABLE carts, orders IN EXCLUSIVE MODE` — the first statement. It waits for every cart command and staff action in flight to finish and holds new ones at their own first statement, before they hold anything. Plain reads continue.
2. Then, for the reset: the exclusive menu lock on each restaurant in the database, in identifier order.
3. Delete, child before parent: order options, order lines, history, orders; review options, review lines, reviews; cart options and lines, unresolved texts, carts; (reset only) the menu, the opening periods and the change history. The deferred reference of section 4.8 lets history and orders go in one transaction.
4. Reset only: each restaurant's row is kept — its identifier, its `code` and its `order_counters` row with both counters as they stand (DM-1) — and its settings and menu are written again from its reference data by the loader (section 9.4), at the next `menu_revision`, which is never set back.
5. **Advance `order_revision`** — the last lock on ordering data, as for every other order-writing transaction (L-7): once for the participant's restaurant; in the reset, once for each restaurant, in identifier order. Order numbers are not touched. Reset only, after that: `clock_offset` is set to zero (`ASSUMPTION` DM-12). This is what makes an open dashboard notice a deletion, and what keeps a deletion followed at once by a new order from leaving the stamp where it was (section 6.7).
6. Commit: all of it, or none.

Each table is emptied by **one `DELETE` statement**, not row by row: the history's reference to itself (a row names the status it left) is checked at the end of each statement, so deleting an order's history rows one at a time in the wrong order would be refused, while one statement that removes them together is not. `DELETE` is used and never `TRUNCATE`: `TRUNCATE` takes the strongest table lock, which would make every open page's reads wait.

Neither command removes the database's storage (ADR-0004, disadvantage 4).

### 6.9 Who guarantees what

| Guarantee | By the database itself | By the engine | Still to be proven by EVAL-030's tests |
|---|---|---|---|
| One order per cart (REQ-025) | `UNIQUE (cart_id)` — holds even if a code path forgets the lock | The lock turns a duplicate into "here is your order" instead of an error | Simultaneous confirmations; the constraint alone refusing a direct second insert |
| No order without a review of that cart (REQ-026; I-4) | `NOT NULL` and the reference `(cart_id, review_id)` | Only the confirm command inserts into `orders` | "Nothing but confirm can create an order" |
| The order equals the review (REQ-024.5; I-1) | The arithmetic `CHECK`s only | The copy is `INSERT … SELECT` from the stored review | The integrity check's comparison; every REQ-024 case |
| The review was still true (REQ-024.1–.7) | — | Change count, rebuild and comparison under both locks | Each REQ-024 change made between review and confirmation; 2 → 3 → 2 |
| Prices are the menu's at confirmation (BR-010; I-2) | — | The shared and exclusive menu locks | The two-price case forced in both orders; the witness check of section 4.4 |
| One open cart per browser (ADR-0009) | The partial unique index | `ON CONFLICT DO NOTHING` | Two tabs starting at once |
| All or nothing on interruption (NFR-012) | Transactions; a commit is durable under PostgreSQL's default settings, which the development server keeps | One command, one transaction | A stop before commit; a lost reply after it |
| One status change per action (BR-040) | The history's keys | The conditional update | Two accepts; accept racing reject |
| Legal statuses only, forward only | Section 5.2, layers 2 and 3; layer 4 (the refusing trigger) if DM-13 is accepted | Layer 1 | CT-29; without layer 4, "no going back" rests on the engine and the integrity check |
| No acceptance without the allergy review (REQ-074.6) | `orders` `CHECK` | The condition in the update | EVAL-034 |
| Unique order number per restaurant (BR-031) | `UNIQUE (restaurant_id, order_number)` | The counter row | Simultaneous confirmations at one restaurant, and at two |
| An open dashboard cannot miss an order's creation, status change or deletion (ADR-0010 rule 2) | The counter row's lock orders commits; `NOT NULL` and `UNIQUE (restaurant_id, order_revision)` on the history make a creation or status change without a fresh revision unstorable | Advancing the counter in the two founder deletions; reading the stamp before the data | CT-22, CT-23 (section 6.12): deletion and creation between two ticks; a slow action and a fast one |
| Menu commands never touch a cart; nothing else updates the restaurant's row (L-3, L-4) | — | Convention | A test per command, by holding the lock and observing who waits |
| No deadlock between engine commands — an argument on stated assumptions, not a certainty (section 6.11) | Detection after one second, and cancellation of one transaction | The lock order of sections 6.2 and 6.10; a fault reported, never a silent retry | CT-31 to CT-34: the locks each paused command holds; a deliberate deadlock as a control; no deadlock error from any engine command; the server's own deadlock count |

The integrity check of REQ-081 is the standing net beneath the third column: it re-derives from stored rows what the tests proved once.

### 6.10 Every lock, per command — the ones the engine asks for and the ones PostgreSQL takes by itself

**Why this section exists.** Section 6.2 orders the locks the engine asks for. PostgreSQL takes more without being asked, and any one of them can be the edge that closes a circle of waiting. They are listed here, per command, in the order they are taken.

**Two kinds of lock, and the short names used below.**

*Table-level locks* do not lock rows. Each statement takes one on every table it uses, to say what kind of use it is making; it is held to the end of the transaction.

| Short | PostgreSQL's name | Taken by | Conflicts with, among the four used here |
|---|---|---|---|
| AS | `ACCESS SHARE` | A plain `SELECT` | Nothing |
| RS | `ROW SHARE` | `SELECT … FOR UPDATE`, `FOR SHARE`, `FOR NO KEY UPDATE`; a foreign-key check | EX |
| RX | `ROW EXCLUSIVE` | `INSERT`, `UPDATE`, `DELETE` | EX |
| EX | `EXCLUSIVE` | Only `LOCK TABLE … IN EXCLUSIVE MODE`, in the reset and a participant's deletion | RS, RX, EX — everything except a plain read |

*Row-level locks* are on one row.

| Short | PostgreSQL's name | Taken by | Conflicts with |
|---|---|---|---|
| KS | `FOR KEY SHARE` | A foreign-key check, on the row referred to | U only |
| S | `FOR SHARE` | The shared menu lock | NKU, U |
| NKU | `FOR NO KEY UPDATE` | The exclusive menu lock; any `UPDATE` that does not change a column of a unique key | S, NKU, U |
| U | `FOR UPDATE` | The cart lock; any `DELETE`; an `UPDATE` that changes a column of a unique key | KS, S, NKU, U |

**No engine `UPDATE` changes a column of a unique key**, so every one of them takes NKU and never U. Checked column by column against section 4: `carts` (`change_count`, pickup, contact and allergy columns, `is_submitted` — the only index naming `is_submitted` is partial, which PostgreSQL does not count here); `cart_lines` (`quantity`, `note`, the flag); `orders` (`status`, `confirmed_pickup_at`, `allergy_reviewed_at`); `order_counters` (both counters); `restaurants` (`menu_revision` and the settings — not `code`); `menu_items` (`base_price_cents`, `is_available` — not `name`); `modifier_options` (`price_adjustment_cents`); `product_settings`.

**The three things PostgreSQL does by itself.**

1. **A foreign-key check locks the row referred to.** When a row is inserted, PostgreSQL locks each row it refers to with KS until the transaction ends, so that the referred-to row cannot be deleted meanwhile; this also takes RS on that row's table. KS waits only for U — that is, only if another transaction is deleting that row, changing its key, or holds `FOR UPDATE` on it. In this design U is held on exactly two kinds of row: a cart (the cart lock) and rows being deleted. Every row that refers to a cart is inserted by the transaction that holds that cart's lock. So among Stage A's commands a foreign-key check never waits.
2. **A clash on a unique key waits.** A transaction inserting a key that another unfinished transaction has inserted — or is removing — waits for that transaction to end. This can happen in one place: `carts_one_open_per_holder`, when a cart is started. Every other unique key is produced under a lock that makes its inserter the only one: an order's `cart_id` under the cart lock; its number and its history's `order_revision` under the counter row; a history row's keys by the transaction that holds the order's row; menu keys under the exclusive menu lock.
3. **The deferred reference is checked at commit.** `orders_status_has_history` then locks, with KS, the history row for the order's status — a row this same transaction inserted. It cannot wait.

The refusing trigger of section 5.2 takes no lock.

**Start a cart**

| # | Statement | Table lock | Row lock, or implicit check | What it can wait for |
|---|---|---|---|---|
| 1 | `INSERT INTO carts … ON CONFLICT … DO NOTHING` | RX `carts` | Unique check on `carts_one_open_per_holder`. Foreign-key check: KS on the restaurant's row (RS `restaurants`) | The table lock of a reset or deletion. Another transaction that has inserted an open cart for this holder, or is submitting this holder's cart — until it ends. The foreign-key check never waits: nothing takes U on a restaurant's row |
| 2 | `SELECT` the open cart | AS `carts` | — | Nothing |

While waiting at step 1 it holds nothing that another transaction waits for.

**Change a cart; build a review**

| # | Statement | Table lock | Row lock, or implicit check | What it can wait for |
|---|---|---|---|---|
| 1 | `SELECT … FROM carts WHERE id = $1 FOR UPDATE` | RS `carts` | U on the cart | The table lock of a reset or deletion (it holds nothing yet). Another command on this cart |
| 2 | `SELECT … FROM restaurants WHERE id = $2 FOR SHARE` | RS `restaurants` | S on the restaurant | A menu or settings command, or the reset, holding NKU |
| 3 | The clock (from the A2 widening) | AS `product_settings` | — | Nothing |
| 4 | Reads of the cart's lines and options, and of the menu | AS on each | — | Nothing |
| 5 | Writes — a cart change: `cart_lines`, `cart_line_options`, `cart_unresolved_allergy_texts`. A review: `cart_reviews`, `cart_review_lines`, `cart_review_line_options` | RX on each | New rows; NKU on an updated line; U on a deleted line and, by cascade, its options. Foreign-key checks, KS: the cart's row (already held), rows of `menu_items`, `menu_item_modifier_groups`, `modifier_options`, and rows this transaction inserted | Nothing. Menu rows are deleted only by the reset, which step 1 has either excluded or been excluded by |
| 6 | Cart change only: `UPDATE carts SET change_count = …` | RX `carts`, on top of the RS already held | The row is already held | Nothing — not even a reset that has queued for `carts` meanwhile (section 6.11, assumption 2) |
| 7 | `COMMIT` | — | Everything released | — |

**Confirm** (numbering as section 6.4)

| # | Statement | Table lock | Row lock, or implicit check | What it can wait for |
|---|---|---|---|---|
| 1 | `SELECT cart_id FROM cart_reviews` | AS `cart_reviews` | — | Nothing |
| 2 | The cart lock | RS `carts` | U on the cart | As above |
| 3 | The shared menu lock | RS `restaurants` | S on the restaurant | A menu or settings command; the reset |
| 4–5 | The clock; the reads | AS on each | — | Nothing |
| 6a | The "not created" path: insert the rebuilt review; commit | RX on the review tables | Foreign-key checks as in a review | Nothing |
| 7 | `UPDATE order_counters …` | RX `order_counters` | NKU on the restaurant's counter row | Another confirmation or a staff action at this restaurant, until it commits — and by L-7 that one needs nothing this transaction holds |
| 8 | `INSERT` into `orders`, `order_lines`, `order_line_options` | RX on each | Unique checks on `(cart_id)` and `(restaurant_id, order_number)`: no clash possible (item 2 above). Foreign-key checks, KS: the cart's row (held), the review's row, the `menu_revisions` row, review lines, `menu_items`, `modifier_options`, and the new order's own rows | Nothing |
| 9 | `INSERT` into `order_status_events` | RX | Unique checks: every key includes the new order's identifier or the revision just taken. Foreign-key check: the new order's row | Nothing |
| 10 | `UPDATE carts SET is_submitted = true` | RX `carts` | The row held since step 2; the row leaves the partial index | Nothing |
| 11 | `COMMIT` | — | The deferred reference: KS on the history row inserted at step 9 | Nothing |

**Accept, reject, mark ready, mark collected, cancel**

| # | Statement | Table lock | Row lock, or implicit check | What it can wait for |
|---|---|---|---|---|
| 1 | `UPDATE orders SET status = … WHERE id = $1 AND status = $expected` | RX `orders` | NKU on the order. The trigger runs: no lock | The table lock of a reset or deletion (it holds nothing yet). Another staff action on this order — after which the `WHERE` is checked again and matches nothing |
| 2 | `UPDATE order_counters …` — only if step 1 changed a row | RX `order_counters` | NKU on the counter row | A confirmation or another staff action at this restaurant, until it commits |
| 3 | `INSERT` into `order_status_events` | RX | Unique checks (no clash possible). Foreign-key checks, KS: this order's row (held; RS `orders`), and the history row of the status it left | Nothing |
| 4 | `COMMIT` | — | The deferred reference: KS on the history row inserted at step 3 | Nothing |

If step 1 changes nothing: one plain read of the order (AS), then commit.

**A menu or settings command**

| # | Statement | Table lock | Row lock, or implicit check | What it can wait for |
|---|---|---|---|---|
| 1 | `SELECT … FROM restaurants WHERE id = $1 FOR NO KEY UPDATE` | RS `restaurants` | NKU on the restaurant | Cart commands holding S; another menu command; the reset |
| 2 | `UPDATE restaurants SET menu_revision = …` and any setting | RX `restaurants` | The row is held | Nothing |
| 3 | The change: `UPDATE menu_items` or `modifier_options`; or delete and insert `opening_periods` | RX on each | NKU on each updated row; U on deleted opening periods | Nothing: the only other lockers of menu rows are cart commands' foreign-key checks (KS, which NKU does not conflict with), and step 1 excludes those commands in any case |
| 4 | `INSERT` into `menu_revisions`; `INSERT … SELECT` into the two version tables | RX on each; AS on the menu tables | Foreign-key checks, KS: the restaurant (held), the new revision row, `menu_items` and `modifier_options` rows | Nothing |
| 5 | `COMMIT` | — | — | — |

**Set the clock:** one `UPDATE product_settings` — RX on the table, NKU on its one row. It can wait only for another clock change.

**Reset; delete a participant's records** (numbering as section 6.8)

| # | Statement | Table lock | Row lock, or implicit check | What it can wait for |
|---|---|---|---|---|
| 1 | `LOCK TABLE carts, orders IN EXCLUSIVE MODE` | EX `carts`, then EX `orders` — "one-by-one in the order specified" | — | Every transaction that has used `carts` (RS or RX), then every one that has used `orders`. It holds nothing while waiting for `carts`, and only EX `carts` while waiting for `orders` |
| 2 | Reset only: `SELECT … FROM restaurants … FOR NO KEY UPDATE`, each restaurant in identifier order | RS `restaurants` | NKU on each | A menu command in flight. No cart command can hold S: step 1 excluded them |
| 3 | One `DELETE` for each table, child before parent | RX on each | U on every deleted row. For each, PostgreSQL looks for rows that still refer to it and finds none, because children went first | Nothing: every transaction that could hold a lock on these rows used `carts` or `orders` first and is excluded by step 1, or is a menu command excluded by step 2 |
| 4 | Reset only: the loader writes the settings, the menu and the next revision | As a menu command | As a menu command | Nothing |
| 5 | `UPDATE order_counters …`; reset only: `UPDATE product_settings` | RX | NKU | The counter: nothing — its other users are excluded by step 1. The clock row: a clock change in flight |
| 6 | `COMMIT` | — | The deferred reference is checked: no order of those deleted remains | Nothing |

A staff action that is in flight when step 1 has `carts` and is waiting for `orders` never needs `carts`, so the two do not block each other. A confirmation in flight holds RS on `carts`, so step 1 does not get even its first table until that confirmation has ended.

**Reads** — the menu, a cart, an order, the queue, the change stamp — take AS only. Nothing above conflicts with AS, so a read never waits and never makes a command wait, including during a reset.

### 6.11 What can, and cannot, be claimed about deadlocks

**The claim.** Among the engine's commands as listed in section 6.10, no circle of waiting exists, *provided the five assumptions below hold*. This is an argument, exercised by the tests of section 6.12. It is not a proof, and it is not a claim about PostgreSQL as a whole: the database's deadlock detector stays switched on as the net beneath it.

**The argument.** Give each place a transaction can wait a rank:

| Rank | Waiting for |
|---|---|
| 0 | The table locks on `carts`, then `orders` |
| 1 | One cart's row; or one order's row; or, when starting a cart, another transaction that is creating or submitting the same holder's cart |
| 2 | The restaurant's row |
| 3 | The restaurant's counter row |
| 4 | The clock's one row — only the reset, and only for a clock change in flight, which itself waits for nothing |

1. *A transaction waiting at one rank holds only locks of lower ranks.* Read any table of section 6.10 from the top: the statement that can wait at rank *n* comes after only statements of lower rank. The apparent exceptions are covered below.
2. *So a chain of waits can only climb.* If T1 waits for T2, T2 holds a lock of T1's rank and can itself be waiting only at a higher one; whoever T2 waits for, higher still. A chain that only climbs cannot come back to T1, and a deadlock is a chain that comes back.
3. *Rank 1 holds two kinds of row, and no transaction takes one of each that another could want.* A confirmation locks a cart and then *creates* an order that no other transaction can see yet; a staff action never touches a cart.
4. *Rank 0 is two tables*, taken in one fixed order by the only two commands that take them.
5. *The locks PostgreSQL takes by itself add no wait between engine commands* — the three items of section 6.10: a foreign-key check waits only for U, and no engine command meets U on a row it refers to; the one unique-key wait is by a transaction holding nothing; the deferred check touches only the transaction's own rows.
6. *One apparent exception:* a cart command holds RS on the `carts` table from its first statement and later asks for RX on the same table — a stronger request while a reset may be queued in between. PostgreSQL grants it ahead of the queued reset (assumption 2), so the cart command finishes and the reset follows.

**The assumptions.**

| # | Assumption | Status |
|---|---|---|
| 1 | A foreign-key check locks the referred-to row with `FOR KEY SHARE`, which conflicts only with `FOR UPDATE` | **Verified**: PostgreSQL 9.3 release notes, and the conflict table in the version 18 manual (section 14) |
| 2 | A transaction that already holds a lock on a table and asks for another on it is not queued behind a waiter whose request conflicts with what it already holds | **Verified** in the lock manager's own description in PostgreSQL's source: such a request is "inserted in the wait queue just ahead of the first such waiter" and granted at once if nothing held conflicts (section 14). It is internal documentation, not the manual — so CT-17 to CT-19 test it directly |
| 3 | The engine issues its statements in the order of section 6.10 | A convention. Tested by pausing each command and observing who waits and what is held (CT-15, CT-16, CT-31, CT-32) |
| 4 | An `UPDATE` that changes no foreign-key column re-checks no reference | **Not verified.** It does not matter to the argument: if such an update did re-check, the only effect would be extra KS locks, which wait for nothing here |
| 5 | Nothing but the engine writes | True of the product (ADR-0002, rule 2). Not true of a person: a founder who leaves a transaction open at a SQL prompt, or types `LOCK TABLE`, can create any wait or deadlock |

**What the argument does not cover.**

- **Commands not yet designed.** A3's conversation records add writing commands. Each gets a row in section 6.10 before it is built (section 11, rule 2), and the argument is re-read then.
- **Long waits that are not deadlocks.** A transaction that stalls while holding the counter row holds up every order write at that restaurant until it ends. L-6 is the defence — nothing slow happens inside a transaction — and the lock timeout below is the net.
- **Starvation.** A founder's menu command waiting behind an unbroken stream of cart commands (finding F-5). Not at NFR-006's load; not verified either way.
- **PostgreSQL's internal, momentary locks** (on a page, or to extend a file). They are not held from one statement to the next and are outside this model.

**If a deadlock happens anyway — what PostgreSQL does, and how the engine answers.**

1. PostgreSQL checks for a deadlock once a transaction has waited for `deadlock_timeout` — one second by default, which is kept. It then cancels one of the transactions involved with the error `40P01` (`deadlock_detected`); the manual says which one "is difficult to predict and should not be relied upon". Everything the cancelled transaction did is undone. The others carry on.
2. **The engine rolls back, reports a fault, and does not retry by itself.** The fault is the third of architecture §8.2's three outcomes: "a plain message, with nothing half-done". PostgreSQL's manual allows either course — a deadlock "can be handled on-the-fly by retrying" — and retrying is not chosen, for two reasons. A retry loop is code that runs only under rare timing, which is why ADR-0008 turned down the design that needs one (its Option E). And in this design a deadlock means the lock order has been broken somewhere: that is a defect to be seen and fixed, not one to be smoothed over.
3. **Pressing again is safe.** A confirmation names its review, so a repeat creates one order or returns the one that exists. A staff action names the status it expects. A cart change whose transaction was cancelled saved nothing.
4. **A founder command** — a menu change, the reset, a deletion — prints the error and is run again.
5. **It is counted.** The engine logs the command's name and the error code (section 10.4: never the row). PostgreSQL keeps its own count per database (`pg_stat_database.deadlocks`). *Suggested to `software-architect`:* the integrity run before each milestone prints that number beside REQ-081's counts; a number above zero is looked into.

**Where a deadlock is possible and harmless:** two places, both outside the engine's commands. A person at a SQL prompt (assumption 5) — the engine's side is cancelled or waits, reports a fault, and the press is repeated. And the suite's own deliberate deadlock (CT-33), which exists to prove that the detector and the suite's instruments work. No case between two engine commands has been found; if a test or the count ever shows one, it is a defect in this section.

**A lock timeout — recommended to the architecture, not decided here** (DM-18). PostgreSQL's default is to wait for a lock for ever (`lock_timeout` is 0). With a limit of a few seconds on the application's connections, a wait that should never be that long becomes a reported fault instead of a page that hangs. *The cost:* under real overload, waits above the limit would become errors — far from NFR-006's thirty orders an hour. The founder's reset would run without the limit, since waiting for commands in flight is its job. It is an operating setting, so it belongs to architecture §8.2; this document only says that the data side is safe either way — a statement cancelled by the timeout fails its whole transaction, like any other error.

### 6.12 Concurrency tests against real PostgreSQL — the obligations

These are test *obligations*: what must be shown, how the timing is forced, and what the result proves. The test code is Codex's. They extend, and do not replace, the list in ADR-0008 ("Tests that prove it"). All run against the test server (section 9.5), with real connections and real commits (section 9.6) — a race cannot be tested against a stand-in for the database.

**How two things are made to happen "at the same time" — without sleeping and hoping.** A test that starts two commands and waits 100 milliseconds proves nothing on a fast or a slow day. Six techniques are used instead; none puts a hook, a flag or a delay in the engine's code.

| Technique | What the test does | Used to |
|---|---|---|
| **Hold** | A helper connection of the test's own opens a transaction and takes the row lock that the command under test must wait for; committing releases it | Show that a command waits where it should |
| **Barrier** | The helper runs `LOCK TABLE t IN SHARE MODE` on the table the command writes at the point where it should stop. That mode lets every read through and holds back inserts, updates and deletes on that one table — so the command runs normally up to that write and stops there, *still holding every lock it has taken* | Pause a real engine command in the middle. Barriers used: `cart_lines` (a cart change, after both its locks); `cart_reviews` (a review, or a confirmation about to answer "not created"); `order_lines` (a confirmation after the counter and the order row); `order_status_events` (a staff action after its update and the counter); `menu_item_versions` (a menu command after its lock and its change); `menu_items` (a reset in mid-deletion) |
| **Seen waiting** | Before acting, the test reads `pg_stat_activity` until the command's session shows `wait_event_type = 'Lock'`, with a time limit after which the test fails | Know that the command is truly blocked, not merely slow, before the next step |
| **Together** | *N* connections start the same command behind one gate and are released at once; the round is repeated, proposed 50 times | Assert an invariant under real contention. It does not claim any particular interleaving, so each such test has a forced twin |
| **Kill** | `pg_terminate_backend` on the paused command's session | A crash or a dropped connection before commit |
| **Provoke** | Real data is arranged so that a late statement of the command breaks a constraint | A failure in mid-transaction that is not a crash |

Every connection in these tests sets a lock timeout of a few seconds, so that a wrong expectation fails the test instead of hanging the run. **"Nothing left behind"** below means: every table holds exactly the rows it held before the command (compared by content, not only by count); both counters of `order_counters`, the cart's `change_count` and `is_submitted`, and the restaurant's `menu_revision` are unchanged; and no lock remains — a following command on the same cart or order completes.

**Simultaneous confirmations of one cart**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-01 | RO-1 reviewed. *Together*: 10 confirmations of that review, 50 rounds | Exactly one order and one `submitted` history row; `last_order_number` and `order_revision` each advanced by exactly 1; every reply names that order; no error | REQ-025.1. The confirmations that lose take no number |
| CT-02 | *Barrier* on `order_lines`: confirmation A stops there. Confirmation B of the same review is started and *seen waiting*. Release | A creates the order. B replies with the same order and has written nothing | The second waits at the cart lock, then sees the truth (ADR-0008 rule 4) |
| CT-03 | Two helper connections each insert an order for the same cart by direct SQL, taking no cart lock. The second is *seen waiting*; the first commits | The second fails with a unique violation on `orders (cart_id)` | REQ-025 holds even if a code path forgets the lock (ADR-0008 rule 6) |
| CT-04 | A cart with a superseded review and its latest review; both confirmed, each order forced with the `order_lines` barrier | At most one order, and it is a copy of the latest review. The superseded one never becomes an order | ADR-0008 rule 4: "not the cart's latest" |

**Duplicate and retried requests**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-05 | A confirmation commits; the test throws its reply away and confirms again, twice | The same order each time. After the first, no table and no counter changes | NFR-012.2: a lost reply |
| CT-06 | *Barrier* on `order_lines`: the confirmation has taken a number and inserted the order row. *Kill*. Release | Nothing left behind — no order, no number used. The retry creates the order with the number the killed attempt had taken | NFR-012: a crash before commit. Section 6.6: no gap from a failure |
| CT-07 | A confirmation that will answer "not created" (a price changed) stops at a `cart_reviews` *barrier*. *Kill*. Release | No new review stored. The retry stores it and answers "not created" | The other path is all-or-nothing too |
| CT-08 | Each staff action pressed twice — one after the other, and *together* | One change, one history row, `order_revision` advanced by 1; the second reply reports the order as it stands | BR-040 |

**Two tabs starting a cart**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-09 | A new holder key. *Together*: 10 first reads | One open cart; every reply names it | ADR-0009 rule 4 |
| CT-10 | A helper inserts an open cart for the holder by direct SQL and does not commit. The engine's start-a-cart is *seen waiting*. (a) The helper commits. (b) The helper rolls back | (a) The command returns the helper's cart and inserted nothing. (b) The command creates the cart itself | Both outcomes of the unique-key wait (section 6.10, item 2) |
| CT-11 | A holder's cart is being confirmed, stopped at the `order_lines` *barrier*; a second tab of that holder starts a cart. Release; the tab reads again | Before release: the still-open cart is returned at once. After: a new empty cart (REQ-025.5) | Starting a cart never waits on a confirmation, and never returns a submitted cart as open |

The "repeat" branch of start-a-cart (section 6.3) — a confirmation committing between that command's two statements — cannot be forced from outside without a hook in the engine. It is covered by a *Together* run of start-a-cart against a confirmation of the same holder's cart over many rounds, asserting that every reply names a cart that was open when it was read, and by reading the statement. Said plainly: that branch is tested by chance, not by force.

**Menu changes racing a confirmation**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-12 | Confirmation first: it stops at the `order_lines` *barrier*, holding the shared menu lock. A price command is started and *seen waiting*. Release | The order is created at the old price with the old `menu_revision`. The price command then commits the next revision. The witness check of section 4.4 reports nothing | ADR-0008 rule 9, one way round |
| CT-13 | Menu command first: a price command stops at the `menu_item_versions` *barrier*, its change made but not committed. A confirmation is started and *seen waiting*. Release | No order. A new review with the new price, and the difference named (REQ-024.1). Confirming that review creates the order at the new price and the new revision | Rule 9, the other way round |
| CT-14 | The two-price case of section 6.5. (a) The confirmation holds the shared lock first (stopped at `cart_reviews`); the founder's two-price command is *seen waiting*. (b) The founder's command first (stopped at `menu_item_versions`); the confirmation is *seen waiting* | No order in either. In (b) the new review shows naan 425 and lassi 495 together. No order at $31.18 exists afterwards | BR-010: no order at a set of prices the menu never had |
| CT-15 | What must *not* wait. With a menu command stopped holding its lock: starting a cart for a new holder, a staff action, and reads of the menu, a cart and the queue all complete. With a confirmation stopped holding the shared lock: a change to another cart completes. With the second restaurant's menu command stopped: the first restaurant's cart command completes | As stated | Assumption 1 of section 6.11; L-4; ADR-0007 (scoping test 5) |
| CT-16 | A helper *holds* `FOR UPDATE` on every cart row and every order row. Each menu and settings command is run | Each completes | L-3: a menu command touches no cart and no order |
**Reset and a participant's deletion racing other commands**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-17 | A cart change stops at the `cart_lines` *barrier*. The reset is started and *seen waiting*. Release the barrier | The cart change completes although the reset is queued; then the reset completes. The end state is the reset state. Neither receives a deadlock error | Assumption 2 of section 6.11 |
| CT-18 | The same with a confirmation stopped at `order_lines` | The order commits, then the reset removes it. `last_order_number` has advanced by one and stays (DM-1) | The same, for the busiest path |
| CT-19 | The same with a staff action stopped at `order_status_events` | The action commits; then the reset completes | A staff action and the reset do not block each other across `carts` and `orders` |
| CT-20 | The reset stops at a `menu_items` *barrier*, holding both table locks. Starting a cart, a cart change, a confirmation and a staff action are each started and *seen waiting*; reads of the menu and the queue are made. Release | The reads complete during the pause and show the state before the reset. After release each command answers from the new state — "not found" for a cart or order that is gone; a new cart for start-a-cart — and none reports a fault | Commands that arrive during a reset wait holding nothing; reads never wait |
| CT-21 | A participant's deletion against that participant's confirmation in flight, and against a staff action on their order — each order forced | Every row of that participant is gone. Another holder's cart and order at the same restaurant are untouched; so is the second restaurant. `last_order_number` is not changed by the deletion | NFR-022.4; section 6.8 |
| CT-22 | **The defect of Q-026.** The dashboard's stamp is read. With no tick in between: a participant's order is deleted and a new order is confirmed. Read the stamp again. Then: deletion alone; reset alone; reset followed at once by a new order | Each stamp differs from every stamp read before it | Section 6.7, properties 1 and 2 |
| CT-23 | Staff action A stops at the `order_status_events` *barrier*, holding the counter. Staff action B, on another order, is started and is *seen waiting*. The stamp is read. Release; read after each commit | B cannot commit before A. The stamp is unchanged during the pause and differs after each commit. A read that returns a given stamp contains every change up to it | Section 6.7, property 3; "stamp before data" |

**A transaction that fails in the middle leaves nothing behind**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-24 | *Provoke*, in a confirmation. (a) The counter is set to 999,999, so step 7 breaks its `CHECK`. (b) The counter is set back by one, so the number it issues is already used and step 8 breaks the unique rule after the number was taken | A fault is reported. Nothing left behind. Once the data is put right, the same review confirms | NFR-012 for a failure that is not a crash |
| CT-25 | By direct SQL, in one transaction: move an order's status forward and insert no history row. Commit | The commit fails on `orders_status_has_history`; the status is unchanged | The deferred reference is checked at commit and undoes the whole transaction (NFR-030.1) |
| CT-26 | *Kill* in the middle of each other command, at its barrier: a cart change (`cart_lines`); a staff action (`order_status_events`); a menu command (`menu_item_versions`); the reset (`menu_items`) | Nothing left behind, each time. The next command on the same cart, order or restaurant succeeds | One command, one transaction (ADR-0005 rule 3), for every writing command |

**Two staff actions on one order**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-27 | Two accepts, with 20 and with 30 minutes. The first stops at the `order_status_events` *barrier*; the second is *seen waiting* on the order. Release. Then the other way round; then *together* | One acceptance, with the first one's time; one history row; `order_revision` advanced by 1. The second replies "already accepted" with that time and receives no error — in particular not the trigger's | REQ-067.4; and that the trigger is not consulted for an update whose condition no longer matches (section 5.2) |
| CT-28 | Accept racing reject, each order forced the same way | One outcome. Exactly one history row leaves `submitted` | BR-040 |
| CT-29 | By direct SQL: for each of the 30 changes from one status to a different one, an order is first brought legitimately to the old status, then updated to the new one with whatever else a legal change would need | The 5 permitted changes commit. The other 25 are refused, each by a named rule — with DM-13, the trigger `orders_status_moves_forward`. The test records which rule refused each, so that the table of section 5.2 is evidence and not a description | Section 5.2, all four layers |
| CT-30 | Two staff actions on *different* orders of one restaurant, *together* and forced as CT-23; then on orders of the two restaurants | Same restaurant: both succeed, with different consecutive revisions. Different restaurants: the second completes while the first is stopped | The counter's cost is one short wait per restaurant, and nothing across restaurants |

**Lock waits and deadlocks — the suite's instruments**

| ID | Set-up and forcing | Expected | Proves |
|---|---|---|---|
| CT-31 | Each writing command is stopped at its barrier and the test reads, from `pg_locks`, the table-level locks its session holds | Exactly the table locks section 6.10 lists for that command up to that step — and none on any other table | The table of section 6.10 describes what PostgreSQL really takes; a later statement that adds a lock fails this test |
| CT-32 | A helper *holds* `FOR UPDATE` on a cart. Every cart-changing command, the review and the confirmation are each started | Each is *seen waiting*. A menu command run meanwhile completes — so none of them had yet taken the shared menu lock | L-1: the cart lock comes first |
| CT-33 | **The control.** Two helper connections deadlock on purpose: each updates the two restaurants' counter rows, in opposite orders | After about one second one of them receives `40P01`; the other completes | The detector is on, and the suite can see a deadlock when there is one — without this, "no deadlock seen" could be a blind instrument |
| CT-34 | At the end of the whole suite | (a) No engine command in any test returned `40P01` or a lock-timeout error. (b) `pg_stat_database.deadlocks` for the test database has risen by exactly the number of times CT-33 ran — read after every connection of the run has closed and a moment has passed, because those figures lag by up to about a second. (c) The integrity check of REQ-081 reports zero | Section 6.11's claim, as far as tests can carry it |

**Scope and timing.** These are engine-level tests. ADR-0002's rule 3 has the integrity tests "run against the engine and again through each adapter": CT-01, CT-05 and CT-27, at least, are repeated through the web adapter. A test arrives with the command it exercises: the first slice brings those that need only confirmation, staff acceptance and a price command (CT-01 to CT-16, CT-23 to CT-34 as far as they do not involve the reset, rejection or cancellation); the reset's and the deletion's tests (CT-17 to CT-22) arrive with those commands. The split into tasks is `software-architect`'s.

## 7. Indexes

An *index* is a sorted copy of some columns that lets the database find rows without reading the whole table; each one costs a little on every write. At Stage A's volumes (NFR-006: thirty orders an hour; some thousands of orders across all of Stage A, ESTIMATE) a whole table is a handful of pages, so few are needed.

**Indexes that exist because a constraint needs them** (PostgreSQL creates them with the constraint). Each also serves the read named:

| Index (from) | Also serves |
|---|---|
| Primary keys | Every lookup by identifier: the cart lock, a staff action, a review |
| `carts_one_open_per_holder` | "The open cart held by this key" — every diner request and tick (ADR-0009 rule 4) |
| `orders (cart_id)` | "The order this cart became" — a repeated confirmation; "my orders" |
| `orders (restaurant_id, order_number)` | Tracking and dashboard lookups by number (ADR-0011 rule 3); NFR-030.3 |
| `cart_reviews (cart_id, id)` | The latest review of a cart |
| `order_status_events (order_id, to_status)` | An order's history |
| `order_status_events (restaurant_id, order_revision)` | No read in Stage A. It exists for the rule only (section 6.7); it would serve "what changed since revision *n*" if a requirement ever asked |
| `menu_item_versions (menu_item_id, revision)`, `modifier_option_versions (modifier_option_id, revision)` | The witness's join: this item's (option's) row at the order's revision |
| `menu_revisions (restaurant_id, revision)` and `(restaurant_id, revision, tax_rate_percent)` | The second exists only as the target of `orders`' reference; it serves no read. It is a second index over the same few rows — the price of having the database check an order's tax rate |
| `menu_items (restaurant_id, name)`, `(restaurant_id, id)`; `modifier_options (modifier_group_id, id)`; `menu_item_modifier_groups` key | Reading a restaurant's menu; an item's groups; a group's options |
| `cart_line_options` and `order_line_options` keys | A line's options |
| `opening_periods (restaurant_id, day_of_week, opens_at)` | A day's periods |

**Indexes added for a read**, three:

```sql
CREATE INDEX cart_lines_cart_id          ON cart_lines (cart_id);           -- "the lines of this cart": every cart read, review and confirmation (REQ-013)
CREATE INDEX cart_review_lines_review_id ON cart_review_lines (review_id);  -- "the lines of this review": review, confirmation, the copy
CREATE INDEX order_lines_order_id        ON order_lines (order_id);         -- "the lines of this order": tracking, an opened order (REQ-060.2)
```

PostgreSQL does not index the referring side of a foreign key by itself. Without these, reading one cart would read every line of every cart ever made — a cost that grows with history, not with the size of the cart.

**Deliberately not created**, with the point at which to revisit:

| Read | Why not now | Revisit when |
|---|---|---|
| The queue: active orders, `submitted` first, oldest first (REQ-060.3) | `orders` is small enough to read whole | `orders` passes about 50,000 rows, or the queue read exceeds 10 ms: a partial index on active statuses |
| The day's finished orders (REQ-070) | The same | The same |
| The change stamp | Needs none: it is primary-key reads of `restaurants`, `order_counters` and one cart (section 6.7) | — |
| "My orders": all carts of a holder key | `carts` is small; the open cart is already indexed | `carts` passes about 50,000 rows |
| Unresolved allergy texts of a cart | The table is nearly always empty | It is not |

The thresholds are ESTIMATEs. The evidence to act on is a measured plan (`EXPLAIN ANALYZE`), not the row count.

## 8. Restaurant scoping (ADR-0007)

ADR-0007 is the basis for everything in this section; no requirement is cited because none exists, by the owner's direction. **Nothing here is isolation.** These constraints stop records being *mis-attributed*; they do not stop one restaurant's staff *reading* another's rows, which needs sign-in and is deferred.

**Which records are owned how.** A table carries `restaurant_id` itself when a root command reads it by restaurant, or when its rows refer to two restaurant-owned parents, which composite keys then force to agree. Otherwise it belongs to its restaurant through its one parent.

| Carries `restaurant_id` | Through a parent | Product-wide |
|---|---|---|
| `restaurants` (is one), `opening_periods`, `menu_categories`, `menu_items`, `modifier_groups`, `menu_item_modifier_groups`, `menu_revisions` and the two version tables, `carts`, `cart_lines`, `order_counters`, `orders`, `order_status_events` | `modifier_options` (group), `menu_item_dietary_labels` (item), `cart_line_options` (line), `cart_unresolved_allergy_texts` and `cart_reviews` (cart), review lines and options (review), `order_lines` and options (order) | `dietary_labels`, `product_settings` |

**Making a cross-restaurant reference impossible — a significant decision.**

- *The problem.* A request says "add item 507 to cart 81". If item 507 belongs to the second restaurant, an ordinary reference is satisfied — item 507 exists — and the first restaurant's cart now holds the second's dish at the second's price.
- *How it works.* A *composite foreign key* refers to two columns at once. `cart_lines` stores `restaurant_id` once and uses it in both references: `(restaurant_id, cart_id)` must exist in `carts`, and `(restaurant_id, menu_item_id)` must exist in `menu_items`. One value cannot match two different restaurants, so the line's cart and item are provably of one restaurant. The same device ties an item to its category, an item to its groups, an order to its cart and its menu revision, and a history row to its order. The extra `UNIQUE (restaurant_id, id)` on each parent exists to be the target of such references.
- *The simpler alternative.* Plain single-column references and a check in the engine. Less to read; and a forgotten check is invisible with one restaurant, which is ADR-0007's own warning (assessment, point 3).
- *Where it stops, on purpose* ("where practical"). Rows the engine assembles from independent inputs — a cart line, a menu link — are constrained. Rows that are mechanical copies of constrained rows — review lines, order lines and their options — are not: they inherit their restaurant from what they copy, and the scoping tests and the integrity check verify it. Constraining them too would add a column and a unique index to six more tables for a mistake the copy statement cannot make. Two smaller gaps of the same kind, found in the line-by-line review and left as they are: `modifier_option_versions` carries a `restaurant_id` that is tied to its revision but not to its option, because `modifier_options` has no `restaurant_id` of its own (an option belongs to a restaurant through its group); and `order_lines.review_line_id` is not forced to be a line of *the order's own* review. Both rows are written by `INSERT … SELECT` from the source they must agree with, and the integrity check counts each ("option version rows whose option's group belongs to another restaurant"; "order lines whose review line belongs to another review than the order's") — expected 0.
- *Outgrown when* two real restaurants share the database: recorded ownership is then not enough, and enforcement — for example PostgreSQL's row security — needs its own decision record (ADR-0007, "Revisit when").

**Scoped uniqueness.** One open cart per holder key *per restaurant*; order numbers unique *per restaurant*; category and item names unique *per restaurant*. Order 1042 may exist at both restaurants.

**A record's restaurant is fixed when it is created** (ADR-0007). No engine statement updates a `restaurant_id`, and wherever children exist the composite references would refuse it.

**Root commands take the restaurant; the rest derive it** (ADR-0007). Reading a cart or order by identifier returns its `restaurant_id`; nothing from outside is trusted to supply it.

**The second-restaurant fixture.** Every integration-test database holds two restaurants, loaded by the loader of section 9.4 from two data files: the reference restaurant, and a second with a different time zone, tax rate, hours and menu — including an item named exactly "Garlic Naan" at a different price — and at least one order, created through the confirm command (ADR-0007, condition 1). The development database holds only the reference restaurant. **What the scoping tests assert:**

1. The second restaurant's items, categories, carts, orders and numbers never appear in the first's menu, queue, finished orders, tracking, change stamp, integrity report or (A3) conversation and cost reports — and the reverse.
2. A direct insert of a cart line joining one restaurant's cart to the other's item is refused by the database; likewise an item in the other's category, and an order on the other's cart.
3. Both restaurants can hold the same order number and the same holder key with an open cart each.
4. An order lookup by number in the configured restaurant never returns the other's order of that number.
5. A menu command for one restaurant advances only its `menu_revision` and does not make the other's cart commands wait. An order created or changed at one restaurant advances only its `order_revision` and does not make the other's staff actions wait (CT-30).
6. After the whole suite, every copied row (review and order lines) belongs to the same restaurant as its menu item — a query, expected 0.

## 9. Migrations and initialisation

### 9.1 Files, order and naming

dbmate applies files from `db/migrations/`, named `[version]_[description].sql`, in version order, each inside one transaction, and records each version in the table `schema_migrations`. Versions are the timestamps dbmate generates, so files sort in the order they were written. Each file has an `-- migrate:up` and an `-- migrate:down` part; dbmate requires both markers.

- **One migration per step of a slice**, named for what it adds (`…_create_menu.sql`). Tables are created in the order of section 4, because a table must exist before another refers to it; `orders_status_has_history` is added last, after both of its tables exist.
- **A column arrives with the slice that first writes it.** Section 4 shows the whole of Stage A's ordering core; the mapping to architecture §5 is:

  | Arrives with | What |
  |---|---|
  | First slice | The 22 first-slice tables of section 1.1, in the order given there: restaurant (without the cutoff), menu, change history, carts, lines and options (without notes), reviews, orders, history, counter — "as soon as possible" pickup only |
  | The next slice (free text, allergy handling, contact details) | `note`, `note_is_allergy_statement` on cart, review and order lines; `allergy_declaration` and `allergy_declaration_interface` on carts, reviews and orders (the interface is always `'cart'` until A3 brings REQ-056's declaration in the conversation; it arrives now so that A3 adds behaviour and not a column to fill on existing orders); `cart_unresolved_allergy_texts`; `has_allergy_statement`, `allergy_reviewed_at` and their `CHECK`; contact columns (DM-11) |
  | Widening within A2 | `opening_periods`, `ordering_cutoff_minutes`, `product_settings` |
  | A3 | Section 11 |
  | A4 | `pickup_scheduled_for`, `requested_pickup_at` |

  A column added to a table that already has rows follows section 9.3, point 1.

  The first slice's migrations, in order, are listed in section 1.1. If DM-13 is accepted, the trigger function and trigger are created in the same migration as `orders`, after `orders_status_has_history`; a `-- migrate:down` part drops the trigger before the function.

  A `CHECK` list may name values whose behaviour arrives later where the approved requirements already fix them for Stage A — all six statuses (architecture §5), `'chat'` (BR-033), `'scheduled'` (BR-024) — so that later slices add behaviour, not constraint swaps.
- **A migration that has reached `main` is never edited.** A mistake is corrected by a new migration.
- **Down parts** exist to step back during development of the newest migration only. Once data that matters exists, the way back is a new forward migration; a down part that would destroy data says so in a comment and is never run against the development server without a dump.

### 9.2 What "applies cleanly" means here

The workflow's check, as architecture §8.5 sets it out, run only on the throw-away test server:

1. **Empty.** Every migration applies in order to a new, empty database.
2. **Previous version.** A database is built from the migrations on `main`; then the branch's new migrations are applied to it.
3. **The dump agrees.** `db/schema.sql`, committed beside the migrations, equals a fresh dump after step 1; a missing dump is an error (ADR-0005; ADR-0004, arrangement item 6).

One addition this document asks of the foundations task, because step 2 on an *empty* previous database proves little: **before the new migrations are applied in step 2, the previous-version database is loaded with the two fixture restaurants and at least one order in each status** (through the loader and the engine as they stand on `main`). A migration that adds a `NOT NULL` column without a default, or a constraint that existing rows break, then fails in the check and not on the founder's development data. After step 2 the integrity check is run and must report zero.

`db/schema.sql` is also the reviewer's instrument: the focused migration review compares it with section 4 of this document, constraint by constraint.

### 9.3 Changing the schema once data exists — short guidance

Stage A's data is fictional, but conversations and evaluation records are kept until the founder removes them (NFR-022), so the habits start now.

1. **Add, do not alter.** A new column is nullable, or has a constant default (PostgreSQL then records the default without rewriting the table). Example: `has_allergy_statement` arrives after first-slice orders exist. The migration adds it as `boolean NOT NULL DEFAULT false` — `false` is true of every existing order, since no free text could reach them — and in the same file removes the default (`ALTER TABLE orders ALTER COLUMN has_allergy_statement DROP DEFAULT`), so that from then on a statement that creates an order must say which it is (section 2, Defaults).
2. **A rule for new rows first.** A constraint that old rows may not satisfy is added `NOT VALID` — enforced for every new and changed row, not checked against old ones — and validated later, if ever. Example: DM-11.
3. **Never rewrite an order.** No migration changes the copied columns of `orders`, `order_lines`, `order_line_options` or any history row (BR-032). A new fact about old orders is a new nullable column whose absence means "not recorded then".
4. **Change a list or a limit by replacing its `CHECK`** in one migration — in every table that stores the value (section 2: a note's limit is on cart, review and order lines); widen before the code uses a new value, narrow only after no row holds the old one.
5. **Rename and drop in two steps**, in two releases: stop using, then remove.
6. **Separate structure from backfill.** A migration that changes many rows is its own file, after the structural one.
7. Take a dump before applying any migration to the development server after A3 (ADR-0004, disadvantage 4).

Every migration gets the workflow's focused migration review.

### 9.4 Initialisation and reference data

Three kinds of starting data, three routes:

| Data | Route | Why |
|---|---|---|
| Rows the code depends on and that are the same in every database: the four `dietary_labels`, the one `product_settings` row | **Migration** | They are part of what the schema means; a database without them is not at that version |
| The reference restaurant: its row, settings, opening periods, menu, revision 1 with its price list (section 4.4), and its `order_counters` row | **A founder command — the loader — through the engine**, reading a data file kept in the repository | It is content, and it changes (REQ-001 is loaded in stages; REQ-084 times it). The reset must be able to restore it (NFR-022.1), so a loader must exist anyway; a migration would be a second copy that cannot be re-run. Going through the engine applies the same validation as any change and writes revision 1 of the change history |
| The second restaurant; test carts and orders | **Test fixtures**, calling the same loader with a second data file and the engine's ordinary commands | ADR-0007: the fixture "cannot hold what the rules would refuse" |

The loader is the only code that creates a restaurant (ADR-0007's list of what is not built: no other way to create one). On its own it refuses to load a restaurant whose `code` already exists; writing an existing restaurant's settings and menu again happens only inside the reset (section 6.8).

**Creating a database**, each step one command recorded in `AGENTS.md` (architecture §8.5): start the servers; `dbmate` applies every migration; the loader loads the reference restaurant. The test run does the same against the test server at its start, with both data files, and empties and reloads between tests (section 9.6).

### 9.5 The guard against destroying the wrong database

*Changed 2026-12-13 by ADR-0013 (owner-approved): each server has three roles. The guard's credentials check accepts the test runtime role and the test migrator role and no other; a connection as `postgres` or as a development role is refused.*

The owner's direction on ADR-0004: "Verify database identity and credentials in addition to the port before allowing destructive test operations." A *destructive test operation* is anything in the test run or the migration check that drops or creates a database, or empties tables.

**What makes the two servers tell themselves apart.** The Compose file gives each server its own database name and its own role name as well as its own password and port — for example `restaurant_dev` / `restaurant_dev` on 5432 and `restaurant_test` / `restaurant_test` on 5433 (the names are the foundations task's; that they differ, and that the test names are recognisable, is the requirement). ADR-0004's sketch sets only passwords, which would leave both servers with the same default names; the sketch is marked illustrative, and this is an addition to it, not a change (finding F-4).

**The guard** is one function that every destructive test operation calls first. It refuses unless all of these hold, and says which one failed:

| Check | How | Catches |
|---|---|---|
| **Port** | The connection setting names host `127.0.0.1` and port `5433` | A test setting pointed at the development server. Checked on the setting, because inside the container both servers listen on 5432 and report that |
| **Identity** | `SELECT current_database()` returns a name with the test prefix | The right server but a wrong database; a development database reachable through a mistaken port mapping |
| **Credentials** | `SELECT session_user` returns the test role | A connection made with the development role. The development server has no test role, so test credentials cannot open it at all |

Around it:

- Tests read only their own setting, never the application's (ADR-0004, arrangement item 4). dbmate reads `DATABASE_URL` unless told otherwise, so every dbmate call in the migration check names the test setting explicitly (its `--env` or `--url` option).
- The migration check's scratch databases carry the test prefix, so the same guard covers creating and dropping them.
- The guard is itself tested, without touching any data: given a development port, a wrong database name, or a wrong role, it refuses.
- The founder's reset is not a test operation and does not use this guard; it is a deliberate command against the development database. `ASSUMPTION`, for the architecture: it states the database name and the counts it will remove, and asks for confirmation.
- **The guard checks the connection that will do the damage.** It runs its three checks on the very connection — or with the very setting — that the destructive statement is then sent on. A guard that inspects one setting while the cleanup uses another proves nothing. (Added in the line-by-line review.)

### 9.6 Database test isolation

**The problem.** Integration tests share one database. A test must not see rows another test left, must not hang on a lock another test forgot, and must be able to commit — because much of what is tested here only happens at commit.

1. **Where.** Only the test server, behind the guard of section 9.5. One database for the whole run, built at the start by applying every migration — never copied from the development database and never loaded from `db/schema.sql`, so that the migrations themselves are what every test runs on.
2. **Tests commit.** The common shortcut — wrap each test in a transaction and roll it back at the end — is *not* used for tests of the engine. Three things under test exist only at commit or across connections: the deferred reference of section 4.8 is checked at commit; locks are released at commit; and a second connection sees only what was committed, which every concurrency test of section 6.12 depends on. A rolled-back wrapper would hide all three and still pass.
3. **Between tests: empty, then reload.** Before each test, every table the migrations created is emptied and both fixture restaurants are loaded again through the loader (section 9.4).
   - The list of tables is read from the database's own catalogue, not written out in test code, so a table added by a later migration cannot be forgotten. Three exclusions, by name: `schema_migrations` (dbmate's record of what has been applied — emptying it would make the next step apply every migration again), and the two tables whose rows a migration creates: `dietary_labels` is left alone, and `product_settings`, once it exists, has its one row set back to its default values.
   - One `TRUNCATE … RESTART IDENTITY` names all the listed tables together, so that the references between them do not object, and identifiers start again at 1, which keeps failures readable and runs repeatable. A test may still not assume a particular identifier.
   - *The cost* is a few milliseconds per test for twenty-odd small tables and a small menu (ESTIMATE). *Revisit when* the suite is slow enough to matter: the next step is one database per test worker, each with the test prefix so that the same guard covers it. Not built now.
4. **Nothing left behind.** `TRUNCATE` needs the strongest lock on every table, so a single transaction left open by the previous test would make the next one wait for ever. The cleanup therefore runs with a lock timeout of a few seconds, and when it fails it lists the sessions that still hold a transaction (from `pg_stat_activity`) — a hang becomes a failure with a name. Every test that opens its own connections closes them, on failure as well as on success.
5. **One at a time.** Tests that use the database run one after another. Nothing at this size needs parallel workers.
6. **The second restaurant is always present** (ADR-0007, condition 1): loading both fixtures is part of step 3, not a choice a test makes.
7. **The clock.** A test that needs a particular time sets the product's clock through the founder command (available from the A2 widening); the cleanup of step 3 sets it back. No test changes the server's real clock or relies on the wall-clock time of the run.
8. **Direct SQL in a test** has exactly three uses: the cleanup above; proving a constraint by trying to break it (ADR-0008: "the constraint alone refuses a second order inserted directly"); and holding or observing locks in the concurrency tests. Arranging data goes through the loader and the engine's commands, so that a fixture "cannot hold what the rules would refuse" (ADR-0007).
9. **The same kind of role as the application.** Tests connect as the application will — the test server's runtime role (ADR-0013; clean-up and the migration check connect as its migrator) — so that every constraint and the trigger are proven under the conditions they will run in.
10. **The migration check** (section 9.2) creates and drops scratch databases of its own under the same guard. It never uses the test run's database.

## 10. Personal and sensitive data, retention and deletion

### 10.1 What is stored, and what protects it in Stage A

**What is stored.**

| Data | Where | Nature in Stage A |
|---|---|---|
| Name, phone number | `carts`, `cart_reviews`, `orders` | Made up, by rule (NFR-020.2; BR-030) |
| Allergy declaration, notes, over-limit texts | `carts`, `cart_lines`, `cart_unresolved_allergy_texts`, and their review and order copies | Free text that in real use would be health information; in Stage A fictional, or a consenting volunteer's (NFR-020.4) |
| Holder key | `carts` | A fingerprint of a random token; identifies a browser, not a person |
| Conversations and AI usage | Section 11 | As NFR-022 |

No payment detail is stored anywhere (REQ-030.2); no email or address column exists (REQ-020.1).

**Protection in Stage A** is the isolation of NFR-033 — both database servers reachable only from the founder's machine (ADR-0004) — plus the holder key being stored as a fingerprint (section 10.2). There is no column-level encryption and no restricted database role (section 10.5); both belong to Stage C's "protection, retention and deletion of real customers' data" (requirements §7). **Inside the founder's machine nothing restricts who reads a name, a phone number or an allergy statement** (section 10.3). That is acceptable only because the data is fictional or a consenting volunteer's. This model must not be read as fit for real customer data.

### 10.2 The browser token and its fingerprint (DM-6)

**What ADR-0009 already fixes.** The token is "at least 128 random bits from the operating system's secure source" (rule 1); it "never appears in an address, in the page, or in a log line" (rule 3); the engine never sees it — the adapters hand over "an opaque *holder key*" (rule 4); and "whether the database keeps the token or a one-way fingerprint of it is `docs/data-model.md`'s choice" (rule 3). The choice made here: the fingerprint. `carts.holder_key` is the SHA-256 hash of the token, written as 64 lowercase hexadecimal characters. A *hash* turns any input into a fixed-length value from which the input cannot practically be worked back.

| Question | Answer |
|---|---|
| **Where is it computed?** | In the adapters, by one shared function that the web and the conversation adapter both call, immediately after the cookie is read. The token goes no further: not to the engine, not into any SQL statement, not into a log. The input is the token's bytes exactly as the cookie carries them (the encoding is `docs/api.md`'s); the output is lowercase hexadecimal |
| **How is it compared?** | By equality, in SQL, through the index `carts_one_open_per_holder`. This is why the hash must give the same output for the same token every time |
| **Why no salt, and no slow password hash?** | Password hashing defends against a weakness a random token does not have. People choose guessable passwords, so a password hash is made *slow* (to make each guess expensive) and given a per-password *salt* (so that one prepared table of common passwords does not work on every row). A token of 128 random bits cannot be guessed: there are about 3.4 × 10³⁸ of them, and at a trillion guesses a second the expected search is of the order of 10¹⁸ years. Making each guess slower adds nothing to that, and there is no table of common tokens. A per-row salt would also break the lookup — the adapter would need the row's salt before it had found the row |
| **A secret key mixed in** (a keyed hash, or "pepper")? | It would mean that a stolen copy of the database could not even be used to *test* a guessed token. With 128 random bits there is no guess worth testing. Its cost is a secret to keep, and changing that secret orphans every open cart. Not proposed. It becomes necessary the day a holder key is derived from something guessable, such as a telephone number (section 12) |
| **What does it rest on?** | On the token really being 128 random bits from the operating system's secure source. That is the adapter's obligation (ADR-0009, rule 1); if the token were weak, its fingerprint would be as weak |
| **What does a copy of the database expose?** | Fingerprints — which cannot be turned back into a cookie, so nobody holding the copy can act as that browser. But the same fingerprint is on every cart and order of one browser, so the copy still shows which orders belong together. And it shows everything else as stored: names, phone numbers, allergy text. The fingerprint protects the *session*; it does not protect the *data* |
| **Does the comparison need to take constant time?** | No. That precaution matters when an attacker can learn how many leading characters of a secret matched. Here the compared value is the hash of whatever the attacker sent; to steer it they would have to choose a hash output, which is the thing a hash prevents |
| **May the fingerprint be logged?** | No. The token never is (ADR-0009, rule 3). The fingerprint is not a secret in the same way, but it is a stable name for one browser, and in a log it would tie lines to carts. Logs name the cart, the order and the request instead (section 10.4) |
| **What does the database check?** | The format only: `CHECK (holder_key ~ '^[0-9a-f]{64}$')` proves the column holds 64 hexadecimal characters, not that anything was hashed. *Test (for the first slice):* after a request made with a known token, the stored key equals the SHA-256 of that token, and the token itself is found in no text column of any table and in no log line |

**Verified against an outside source.** The OWASP Session Management Cheat Sheet asks for session identifiers with "at least 64 bits of entropy", and for a self-built one "a cryptographically secure pseudorandom number generator (CSPRNG) with a size of at least 128 bits" — ADR-0009's figure; says "if read-only disclosure of the store is in your threat model, store a one-way verifier instead", naming "the full SHA-256 hash of the verifier" — this section's choice; and "do not log raw session IDs" (section 14). The properties of SHA-256 itself are stated from general knowledge.

### 10.3 Allergy information — where it is, who can read it, how long it is kept, how it is deleted

In real use an allergy statement is information about a person's health. In Stage A it is fictional or a consenting volunteer's (NFR-020.4), and **none of it exists in the first slice**: every free-text field arrives together in the next slice (architecture §5).

**Where each kind is stored.**

| Kind | Entered by the diner | Working copy | Fixed copies | Arrives |
|---|---|---|---|---|
| The allergy declaration (REQ-035; REQ-056) | In the cart view; from A3 also by the explicit means in the chat | `carts.allergy_declaration` | `cart_reviews.allergy_declaration` in every review built while it stood; `orders.allergy_declaration` | Next slice |
| A note that is an allergy statement (REQ-033) | As the note on a line | `cart_lines.note`, with `note_is_allergy_statement` | `cart_review_lines.note`; `order_lines.note` | Next slice |
| A text over the limit (REQ-036) | As a declaration or note that is too long | `cart_unresolved_allergy_texts.entered_text` | None — a cart holding one cannot be confirmed (REQ-036.6) | Next slice |
| A statement said in conversation (REQ-055) | As a chat message | The stored message itself (section 11) | Attached to the cart by reference; copied to the review and the order | A3 |
| That staff read the statements (REQ-074) | — | — | `orders.allergy_reviewed_at` | Next slice |

**Who can read it in Stage A.** There is no sign-in (NFR-033), so "who" is decided by where a person or program is, not by who they are.

| Who | What they can read | By what means | What limits it |
|---|---|---|---|
| The diner's own browser | The declaration and notes of its own cart, its own reviews and its own orders | The cookie (ADR-0009, rule 5) | Another browser asking for the same cart or order gets "not found" (ADR-0009, rules 5 and 6; NFR-022.2) |
| Anyone who can open the dashboard | Every statement on every *order* (REQ-073) — not carts, not reviews that were never confirmed, not conversations (NFR-022.2) | The dashboard has no sign-in (ADR-0009, rule 7) | It is served only on the founder's machine, and never to the phone in phone-check mode (architecture §8.3) |
| The founder | Everything | Founder commands, a SQL prompt, a dump | — |
| Any program on the founder's Mac that can read the `.env` file | Everything | The database password; the role is a superuser (section 10.5) | Nothing inside the database |
| An AI provider (A3) | What the conversation adapter sends | The provider's API | Section 10.4; `docs/ai-design.md` |
| Anyone else | Nothing | — | Both database ports and the application are bound to the machine itself (ADR-0004; NFR-033) |

**How long it is kept.** Until the founder removes it (NFR-022); nothing expires on a timer; and no longer than 90 days after A5 is accepted (NFR-022.3). Three things a reader might not expect:

1. **Wording a diner withdrew stays in earlier reviews.** Changing or removing a declaration or a note changes the cart. Every review built before that keeps the earlier wording, because a review "is never altered" (ADR-0008, rule 3), and superseded reviews are not pruned — no requirement asks for it. They go with the reset or the participant's deletion. Whether to prune unconfirmed reviews sooner is a question for real data (Stage C).
2. **An over-limit text is deleted the moment it is resolved or withdrawn** (REQ-036.3) — a real `DELETE`, not a mark.
3. **"Deleted" means: no longer retrievable through the product or by a query** — which is what NFR-022.4 asks ("can no longer be retrieved (NFR-030.3)", that is, by order number or conversation). It does not mean scrubbed from the disk. PostgreSQL leaves a deleted row's bytes in the table's file until its housekeeping reuses the space, keeps recent changes in its write-ahead log for a time, and a dump taken earlier still contains the row. (How PostgreSQL stores deleted rows is stated from general knowledge.) In Stage A this is a stated limit, and dumps come under the 90-day rule by procedure.

**How each copy is deleted.**

| Event | What it removes |
|---|---|
| The diner changes or removes a declaration or note before confirming (REQ-035.5, REQ-033.5) | The cart's copy. Earlier reviews keep theirs (point 1) |
| An over-limit text is resolved or withdrawn | Its row |
| After confirmation | Nothing can be changed, by anyone (BR-032) |
| A trial participant's request (NFR-022.4) | Every copy for that holder key, in one transaction (section 6.8): the carts, their lines and unresolved texts; every review with its lines; the orders with their lines and history; from A3 the conversations and messages. A quotation in a report is taken out by hand; counts stay |
| The reset (NFR-022.1) | Every copy, for everyone |
| Not reachable by any command | Dumps taken earlier; reports already produced; the database container's log, if a value ever reached it (section 10.4). These are for the trial procedure, under the same 90 days |

### 10.4 Keeping sensitive values out of logs and out of AI traces

**The values:** the contact name and phone number; the allergy declaration; every line note (any note may be an allergy statement that BR-047's list of terms missed); over-limit texts; the text of conversation messages; the browser token; the holder key.

**Rules that belong to this document — the database's side.**

| # | Rule | Why |
|---|---|---|
| D-1 | These values are stored only in the columns named in sections 10.1 and 10.3. No table has a "raw request", "debug" or free-form JSON column that could hold a second copy | A copy nobody listed is a copy the deletion commands miss |
| D-2 | A value reaches SQL only as a parameter (ADR-0005, rule 2) | Besides its first purpose, this keeps values out of the statement *text*, which PostgreSQL writes to its log when a statement fails |
| D-3 | The database server's own log must not receive them. With PostgreSQL 18's defaults: statements are not logged (`log_statement` is `none`); a failing statement's text is logged, but its parameters are not (`log_parameter_max_length_on_error` is 0). **One default does leak:** the error's `DETAIL` line is logged, and for a refused row that line repeats the row's values. A cart write refused by a `CHECK` could therefore put a name, a phone number and allergy text into the container's log. *Recommended to the foundations task:* run both servers with `log_error_verbosity = terse`, which "excludes the logging of `DETAIL`, `HINT`, `QUERY`, and `CONTEXT`"; the application still receives the full error. And never switch on, for the development server: `log_statement` other than `none`, `log_min_duration_statement`, or `log_parameter_max_length_on_error` — each writes parameter values | The container's log is outside every deletion command. (That a constraint error's `DETAIL` repeats the row is general knowledge, not on the pages read; the settings and their defaults are verified — section 14) |
| D-4 | A message raised by the database's own code carries identifiers and status names only. The one such message (section 4.8) names the order's identifier and two statuses | The message travels to the application's log |

**Rules handed to the architecture (§8.3 security, §8.6 observability) — the application's logs.** This document states the boundary; the architecture owns the rules.

| # | Rule |
|---|---|
| A-1 | No log line contains one of the values above. A line identifies what it is about by request, cart, review, order or conversation identifier |
| A-2 | A database error is logged as its error code, the constraint's name and the table — never the driver's detail text, which repeats the refused row |
| A-3 | Request and response bodies are not logged. A validation message names the field, not what was typed |
| A-4 | Neither the token nor the holder key is logged (ADR-0009, rule 3; section 10.2) |
| A-5 | *A test:* a run enters a recognisable marker in every sensitive field, provokes a refused write, and then searches the application's log and the database server's log for the markers — expected: none |

**Rules handed to `docs/ai-design.md` — prompts and traces.** A *trace* is a stored record of what was sent to a model and what came back.

| # | Rule |
|---|---|
| T-1 | Never in a prompt, a tool result or a trace: the token; the holder key; anything from another browser's cart, order or conversation; anything of another restaurant |
| T-2 | The contact name and phone number are not sent to a provider unless the AI design names the requirement that needs the *model* to see them. (A read-back presents the review, REQ-050; whether the adapter or the model renders the contact details is that document's decision) |
| T-3 | The diner's own messages go to the provider — that is what a conversation is — including any allergy statement in them. The declaration and notes entered in the *cart view* go to a provider only if a named requirement needs the model to see the words. (REQ-056.6 needs the assistant to know a declaration exists; whether it needs the wording is that document's decision) |
| T-4 | A trace is a record like any other: rows in PostgreSQL through an engine command (section 11, rule 1), removed by the reset and by a participant's deletion, and inside NFR-022.3's 90 days. Not a file on disk, and not a third-party tracing service, without a decision record |
| T-5 | What the provider itself keeps is governed by its terms — the provider's decision record (Group 4), not this document |

Stage A holds no real person's details (NFR-020). These rules are the habit to have before it does, not a response to an exposure.

### 10.5 Database credentials and privileges

*Changed 2026-12-13 by ADR-0013 (owner-approved): Stage A has three roles — `postgres` for bootstrap, `app_migrator` owning the schema, `app_runtime` for the application — under the rules of ADR-0013. This replaces "What Stage A has" and the recommendation below, which are kept as the record of what was first approved. Under it: the first bullet of "What this does not protect" no longer applies to the application; "access rights cannot carry a rule" no longer holds — `app_runtime` has no right to change an order's fixed copy (finding F-8 is closed for the application); and the table of rights at the end of this section is what the migrations grant, with its last row being `app_migrator`, which also runs the loader.*

**What Stage A has.** ADR-0004, arrangement item 5: "The application connects as the image's one built-in user, a superuser. That is accepted in Stage A — one founder, fictional data, loopback only; a separate role with fewer rights is decided with hosting (Group 5)." A *superuser* is a database role that no access rule applies to. So, on each of the two servers, one role does everything: the application, dbmate, the founder's commands, the founder's SQL prompt and — on the test server — the tests. Its password is in the local `.env` file.

**The boundaries that do exist.**

| Boundary | Enforced by |
|---|---|
| The network cannot reach either database | Ports published on the machine's own address only (ADR-0004, item 2; NFR-033) |
| A test run cannot reach development data | A different server, port, password, database name and role name; the guard of section 9.5 |
| An adapter cannot issue SQL | The import rule of ADR-0002 (rule 3) and ADR-0005 (rule 1) — in the code, not in the database |

**What this does not protect — said plainly.**

- **Nothing in the database limits the application.** It may drop or alter a table, empty one, delete orders, switch off a trigger, or switch off every foreign-key check for its session (the setting `session_replication_role`: "setting this parameter to `replica` also disables all foreign key checks"). No engine statement does any of this; that is a property of the code and its reviews, not of the database.
- **Access rights cannot carry a rule.** "Order lines are never updated" (BR-032) cannot be made a privilege while the application is a superuser (finding F-8).
- **Constraints and the trigger do still bind it** in every ordinary statement — which is why this document puts its rules there. Tests run as the same role (section 9.6, point 9), so this is proven and not assumed.
- **One file is everything.** Any program or person able to read `.env` has full control of both databases.
- **No record of who did what** at a SQL prompt.

**Would a separate, non-superuser application role be simple enough to add now?** The owner asked for the comparison.

| | Keep the superuser (as accepted) | Add an application role now |
|---|---|---|
| What must be built | Nothing | The role, created outside the migrations because it has a password (a set-up command or the container's first-start script); `GRANT` statements in every migration that creates a table; a second connection setting — dbmate and the founder's deletions as the owner, the application as the new role; the guard of section 9.5 taught two test role names; tests run as the application role and clean up as the owner. ESTIMATE: 2–4 founder hours in the foundations slice, and a second credential from then on |
| What it adds in Stage A | — | The application could not change the schema, empty a table, or switch off the trigger or the foreign keys. Column-level rights could make an order's copies unchangeable (F-8, DM-14). A forgotten `GRANT` would fail a test now instead of at hosting |
| What it does not add | — | Protection from anything that can read `.env`: both passwords would be in it. Any confidentiality for the data |
| Decision record | ADR-0004 item 5, unchanged | A refinement of ADR-0004 item 5, which says the role "is decided with hosting (Group 5)" |
| Cost of doing it later instead | — | One migration of `GRANT`s and one changed setting. No data is moved or rewritten |

**Recommendation as first approved, since replaced by ADR-0013: keep ADR-0004 item 5 as accepted; do not add the role in Stage A** (DM-15). What a restricted role guards against in Stage A is a defect in the application, and the rules that matter most are already held by constraints and, if DM-13 is accepted, the trigger — which bind a superuser too. The role is cheap to add later because it changes no data. And it would reopen an accepted record for a small Stage A gain. *The other view, fairly put:* it is a few hours, it is the habit production will need, and it would close F-8 by declaration instead of by convention; if the owner prefers it, the amendment is drafted in section 15 (C-14).

**Three things done now so that the later step stays mechanical.**

1. Migrations use nothing that only a superuser may do — no extension, no server-side program — so that an ordinary owner role can run them unchanged.
2. The application issues no statement that changes the schema, and never sets `session_replication_role` or disables a trigger. A review rule now; a privilege later.
3. The rights the application will need are already known from section 6.3, and are written down here as the starting point for Group 5 — nothing is built:

| Table group | The application reads | Inserts | Updates | Deletes |
|---|---|---|---|---|
| Menu, settings, change history | Yes | Through founder commands only | Through founder commands only | Opening periods, through a founder command |
| Carts, lines, options, unresolved texts | Yes | Yes | `carts`, `cart_lines` | Lines, options, unresolved texts |
| Reviews | Yes | Yes | Never | Never |
| `orders` | Yes | Yes | Only `status`, `confirmed_pickup_at`, `allergy_reviewed_at` | Never |
| Order lines, options, history | Yes | Yes | Never | Never |
| `order_counters` | Yes | Loader only | Yes | Never |
| Everything, for the reset and a participant's deletion | — | — | — | A separate, more privileged founder role |

### 10.6 Retention and deletion

**Retention.** Carts, orders and their records are kept until the founder removes them (NFR-022); nothing expires on a timer, and a cart has no server-side lifetime (ADR-0009, rule 1). No Stage A record outlives 90 days after A5 (NFR-022.3): the founder's reset is how. Database dumps taken before upgrades (ADR-0004) contain the same data and fall under the same limit — a point for the trial procedure, since no table can enforce it.

**Deletion.** Two commands, both real deletions (section 6.8):

- **Reset** (NFR-022.1): no carts, reviews, orders or conversations; the menu and settings as in the reference data.
- **A participant's request** (NFR-022.4): that participant's conversations and "the orders made from them", with their carts, reviews, lines and history. The participant is identified by the holder key of the private window they used (ADR-0009, rule 9) and their conversations. Afterwards the records "can no longer be retrieved"; reports keep their counts. The order numbers are not reused.

This is the one exception to BR-032, as that rule itself states.

**What may be sent to an AI provider** is `docs/ai-design.md`'s to specify, within rules T-1 to T-5 of section 10.4.

## 11. Conversation, AI-usage and evaluation records — outline

**To be completed with `docs/ai-design.md`.** Nothing below is a table definition, and the names in the diagram are placeholders. It records what the approved requirements already fix, so that the AI design starts from them; the provider, the conversation design and the shape of a "turn" are open (Group 4). None of these tables is created before A3.

**The boundary between the two documents.**

| This document decides | `docs/ai-design.md` decides |
|---|---|
| Which records are tables; their keys, references and constraints; which restaurant owns them | What a "turn" is; what a conversation consists of |
| How long they are kept, who can read them, and how the reset and a participant's deletion remove them (section 10) | What text is sent to a provider and what comes back; prompts; the provider and model |
| Which locks any command that writes them takes, and where it sits in the lock order (section 6.10) | What is measured, and what an evaluation run records |
| What must never be written to them, or to a log (section 10.4) | What a trace contains, within those limits |

**Five rules from the data side that the AI design starts from.**

1. **One database.** Conversation, usage, evaluation and any trace records are rows in PostgreSQL, stored through engine commands (ADR-0002, rule 2). A tracing service, a vector store or a folder of transcript files is a second datastore or a new vendor, and needs a decision record first (workflow, ADR triggers).
2. **Every new writing command gets a row in the lock table of section 6.10 before it is built.** In particular: a command that stores a record referring to a cart either takes that cart's lock first, like every cart command, or takes no other lock at all — its reference check can briefly wait for a cart command, and it must hold nothing that command could want. And the table-lock list of the reset and of a participant's deletion (section 6.8) gains the conversations table, so that a deletion cannot run beside a message being stored for the same participant.
3. **Everything can be deleted for one participant.** Every record added must be reachable from a conversation or a holder key, so that NFR-022.4's deletion finds it. A record of a diner's words that cannot be tied to its conversation cannot be deleted on request, and must not exist.
4. **Verbatim means verbatim.** NFR-030.2 keeps "each diner message"; REQ-055 keeps an allergy statement "exactly as typed". The stored message is what the diner typed — which the next rule complicates.
5. **A card number typed into the chat is a conflict the requirements leave open** (finding F-10): REQ-030 says "no payment details shall be taken anywhere", and NFR-030.2 keeps every diner message in order. Whether such a message is stored as typed, stored with the digits masked, or not stored is not decided anywhere. It is for `business-analyst` and `ai-architect` before A3; this outline assumes nothing.

```mermaid
erDiagram
    restaurants ||--o{ conversations : "owns"
    carts ||--o{ conversations : "is built in"
    conversations ||--|{ conversation_messages : "consists of"
    conversations ||--o{ conversation_handovers : "had"
    conversations ||--o{ conversation_cart_attempts : "proposed"
    conversations ||--o{ ai_usage_records : "cost"
    cart_reviews ||--o{ conversation_messages : "was read back in"
    carts ||--o{ cart_attached_allergy_statements : "carries"
    evaluation_runs ||--o{ conversations : "produced"
```

| Record | Already fixed by | Constraints that follow |
|---|---|---|
| **Conversation** | BR-054; REQ-082; NFR-030.2; ADR-0007 | Owned by a restaurant; tied to the holder key and the cart it acts on. Outcome is exactly one of five values, absent while in progress. Marked with the provider kind — real or simulated (REQ-085.4). Stored through engine commands, kept as given (ADR-0002, rule 2) |
| **Message** | BR-053; NFR-030.2; REQ-055 | Diner messages and assistant replies in order — by a sequence number within the conversation, not by time (section 2) — with times. A diner message is 1 to 500 characters, kept verbatim; at most 40 per conversation. A re-sent message must not be acted on twice (ADR-0008, flagged to `ai-architect`): if the answer is a client-supplied message key, it is a unique column here |
| **Read-back** | REQ-050; ADR-0008 | A read-back *is* a `cart_reviews` row; no second record of "the cart as read". The message that presented it refers to it. From A3 an order confirmed in chat also names the confirming message |
| **Cart change attempted** | NFR-030.2 | Each change the conversation proposed, and whether the ordering rules applied or refused it |
| **Handover** | REQ-082; BR-052 | Reason from BR-052's fixed list; a conversation may have several; counted even when the outcome is "finished in cart" (REQ-082.7) |
| **Allergy statement said in conversation** | REQ-055; BR-047; REQ-073.4 | The whole diner message, verbatim, attached to the cart — a reference to the message, not a second copy of its text — and copied to the review and the order like every other statement; `has_allergy_statement` then counts it. Never removed by the assistant (REQ-055.5) |
| **AI usage** | REQ-083; REQ-085.1; NFR-023 | Per turn: the quantities the provider charges for, and the cost at published prices with their date. Cost is `numeric`, in dollars with fractions of a cent — not `_cents`. On the simulated provider: cost 0, marked as such |
| **Evaluation run** | REQ-080; REQ-085.4; NFR-022.1 | Conversations and orders of a run are marked with it (REQ-080.4) — a nullable reference added to `orders` at A3. Reports already produced survive a reset, so they are not rows the reset deletes |
| **Product-wide AI settings** | NFR-023; NFR-031; ADR-0007 | Provider selection, "AI unavailable" switch and daily ceiling join `product_settings` |

Three questions this outline leaves for `ai-architect`: which day "the day's measured AI cost" means when the ceiling is product-wide and time zones belong to restaurants (NFR-023); how evaluation orders are kept from sounding reminders indefinitely on an open dashboard (open-questions Q-025, closing note); and whether embeddings are needed at all — no approved requirement asks for them, and none is modelled.

## 12. Later capabilities left possible (NFR-032)

Nothing is built, stored or configured for any of these.

- **Availability of an individual modifier option.** Options are rows of their own (`modifier_options`), and carts, reviews and orders refer to them by identifier. Later, an availability column would be added to that table, a row to `modifier_option_versions` when it changes, and one check to the place that validates a selection. Carts, orders, the change history and both interfaces would not be redone.
- **Ordering and tracking by SMS, WhatsApp and voice.** A cart is found by `(restaurant_id, holder_key)`, and the key is opaque text the engine stores as given: it is not a cookie and nothing in the schema says "browser". A messaging or voice adapter would supply its own key — a fingerprint of the sender's number or of the call — and `interface` would gain a value. (That fingerprint would have to be a *keyed* one: a plain hash of a ten-digit telephone number can be undone by hashing all ten billion numbers, which a random browser token is immune to — section 10.2.) Carts, reviews, the confirmation mechanism, orders and history would not be redone.
- **Staff authentication.** Every status change is a row in `order_status_events` with an `actor`. Later, a staff table and a nullable reference from that row would be added, and `actor`'s fixed value "staff" would be joined by an identity. Orders, their history so far and the state machine would not be redone.

## 13. Assumptions, questions and findings

### 13.1 For the owner, or for the document named — DM-1 to DM-18

None is written into a task yet. DM-1 to DM-12 are logged in `docs/open-questions.md` as Q-026; DM-13 to DM-18 are new in this revision and are to be logged there by the main session. **Decided, 2026-12-13:** the owner approved this document, and with it the recommended option of every row below. Where a row says "open until this document is approved", it is now settled as recommended. The owner named these explicitly: DM-1, DM-2, DM-5, DM-6, DM-11 with AS-1 option (a), DM-13, DM-14 option (a), DM-15 option (a), DM-16, DM-17 and DM-18. Rows addressed to another document (DM-3, DM-5's ceiling, DM-18) are still to be carried into that document.

| ID | Question or assumption | Options | Recommendation |
|---|---|---|---|
| DM-1 | **Do order numbers restart after a reset?** NFR-022.1 says a reset leaves "no carts, orders or conversations" and that "evaluation reports already produced are unaffected" | (a) Numbers continue: the counter survives the reset. (b) Numbers restart | **(a).** A number quoted in an earlier report then never comes to mean a different order. Cost: after many resets the demonstration's numbers are larger. *Agreed in principle, 2026-12-13; open until this document is approved* |
| DM-2 | **The first order number.** BR-031 gives only "unique, at most 6 characters" | (a) 1. (b) 1001, so every number has four digits, as in the records' examples ("order 1042") | **(b)**, as a value in the reference data file — not schema; changed in a minute. *Agreed in principle, 2026-12-13; open until this document is approved* |
| DM-3 | **The settable clock is a running clock, product-wide, stored as an offset from the database server's time**, and read once per command after its locks are held (NFR-031; ADR-0007's product-wide assumption) | (a) As stated. (b) A frozen clock that stands still until changed. (c) The application's own time as the base | **(a).** Reminders and the overdue mark need time to pass (NFR-031.2); one time source for the application and the founder's terminal commands. For `software-architect` to confirm in architecture §8.1 |
| DM-4 | **A scheduled pickup time (‡, A4) is stored as an exact moment.** A cart left overnight with "6:30 pm" then holds yesterday's 6:30 pm, which is no longer eligible, and the diner chooses again | (a) As stated. (b) Store the time of day and reinterpret it as today's | **(a).** (b) would have the product move a diner's choice to another day unasked |
| DM-5 | **An over-limit allergy text is stored whole so that it survives a reload (REQ-036.2), and the requirements set no upper bound on it.** Two sub-points: the bound, and that the line an over-limit *note* was typed against is not recorded | (a) `docs/api.md` sets a transport ceiling — proposed 10,000 characters; above it the request is refused whole, nothing stored. (b) No ceiling | **(a)**, through `business-analyst` if the owner sees it as a rule rather than a technical limit. The line is not recorded: the mark and the text are what REQ-036 requires. *Agreed in principle, 2026-12-13, as a transport limit; open until this document is approved.* The `CHECK` in section 4.5 keeps only its lower bound until then |
| DM-6 | **The database stores a SHA-256 fingerprint of the cookie's token, computed by the adapter**, not the token (ADR-0009, rule 3 leaves the choice here) | (a) Fingerprint. (b) The token itself | **(a).** One hash call; a database dump then contains nothing that works as a cookie. `docs/api.md` and the foundations task carry it. The strategy is examined in section 10.2. *Agreed in principle, 2026-12-13; open until this document is approved* |
| DM-7 | **Dietary labels are one product-wide list, seeded by migration.** ADR-0007's product-wide assumption names the allergy terms and reason lists, not the labels, though its Consequences, item 8, treats labels as fixed for now | (a) Product-wide. (b) Each restaurant's own, loaded with its menu | **(a)**; changing the list is a migration |
| DM-8 | **Some product-wide lists are not stored as data at all:** the allergy terms (BR-047), the reason lists (BR-041, BR-046 — codes in a `CHECK`), the preparation times (BR-026), the escalation timings (BR-045). They are constants in the engine or the schema; changing one is a reviewed change, not a founder command. NFR-031 does not list any of them as a condition to produce on demand | (a) As stated. (b) Tables the founder can edit | **(a)** |
| DM-9 | **Menus are presented in the order they were loaded**; there is no column to reorder categories, items, groups or options, and a shared group appears in the same position on every item that offers it | (a) As stated. (b) Position columns | **(a)** until a requirement asks for reordering (menu management, Stage C) |
| DM-10 | **A menu item is never deleted outside a reset**; taking a dish off is marking it unavailable, which REQ-004.1 shows to the diner as "Unavailable" | (a) As stated. (b) A "removed from the menu" state that hides it | **(a)**; (b) would be a new requirement |
| DM-11 | **Contact details on first-slice orders (architecture AS-1, still open).** The model works under each option: the columns are nullable and paired. *(a) neither:* the columns arrive with the next slice; from then a `CHECK` "contact details present" is added `NOT VALID`, so new orders must have them and first-slice orders stay as they were. *(b) both:* the columns are `NOT NULL` from the first migration. *(c) phone only:* phone as in (b), name as in (a), and the pairing `CHECK` is dropped | — | No preference from the data model; (a) and (b) are equally clean, (c) is the least tidy. *The owner agreed in principle with option (a) for AS-1 on 2026-12-13; AS-1 stays open (Q-024) until this document is approved.* Section 9.1's mapping is written for (a) |
| DM-12 | **A reset also restores the restaurant's settings and sets the clock back to real time** — "a known starting state" (NFR-022.1 names only carts, orders, conversations and the menu) | (a) As stated. (b) Settings and clock survive a reset | **(a)** |
| DM-13 | **An illegal change of an order's status — above all a backward one — is refused by the database itself, through one refusing trigger** (sections 4.8 and 5.2). It needs a note against ADR-0005 (section 15: C-5, AM-2) | (a) The trigger. (b) The engine and the integrity check only, as in the first draft. (c) No `status` column — the status derived from the history; this would need a record superseding ADR-0008's rule 7 | **(a).** About fifteen lines make the rule hold for every writer. (b) leaves it to convention; (c) is a redesign of an accepted mechanism |
| DM-14 | **Whether the database should also refuse any change to an order's copied columns and lines** (BR-032; F-8) | (a) Not now: the engine, tests, and the integrity check's comparison of each order with its review. (b) Two more refusing triggers, now. (c) By access rights, with the restricted role of Group 5 | **(a)** now; take it up again with (c) *2026-12-13: for the application this is now met by option (c), through ADR-0013; no trigger is added.* |
| DM-15 | **The application's database role in Stage A** (section 10.5) | (a) The image's superuser, as ADR-0004 item 5 accepted. (b) A separate role with fewer rights from the foundations slice — a note against ADR-0004 (AM-3) | **(a).** Constraints and the trigger bind a superuser too; the role is cheap to add later because no data changes; 2–4 founder hours and a second credential now (ESTIMATE) *Changed 2026-12-13: the owner chose three roles from the foundations milestone — ADR-0013.* |
| DM-16 | **The change stamp is read from a per-restaurant counter, `order_revision`, that every order-writing transaction advances** (section 6.7) — replacing the first draft's count, which could miss an order after a deletion (Q-026). Two sub-points: the two founder deletions advance it by convention and test, not by a trigger; and the diner's stamp moves when any order at the restaurant changes | (a) As stated. (b) A database trigger that advances the counter on every history row inserted or deleted — impossible to forget, at the price of a write and a lock no engine statement shows. (c) A counter per cart for a precise diner stamp — reverses the lock order of ADR-0008's rule 2 | **(a)** |
| DM-17 | **The change history records the whole price list at every revision, in three tables; `tax_rate_versions`, `change_kind`, the recorded availability and `cart_reviews.built_at` are removed** (sections 1.1, 4.4) | (a) As stated. (b) The first draft: only what changed, in four tables | **(a).** Fewer tables, a simpler check, and the tax rate checked by a foreign key. Cost: more rows per founder command |
| DM-18 | **Two database settings are recommended to the architecture and the foundations task:** `log_error_verbosity = terse` on both servers, so that a refused row's values do not reach the server's log (section 10.4, D-3); and a lock timeout of a few seconds on the application's connections, so that a stuck lock becomes a reported fault (section 6.11) | (a) Both. (b) PostgreSQL's defaults | **(a)** — for `software-architect`: they are operating choices, not data rules |

### 13.2 Findings in accepted records and approved requirements

None blocks this document. Each is reported instead of smoothed over; none changes an accepted record's text, and the owner may judge any of them to be a departure that needs a new record.

| # | Finding | Where | Handled here by |
|---|---|---|---|
| F-1 | "Menu commands take the same lock **exclusively**" — PostgreSQL has two exclusive row locks. The weaker (`FOR NO KEY UPDATE`) meets the rule's purpose and avoids blocking unrelated inserts | ADR-0008, rule 9 | Section 6.1. Classified in section 15 (C-1). *Agreed in principle as a refinement, 2026-12-13; open until this document is approved* |
| F-2 | "A menu or settings command never locks or writes a cart", and the command table has no row for the **reset**, which reloads the menu *and* deletes carts and orders (NFR-022.1) | ADR-0008, rules 1 and 9 | Section 6.8: table locks first. The rule as written holds for every command except the two founder deletions. Section 15 (C-2, AM-1). *Agreed in principle as a refinement, 2026-12-13; open until this document is approved* |
| F-3 | "A history of menu and settings changes, **each with the time it committed**" — a transaction cannot record its own commit time, and NFR-031's settable clock means time does not order events reliably | ADR-0008, follow-up; NFR-031 | Section 4.4: a revision counter orders changes; a real time is kept for reading. Section 15 (C-3, AM-1). *Agreed in principle as a refinement, 2026-12-13; open until this document is approved* |
| F-4 | The owner's direction to verify "database identity and credentials" needs the two servers to have different database and role names; the arrangement's sketch sets only passwords | ADR-0004, Acceptance; arrangement, sketch | Section 9.5. For the foundations task |
| F-5 | "Cart commands arriving meanwhile wait for it" (behind a waiting menu command) — whether PostgreSQL queues new shared lockers behind a waiting exclusive one was not verified. Safety does not depend on it; only how long a founder's command could wait under unbroken cart traffic, which NFR-006's load does not produce | ADR-0008, rule 9 | Section 14. The tests assert exclusion, not queueing order |
| F-6 | "ADR-0008's cart change count is an obvious ingredient" of the stamp — true; two less obvious rules are also needed: a transactional counter — not a count of rows and not the newest identifier (*revised 2026-12-13: the first draft said "a count", which Q-026 showed to be wrong once rows can be deleted*); and stamp before data | ADR-0010, rule 2 | Section 6.7; section 15 (C-11). For `docs/api.md` |
| F-7 | "Orders with no recorded confirmation" and "confirmations with more than one order" are to be *reported* by the check — under this model neither can be stored. The check still runs both counts; a non-zero result would mean a constraint was removed | REQ-081.2 | Sections 4.7, 6.9 |
| F-8 | BR-032 says nothing "alters" an order; with the application connecting as a superuser, the database cannot enforce that by access rights in Stage A | BR-032; ADR-0004, arrangement item 5 | Section 4.7: engine, tests and integrity check; a database guarantee by refusing triggers (DM-14) or by Group 5's restricted role (DM-15, section 10.5) *2026-12-13: closed for the application by ADR-0013.* |
| F-9 | The workflow's "applies cleanly … to a database at the previous schema version" passes trivially when that database is empty | Workflow, automated quality checks; architecture §8.5 | Section 9.2: a populated previous version. For the foundations task |
| F-10 | "No payment details shall be taken anywhere" and, of a typed card number, the assistant "does not use them" — while "each diner message and assistant reply, in order" is kept for every conversation. Whether a message containing what looks like a card number is stored as typed, masked, or not stored is not decided | REQ-030 and REQ-030.3; NFR-030.2 | Not handled here: nothing of the ordering core is affected. Section 11, rule 5. For `business-analyst` and `ai-architect` before A3 |
| F-11 | "ADRs are immutable once accepted. To change a decision, write a new ADR that supersedes the old one" — the workflow has no step for a refinement that changes no decision, which is what five items of section 15 are | Workflow, "Architecture decision records" | Section 15 proposes two forms and writes its texts to fit either. For the owner |
| F-12 | "Many simultaneous confirmations … a stop before the commit … two accepts …" — the record's list of tests has none for the reset, a participant's deletion, the change stamp, or the locks PostgreSQL takes by itself | ADR-0008, "Tests that prove it" | Section 6.12 adds them (CT-15 to CT-23, CT-31 to CT-34). An addition, not a change |

## 14. What was verified, and what was not

**Verified against the PostgreSQL 18 documentation, 2026-12-13:**

- Read Committed: each statement sees a snapshot as of its start; a waiting `UPDATE` or `SELECT … FOR UPDATE` re-evaluates its `WHERE` and proceeds with "the updated version of the row" — "Transaction Isolation", <https://www.postgresql.org/docs/18/transaction-iso.html>.
- The four row-lock strengths and which conflict; `FOR NO KEY UPDATE` is what an ordinary `UPDATE` takes; table lock `EXCLUSIVE` permits only plain reads; "Row-level locks do not affect data querying"; consistent lock order as the defence against deadlock — "Explicit Locking", <https://www.postgresql.org/docs/18/explicit-locking.html>.
- `ON CONFLICT (…) WHERE …` infers a partial unique index; `DO NOTHING` under Read Committed — "INSERT", <https://www.postgresql.org/docs/18/sql-insert.html>.
- `round(numeric)`: "ties are broken by rounding away from zero" — "Mathematical Functions and Operators", <https://www.postgresql.org/docs/18/functions-math.html>.
- Sequences cannot be gapless; `nextval` is not undone by a rollback — "Sequence Manipulation Functions", <https://www.postgresql.org/docs/18/functions-sequence.html>.
- Identity columns; a foreign key with a null column is not checked (`MATCH SIMPLE`); `NO ACTION`; a reference must target a non-deferrable unique or primary key; foreign keys can be `DEFERRABLE INITIALLY DEFERRED`, `CHECK` cannot; a `CHECK` passes on true or unknown and cannot refer to other rows — "CREATE TABLE", <https://www.postgresql.org/docs/18/sql-createtable.html>.
- `NOT VALID` for `CHECK`, foreign-key and not-null constraints; a column added with a constant default does not rewrite the table — "ALTER TABLE", <https://www.postgresql.org/docs/18/sql-altertable.html>.
- dbmate: file naming, both markers required, one transaction per migration, `schema_migrations`, `DATABASE_URL` as the default with `--env` and `--url` to override, `--no-dump-schema` — <https://github.com/amacneil/dbmate>.
- Partial unique indexes and unique-index waiting were verified for ADR-0008 and are relied on from there.

**Verified for the revision of 2026-12-13** (read on that date):

- A foreign-key check takes `KEY SHARE`: "foreign key checks use the new KEY SHARE lock mode, which does not conflict with NO KEY UPDATE" — PostgreSQL 9.3 release notes, <https://www.postgresql.org/docs/release/9.3.0/>. PostgreSQL's source notes call that level "just strong enough to implement RI checks" and give the conflict table used in section 6.10 — `src/backend/access/heap/README.tuplock`, branch `REL_18_STABLE`, <https://github.com/postgres/postgres/blob/REL_18_STABLE/src/backend/access/heap/README.tuplock>.
- Table-level lock modes, what takes each and what each conflicts with; `FOR UPDATE` is also taken by any `DELETE` and by an `UPDATE` of a column with "a unique index … that can be used in a foreign key (so partial indexes and expressional indexes are not considered)", `FOR NO KEY UPDATE` by any other `UPDATE`; a deadlock is resolved "by aborting one of the transactions involved", which one "is difficult to predict and should not be relied upon"; deadlocks "can be handled on-the-fly by retrying" — "Explicit Locking", <https://www.postgresql.org/docs/18/explicit-locking.html>.
- `LOCK TABLE a, b` locks "one-by-one in the order specified"; a table lock is held to the end of the transaction — "LOCK", <https://www.postgresql.org/docs/18/sql-lock.html>.
- A lock request by a process that already holds a lock on the same object conflicting with an earlier waiter's request is "inserted in the wait queue just ahead of the first such waiter" and granted without waiting if it conflicts with nothing held; deadlock checking starts after the deadlock timeout — the lock manager's description in PostgreSQL's source, `src/backend/storage/lmgr/README`, branch `REL_18_STABLE`, <https://github.com/postgres/postgres/blob/REL_18_STABLE/src/backend/storage/lmgr/README>. Internal documentation, not the manual.
- `deadlock_timeout` defaults to one second — "Lock Management", <https://www.postgresql.org/docs/18/runtime-config-locks.html>. `lock_timeout` defaults to 0, no limit, and "applies separately to each lock acquisition attempt"; `session_replication_role = replica` "also disables all foreign key checks" — "Client Connection Defaults", <https://www.postgresql.org/docs/18/runtime-config-client.html>.
- A row-level trigger's `WHEN` may compare `OLD` and `NEW` (the manual's own example is `WHEN (OLD.balance IS DISTINCT FROM NEW.balance)`) — "CREATE TRIGGER", <https://www.postgresql.org/docs/18/sql-createtrigger.html>. "If either the statement or the trigger causes an error, the effects of both will be rolled back" — "Overview of Trigger Behavior", <https://www.postgresql.org/docs/18/trigger-definition.html>. `RAISE EXCEPTION … USING ERRCODE = …, CONSTRAINT = …` — "Errors and Messages", <https://www.postgresql.org/docs/18/plpgsql-errors-and-messages.html>.
- An insert with `ON CONFLICT` waits for an unfinished transaction whose row conflicts, then re-checks: the pre-check is made in the mode commented "we wait for the transaction to commit" — PostgreSQL's source, `src/backend/executor/execIndexing.c`, branch `REL_18_STABLE`. Internal; CT-10 tests both outcomes.
- Server logging defaults: `log_statement` `none`; `log_min_error_statement` `error` (the failing statement's text is logged); `log_parameter_max_length_on_error` 0 (its parameters are not); `log_error_verbosity` `terse` "excludes the logging of `DETAIL`, `HINT`, `QUERY`, and `CONTEXT`"; `log_lock_waits` `off` — "Error Reporting and Logging", <https://www.postgresql.org/docs/18/runtime-config-logging.html>.
- `pg_stat_database.deadlocks` is the "number of deadlocks detected in this database"; cumulative figures lag — a server process reports "not more frequently than once per" second — while `pg_stat_activity`'s current-activity columns, including `wait_event_type` (`Lock` when waiting for a lock), are "always up-to-date" — "The Cumulative Statistics System", <https://www.postgresql.org/docs/18/monitoring-stats.html>.
- Session identifiers: at least 64 bits of entropy, 128 from a secure generator if self-built; "store a one-way verifier instead", naming "the full SHA-256 hash"; "do not log raw session IDs" — OWASP Session Management Cheat Sheet, <https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html>.

**Not verified — each is covered by a named test, and none is a safety assumption without one:**

1. *Resolved in the revision:* that a foreign-key check takes the weakest row lock is now verified (above). The test stays: CT-15.
2. Whether a new `FOR SHARE` request queues behind a waiting `FOR NO KEY UPDATE` (F-5). Looked for again in the revision: PostgreSQL's source notes say share-lockers queue "if there is any conflict, to ensure that they don't starve out waiting exclusive-lockers", but do not say plainly what a newly arriving, non-conflicting share-locker does. Still not verified. *Tests assert only* that each excludes the other while held.
3. That `numeric` division by 100 is exact at PostgreSQL's default scale, which the tax `CHECK` relies on; the page shows sixteen fractional digits in an example but states no rule. *Test:* the migration test of section 4.6. If it fails, the constraint is rewritten without division.
4. That a subquery inside a conditional update is re-checked after a wait — not relied on; L-5 forbids it (ADR-0008, follow-up).
5. The stamp read and index thresholds in sections 6.7 and 7 are ESTIMATEs, not measurements.
6. That the official image's two servers accept distinct database and role names through its documented environment settings — standard for that image, not re-read here; confirmed in the foundations task.
7. That the reset's table lock (section 6.8) cannot deadlock with a cart command that already holds its cart: the cart command's later writes need a table-level lock that conflicts with the reset's *waiting* request, and the design relies on PostgreSQL letting a transaction that already holds a conflicting lock go ahead of the waiter. *Resolved in the revision as far as reading can:* the lock manager's own description says so (above). It is internal documentation, so the tests stay: CT-17 to CT-19. If it were false, PostgreSQL would cancel one of the two with a deadlock error and the founder would run the reset again — or run it with the application stopped.
8. Stated from general knowledge of PostgreSQL and not re-read for this document: that an explicit cast to `varchar(n)` cuts an over-length value without an error; that an `ENUM` type's values can be added but not removed; that `char_length` counts characters and not bytes (which assumes the database's encoding is UTF-8, the official image's default — to be confirmed in the foundations task); and that PostgreSQL does not create an index on the referring columns of a foreign key.
9. **New in the revision, each relied on and not found on a page read:**
   - That an `UPDATE` changing no foreign-key column re-checks no reference (section 6.11, assumption 4). Not needed for the argument.
   - That when a waiting conditional update's condition no longer matches, the row is skipped before a `BEFORE UPDATE` trigger is consulted (section 5.2). *Tests:* CT-27, CT-28.
   - That constraints and triggers bind a superuser in ordinary statements. The manual says a trigger "will always run as the role that queued the trigger event" and names no exemption. *Tests:* every constraint test and CT-29 run as that role (section 9.6, point 9).
   - That a foreign key with `NO ACTION` that is not deferred is checked at the end of each statement, and that deleting the rows a *deferred* reference points to is likewise checked at commit — both relied on by section 6.8's deletion order. *Tests:* CT-17 to CT-22 run the real deletions.
   - That a constraint error's `DETAIL` line repeats the refused row's values (section 10.4, D-3). *Test:* A-5 — and the recommended setting makes it moot.
   - That `pg_locks` shows the table-level locks a session holds (CT-31); what `pg_terminate_backend` does to a session in mid-transaction (CT-06); that one `TRUNCATE … RESTART IDENTITY` may name many tables that refer to one another, and takes the strongest table lock (section 9.6). All are standard; each fails loudly on first use if wrong.
   - That dbmate passes a PL/pgSQL function body — with its `$$` quoting and inner semicolons — to PostgreSQL intact. *Test:* the migration check on the migration that creates the trigger; CT-29.
   - How PostgreSQL keeps the bytes of deleted rows, and for how long (section 10.3, point 3); the properties of SHA-256 (section 10.2). General knowledge.
   - Every figure marked ESTIMATE in sections 4.4, 6.7, 9.6 and 10.5.

**No statement, migration, test or command has been run for this document.** Every schema definition, trigger and lock table above is specification read against documentation; the first slice's migration check and section 6.12's tests are where it meets a real database.

## 15. Consistency with the accepted decision records

The owner's instruction for this revision: "Identify every proposed departure from or refinement to an accepted ADR. Prepare proposed ADR amendments where necessary. Do not silently change accepted architectural decisions." This section is the complete list. **Decided, 2026-12-13:** the owner approved the classification and chose form (b) of finding F-11 — one short new record. The class (ii) items and the texts AM-1 and AM-2 are proposed as ADR-0012, which the owner accepts separately; AM-3 falls away (DM-15, option (a)). No accepted record has been edited.

**The three classes.**

| Class | Meaning | What it needs |
|---|---|---|
| (i) | A detail the record leaves to this document, or one that lies within the record's own words | Nothing beyond approval of this document. Listed so that it is visible |
| (ii) | A *refinement*: the record's decision stands, but its wording says something this document does differently, more narrowly, or in addition | A note recorded against the record. The proposed wording is below |
| (iii) | A *departure*: the decision itself would change | A new record that supersedes the old one |

**No item is class (iii).**

**On the form of a class (ii) note** (finding F-11). The workflow says "ADRs are immutable once accepted. To change a decision, write a new ADR that supersedes the old one." A class (ii) item changes no decision, so superseding would be out of proportion; but "amending" an accepted record is not a step the workflow describes. Two forms would respect it, and the choice is the owner's: **(a)** a dated note placed beneath the record's "Acceptance" section, the accepted text above it untouched — the form already used there to record the owner's directions on ADR-0004 and ADR-0005; or **(b)** one short new record, "Refinements to ADR-0005 and ADR-0008 arising from the data model", to which those two link. The texts below are written to serve either.

### 15.1 Every difference, quoted and classified

| ID | The accepted text, and where | What this document does instead | Why | Class |
|---|---|---|---|---|
| C-1 (F-1) | ADR-0008, rule 9: every menu or settings command "takes that same lock exclusively as its first act" | Takes it with `FOR NO KEY UPDATE`, the weaker of PostgreSQL's two exclusive row locks (section 6.1) | It excludes exactly what the rule needs excluded — cart commands and other menu commands — without making unrelated inserts that refer to the restaurant wait | **(i)** — the record's header gives `database-architect` "the constraints and locks" to confirm. Mentioned in AM-1 for a reader of the record. *Agreed in principle, 2026-12-13* |
| C-2 (F-2) | ADR-0008, rule 1, command table: "A menu or settings change (founder) … Never locks or writes a cart". Rule 9: "a menu or settings command never locks or writes a cart … so the order of locks is always cart, then menu". Rule 2: "none locks an order before a cart" | Specifies two founder commands that are not in that table: the reset, which locks the `carts` and `orders` tables, then every restaurant's menu lock, deletes carts and orders and reloads the menu; and a participant's deletion, which takes the same table locks and deletes (section 6.8) | NFR-022.1 and NFR-022.4 require both. Taking the table locks first keeps them inside the lock order | **(ii)** — AM-1, point 1. *Agreed in principle, 2026-12-13* |
| C-3 (F-3) | ADR-0008, Follow-up: "a history of menu and settings changes, each with the time it committed, is the independent witness" | Orders changes by a counter, `menu_revision`; records the whole price list and the tax rate at each revision; keeps a real time for a reader only; records no values for settings other than the tax rate (section 4.4) | A transaction cannot record its own commit time, and NFR-031's settable clock can run backwards; REQ-081.2 checks prices only | **(ii)** — AM-1, point 2. *Agreed in principle, 2026-12-13* |
| C-4 | ADR-0008, rule 1, command table: "A staff action — One conditional change of status → its history record → commit (rule 7)" | A staff action is three statements: the conditional update, an advance of the restaurant's `order_revision`, the history record. Confirmations and staff actions at one restaurant take turns at that counter row (sections 6.3, 6.7) | The change stamp must not miss a change or a deletion (Q-026) | **(i)** — the table is an outline, and ADR-0010's rule 2 leaves the stamp's make-up to this document. The extra waiting is new to a reader of ADR-0008, so AM-1, point 3, mentions it |
| C-5 | ADR-0005, rule 1: "SQL exists only in the ordering engine's data-access modules". Consequences: "integrity-critical statements in plain view" | *If DM-13 is accepted:* the schema holds one database trigger in PL/pgSQL, created by a migration, which refuses an illegal change of an order's status (sections 4.8, 5.2) | A `CHECK` cannot compare a row's old and new values; without the trigger a backward change is only detected afterwards | **(ii)** — AM-2. Falls away if DM-13 is declined |
| C-6 | ADR-0008, rule 2: "so two commands can never each hold what the other is waiting for (a *deadlock*)". Rule 9: "no two commands can wait on each other" | Claims less: no circle of waiting among engine commands, on five stated assumptions, with tests and with PostgreSQL's detector as the net; and says what the engine does if one occurs (section 6.11) | The owner's instruction: "Avoid claiming that deadlocks are impossible without sufficient justification." The record's sentences consider only the locks the engine asks for | **(ii)** — AM-1, point 3. A narrower claim; the mechanism is unchanged |
| C-7 (F-5) | ADR-0008, rule 9: "a menu command waits for those in flight, and cart commands arriving meanwhile wait for it" | Relies only on the two never overlapping. Whether a newly arriving shared locker queues behind a waiting exclusive one was not established | A statement of fact about PostgreSQL in an accepted record that this work could not confirm. Safety does not depend on it | **(ii)** — AM-1, point 5 |
| C-8 | ADR-0008, Follow-up: the cart lock is "a statement of its own on the cart's row alone, issued before anything else"; rule 4: "The engine finds the review, locks its cart" | The confirm command reads the review's `cart_id` — one column that never changes — and then takes the cart lock (L-1; section 6.4, step 1) | It cannot lock a cart it has not identified; rule 4 itself puts the steps in that order | **(i)** |
| C-9 | ADR-0008, rule 3: "building a review when nothing differs … returns the latest one"; rule 4: "storing it if it is new" | "Nothing differs" includes the cart's change count: the same content at a new count is stored as a new review (section 6.4) | Otherwise, after 2 → 3 → 2, the latest review would carry the old count for ever and the diner could never confirm | **(i)** — a reading the rule needs in order to work |
| C-10 | ADR-0008, rule 5: the order is "written with its lines, its first history record (`Submitted`), the confirmation record and the cart's change to `Submitted`" | "The confirmation record" is the order's own mandatory columns — which review, which interface, when — plus the first history row; there is no separate table (section 4.7) | A separate one-row-per-order table would add nothing: an order without those columns cannot be stored | **(i)** |
| C-11 | ADR-0010, rule 2: "For a dashboard the stamp differs whenever an order has been created or has changed status; for a diner tab, whenever its cart or one of its orders has changed … What the stamp is made of is `docs/data-model.md`'s" | The dashboard's stamp also changes on a deletion and a reset. The diner's stamp changes whenever *any* order at the restaurant changes. Every ordinary read computes its stamp before its data (section 6.7; F-6) | Never missing a change; one counter instead of two mechanisms | **(i)** — the rule says when the stamp *must* differ. Differing more often costs a re-read, never a missed change; the make-up is delegated |
| C-12 | ADR-0009, rule 3: "Whether the database keeps the token or a one-way fingerprint of it is `docs/data-model.md`'s choice"; rule 4: "the engine stores it on the cart as given" | The adapters hand over the SHA-256 fingerprint of the token as the holder key; the engine stores it as given (section 10.2; DM-6) | A copy of the database then holds nothing that works as a cookie | **(i)** — delegated in so many words. *Agreed in principle, 2026-12-13* |
| C-13 (F-4) | ADR-0004, arrangement item 4: "the test run refuses to start unless that setting points at port 5433"; the sketch sets only `POSTGRES_PASSWORD`. Acceptance, the owner's direction: "Verify database identity and credentials in addition to the port before allowing destructive test operations" | Gives each server its own database name and role name, and a guard that checks port, database name and role (section 9.5) | The owner's direction cannot be met while both servers carry the image's default names | **(i)** — the sketch is marked "Illustrative only", and the owner's direction asks for exactly this |
| C-14 | ADR-0004, arrangement item 5: "The application connects as the image's one built-in user, a superuser … a separate role with fewer rights is decided with hosting (Group 5)" | **No change is proposed** (section 10.5; DM-15, option (a)) | — | None. *If the owner chooses DM-15's option (b)*, that is class **(ii)** and AM-3 is its text *2026-12-13: the owner chose three roles; recorded as ADR-0013, which replaces AM-3.* |
| C-15 | ADR-0007, the picture of what is owned: "product-wide, owned by no restaurant: the settable clock · the AI provider choice and spending ceiling · fixed lists". Acceptance: "Use restaurant-scoped database constraints where practical" | `product_settings` and `dietary_labels` are product-wide (DM-7, still open). Composite keys constrain rows the engine assembles and stop at mechanical copies (section 8) | "Where practical" is read as: where a mistake is possible | **(i)** |
| C-16 | ADR-0002, rule 2, and ADR-0005, rule 1: "the engine is the only code that reads or writes the database" | Tests send SQL directly for three stated purposes (section 9.6, point 8); dbmate writes the schema | The rules govern the application's code. ADR-0008's own list of tests requires an order "inserted directly" | **(i)** |
| C-17 | ADR-0004, arrangement item 7: "The schema comes only from migrations"; ADR-0005, rule 5 | Rows the code depends on (dietary labels; the one settings row) are created by migrations; the restaurant and its menu by the loader, through the engine (section 9.4) | Reference rows are part of what a schema version means; a restaurant is content | **(i)** |

**Read and found to need no entry:** ADR-0002 rules 1 and 3; ADR-0005 rules 2 to 4; ADR-0008 rules 6, 7 and 8 (rule 7's conditional update is kept exactly; the trigger of C-5 stands behind it, not in place of it); ADR-0009 rules 5, 6, 7 and 9; ADR-0010 rule 5; ADR-0011 rules 3 and 6 (identifiers in addresses; whole cents).

### 15.2 Proposed wording for the class (ii) notes

Each begins: *"Refinements recorded with `docs/data-model.md`, proposed 2026-12-13. The accepted text above is unchanged."*

**AM-1 — against ADR-0008** (C-2, C-3, C-6, C-7; mentions C-1 and C-4)

> 1. **Two founder commands stand outside rule 1's table.** The reset (NFR-022.1) and the deletion of a trial participant's records (NFR-022.4) lock the `carts` and `orders` tables as their first act, before any row. The reset then takes every restaurant's menu lock, deletes carts and orders, and reloads the menu. Rule 9's "a menu or settings command never locks or writes a cart" and rule 2's "none locks an order before a cart" are rules for every command except these two, which run alone by construction: commands already in flight finish first, and new ones wait at their first statement holding nothing. (Data model, section 6.8.)
> 2. **The witness of the Follow-up paragraph orders changes by a counter, not by the time they committed.** Each menu or settings change takes the next revision number under the exclusive menu lock and records the whole price list and the tax rate at that revision; an order records the revision it was confirmed at. A real time is kept on each revision for a reader and is not used to order anything: a transaction cannot record its own commit time, and the settable clock of NFR-031 can be set backwards. Settings other than the tax rate create a revision and leave no before-and-after values, because REQ-081.2 checks prices. (Section 4.4.)
> 3. **"Can never each hold what the other is waiting for" (rule 2) and "no two commands can wait on each other" (rule 9) state the design's intent.** The claim that is justified — with its assumptions, the locks PostgreSQL takes by itself, the tests that exercise it, and what the engine does if a deadlock is nevertheless detected — is the data model's sections 6.10 to 6.12. In addition to the cart and menu locks, transactions that create, change or delete an order at one restaurant take turns at one counter row, always as their last lock: it issues order numbers and feeds the change stamp of ADR-0010. A staff action is therefore three statements: the conditional change of rule 7, the counter, the history record.
> 4. **The exclusive menu lock of rule 9 is PostgreSQL's `FOR NO KEY UPDATE`**, the weaker of its two exclusive row locks: it excludes cart commands and other menu commands without delaying unrelated inserts that refer to the restaurant. (Section 6.1.)
> 5. **"Cart commands arriving meanwhile wait for it" (rule 9) is not verified.** Whether PostgreSQL queues a newly arriving shared locker behind a waiting exclusive one was not established. Safety does not depend on it — the two never overlap — only how long a founder's command could wait under unbroken cart traffic.

**AM-2 — against ADR-0005** (C-5; only if DM-13 is accepted)

> Rule 1 — "SQL exists only in the ordering engine's data-access modules" — concerns the statements the application sends. The schema, which migrations create from `docs/data-model.md`, contains one database trigger, `orders_status_moves_forward`. It refuses an update that would move an order's status along anything but a permitted change — a rule that `CHECK` syntax cannot express, because it compares a row's old and new values. The engine's own statement, the conditional update this record illustrates, is unchanged and remains in plain view; the trigger stands behind it as the unique constraint stands behind the cart lock. Three limits apply to this trigger and to any later one: it may only refuse — it never writes, never reads another table and never takes a lock; its complete text is in `docs/data-model.md` and in the committed `db/schema.sql`; and adding one is a change to the data model, approved as such.

**AM-3 — against ADR-0004** (C-14; only if the owner chooses DM-15's option (b))

> Arrangement item 5's "a separate role with fewer rights is decided with hosting (Group 5)" is brought forward. From the foundations slice the application connects as a role that is not a superuser and holds only the rights listed in the data model's section 10.5; dbmate and the founder's deletion commands connect as the owner. Both passwords live in the local `.env` file. The guard of section 9.5 recognises both test roles.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft: conventions; the ordering core's 26 tables with constraints; cart and order state machines; transactions, locks and the RO-1 cases; order numbers; the change stamp; indexes; restaurant scoping under ADR-0007; migrations, initialisation and the destructive-operation guard; data handling; an outline of conversation and AI records to be completed with `docs/ai-design.md`; NFR-032 sentences; assumptions DM-1 to DM-12 and findings F-1 to F-9. | — |
| 2026-12-13 | **Second draft, after the owner's review** (direction approved; document kept in Draft; seven refinements asked for — `docs/discovery-notes.md`, section 2). Status unchanged: Draft. **(1) Change stamp:** the derived count is replaced by a transactional per-restaurant counter, `order_revision`, on `order_counters` (renamed from `order_number_counters`), advanced by every transaction that creates, changes or deletes an order; each history row carries its revision, unique per restaurant (section 6.7; repairs the defect recorded in Q-026). **(2) Concurrency:** every explicit and implicit lock listed per command (6.10); "no deadlock can form" withdrawn and replaced by a stated argument with its assumptions and the engine's response (6.11); 34 concurrency test obligations (6.12). **(3) Order status:** options for refusing a backward change in the database compared; one refusing trigger proposed (4.8, 5.2; DM-13). **(4) Corrections from the line-by-line review:** R-1 defaults removed from `cart_reviews.blocking_reasons`, from `note_is_allergy_statement` on cart, review and order lines and from `orders.has_allergy_statement` — a forgotten value would have read as "confirmable" or "no allergy"; a Defaults convention added, and an integrity count for `has_allergy_statement`. R-2 missing text `CHECK`s added on copied columns (review contact and declaration columns; item names and notes on review and order lines; option and group names) and on `restaurants.time_zone`. R-3 `cart_reviews` given the pairing checks `carts` had, a tax-rate range check, and review and order lines the note-and-flag check; `orders.contact_name` given the not-blank check. R-4 an order's tax rate tied to its menu revision by the foreign key. R-5 change history redesigned as a whole price list per revision; `tax_rate_versions` folded into `menu_revisions`; `change_kind`, the history's `is_available` and `cart_reviews.built_at` removed; the diagram's cardinalities corrected. R-6 start-a-cart: the read after a do-nothing insert can find no open cart; a repeat is specified. R-7 deletions: one `DELETE` per table, never `TRUNCATE`; the clock is reset after the counter. R-8 two unconstrained cross-references named and given integrity counts (`modifier_option_versions.restaurant_id`; `order_lines.review_line_id`). R-9 index list corrected: the stale "latest at or before" entry, the stamp's count entry, and two constraint indexes that serve no read named as such. R-10 migration mapping: the first slice's tables in creation order; later-slice tables not created early; the default-then-drop pattern; a limit lives in every table that stores the value; `allergy_declaration_interface` stated to arrive with the declaration. R-11 the guard must check the connection that does the damage; a test-isolation section added (9.6). R-12 section 12: a messaging adapter's holder key must be a keyed fingerprint. R-13 section 11: the boundary with `docs/ai-design.md` and five starting rules. Examined and left as they were: `orders.payment_state`, `dietary_labels` as a table, `actor`, the history's keys, the single `ON DELETE CASCADE`, the defaults on `carts`. **(5) Scope:** all 26 first-draft tables classified — 22 first slice, 3 later slice, 0 deferred, 1 removed (section 1.1). **(6) Security and privacy:** section 10 rewritten in six parts — the token fingerprint examined; allergy information's storage, readers, retention and deletion; log and AI-trace rules; credentials and privileges. **(7) Decision records:** new section 15 — seventeen differences quoted and classified, none a departure, five needing a recorded note, with proposed wording (AM-1 to AM-3). New open points DM-13 to DM-18 and findings F-10 to F-12; DM-1, DM-2, DM-5, DM-6, DM-11 and F-1 to F-3 marked "agreed in principle, 2026-12-13" and still open. Section 14 updated: foreign-key locking and the lock-queue rule now verified; new unverified items listed. | — |
| 2026-12-13 | **Approved.** Status Draft → Approved; no change to the schema or the rules. Section 13.1 and section 15 now state what the owner decided: every recommended option; AS-1 option (a); the status trigger (DM-13); the superuser kept in Stage A (DM-15); the refinements of accepted records to be held in one new record, proposed as ADR-0012. | Product owner, 2026-12-13 |
| 2026-12-13 | **Database roles (ADR-0013).** Stage A uses three roles instead of the one superuser. Changed: notes at the head of sections 9.5 and 10.5; section 9.6 point 9; rows DM-14, DM-15, F-8 and C-14. No table, constraint or lock changes. Why: the owner's decision on Q-027. | Product owner, 2026-12-13 |
| 2026-12-13 | **Clarification, section 6.3.** The row for "Build a review" now says it refuses a submitted cart, as section 5.1 already states for every cart command. No change of meaning. (Q-028.) | Product owner, 2026-12-13 |
