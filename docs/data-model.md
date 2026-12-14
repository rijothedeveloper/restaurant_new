# Data model — Stage A

| | |
|---|---|
| **Status** | Draft |
| **Owner** | database-architect |
| **Approved by / on** | — |
| **Last changed** | 2026-12-13 |

What data Stage A holds and the rules it must always obey: tables, constraints, locks, transactions, indexes, restaurant scoping, migrations and data handling. It is written for PostgreSQL 18 (ADR-0004), native SQL and dbmate migrations (ADR-0005), restaurant-owned records (ADR-0007), the confirmation mechanism of ADR-0008 and the holder key of ADR-0009. It does not repeat those records; it points to them.

**How to read it.**

- **Specification, not code.** The `CREATE TABLE` text below is the specification a migration copies. Statements shown in section 6 are illustrations of the required order of operations; the real queries are the implementer's (ADR-0005, rule 1).
- **Nothing here is decided.** The document is `Draft` until the owner approves it. Points that need the owner, or another document, are collected in section 13 as DM-1 to DM-12.
- **`ASSUMPTION`** marks something assumed in order to proceed. **Not verified** marks PostgreSQL behaviour relied on but not found on the documentation pages read (section 14).
- **Words.** As in the requirements: *diner*, *review* (the presentation before confirming — not the *allergy review*), *interface*. **Ordering core** means everything except conversations and AI records, which are outlined in section 11 and completed with `docs/ai-design.md`.
- **The running example** is RO-1 (requirements §5.1): one Butter Chicken (Medium, Regular) $15.95, two Garlic Naan $7.90, one Mango Lassi $4.95 — $28.80 + $2.38 tax = $31.18, confirmed at 6:00 pm.

## 1. The model in one page

Twenty-six tables in the ordering core:

| Group | Tables | Purpose | Driven by |
|---|---|---|---|
| Product-wide | `dietary_labels`, `product_settings` | The fixed list of dietary labels; the settable clock | BR-009; NFR-031 |
| Restaurant | `restaurants`, `opening_periods` | The restaurant, its settings, and the record every lock on "the menu" is taken on | BR-012, BR-020…BR-022, BR-028; ADR-0007; ADR-0008 rule 9 |
| Menu | `menu_categories`, `menu_items`, `menu_item_dietary_labels`, `modifier_groups`, `modifier_options`, `menu_item_modifier_groups` | What can be ordered and at what price | REQ-001…REQ-004; BR-001…BR-009 |
| Change history | `menu_revisions`, `menu_item_versions`, `modifier_option_versions`, `tax_rate_versions` | The independent witness of "the menu at the moment of confirmation" | REQ-081.2 (I-2); ADR-0008 follow-up |
| Cart | `carts`, `cart_lines`, `cart_line_options`, `cart_unresolved_allergy_texts` | The diner's order in the making | REQ-010…REQ-016, REQ-020, REQ-021, REQ-033, REQ-035, REQ-036; NFR-011; ADR-0009 |
| Review | `cart_reviews`, `cart_review_lines`, `cart_review_line_options` | The engine's record of exactly what it presented | REQ-023, REQ-024, REQ-081.1; ADR-0008 rule 3 |
| Order | `order_number_counters`, `orders`, `order_lines`, `order_line_options`, `order_status_events` | The fixed copy, its number, and its history | REQ-025…REQ-031, REQ-060…REQ-074; BR-031, BR-032, BR-040; NFR-030.1 |

No entity exists without a requirement or an accepted decision record. Restaurant scoping rests on ADR-0007, the owner-granted exception, and cites it instead of a requirement.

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
    menu_revisions ||--o{ menu_item_versions : "records"
    menu_revisions ||--o{ modifier_option_versions : "records"
    menu_revisions ||--o| tax_rate_versions : "records"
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
    restaurants ||--|| order_number_counters : "numbers orders with"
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
    time_zone                    text NOT NULL,                                            -- BR-020; an IANA name, validated by the loader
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

**How it works.** Every restaurant has a counter, `menu_revision`. Every menu or settings command — a price, an availability, the tax rate, the hours — adds one to it, inside the same transaction and under the exclusive menu lock (section 6.2), and writes what the changed thing now is. An order records the revision that was current when it was confirmed. "The menu at the moment of confirmation" is then a precise thing: the latest recorded value at or before that revision.

```sql
CREATE TABLE menu_revisions (
    restaurant_id  bigint NOT NULL REFERENCES restaurants (id),
    revision       bigint NOT NULL CHECK (revision >= 1),
    change_kind    text NOT NULL CHECK (change_kind IN
                   ('load', 'price', 'availability', 'tax_rate',
                    'preparation_duration', 'ordering_cutoff', 'opening_periods')),        -- NFR-031's list of changes
    recorded_at    timestamptz NOT NULL DEFAULT now(),                                     -- real time, for a person reading the history
    PRIMARY KEY (restaurant_id, revision)
);

CREATE TABLE menu_item_versions (
    restaurant_id     bigint NOT NULL,
    menu_item_id      bigint NOT NULL,
    revision          bigint NOT NULL,
    base_price_cents  integer NOT NULL CHECK (base_price_cents > 0),
    is_available      boolean NOT NULL,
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

CREATE TABLE tax_rate_versions (
    restaurant_id     bigint NOT NULL,
    revision          bigint NOT NULL,
    tax_rate_percent  numeric(5,3) NOT NULL,
    PRIMARY KEY (restaurant_id, revision),
    FOREIGN KEY (restaurant_id, revision) REFERENCES menu_revisions (restaurant_id, revision)
);
```

**Example.** The loader creates the menu at revision 1: Garlic Naan 395, tax 8.250. The founder sets the naan to $4.25: revision 2, `change_kind = 'price'`, one row `(Garlic Naan, 2, 425, available)`. RO-1 confirmed before that carries `menu_revision = 1`; the check looks up the latest naan row at or before 1 and finds 395, which must equal the order line's `base_price_cents`. Illustration of the check for item prices:

```sql
SELECT o.order_number
  FROM orders o JOIN order_lines l ON l.order_id = o.id
 WHERE l.base_price_cents IS DISTINCT FROM (
           SELECT v.base_price_cents
             FROM menu_item_versions v
            WHERE v.menu_item_id = l.menu_item_id AND v.revision <= o.menu_revision
            ORDER BY v.revision DESC LIMIT 1);          -- expected: no rows (REQ-081.2)
```

**Why a revision number and not "the time it committed"** (the ADR's words): a transaction cannot know its own commit time, and the founder's clock can be set backwards, so times cannot order changes reliably. The revision is assigned under the lock that makes changes take turns, so it orders them exactly. `recorded_at` keeps a real time for a person reading the history.

**Why it is independent.** The history is written by menu commands; the order is priced by the confirm command; the check reads only the history and the order. A pricing defect in confirmation cannot also falsify the history.

**The simpler alternative, and its cost.** No history: verify each order only against its review and against arithmetic. That cannot answer "was $3.95 the menu's price then?", so REQ-081.2's I-2 count could not be produced after the fact. **A stricter alternative:** keep prices *only* as version rows, with the current price being the latest one — then a change could never be made without leaving history. It makes every menu read a "latest version" query. Chosen instead: the current value on the menu row, a copy in the history, and one more count in the integrity check — "current values that differ from their latest version row; restaurants whose `menu_revision` is not their highest revision" — expected 0. That is a deliberate duplication: it buys simple menu reads; it costs one rule the engine must keep, which that count verifies.

**What is not recorded.** Version rows exist for what REQ-081.2 checks: item price and availability, option price, tax rate. A change of hours, cutoff or preparation duration gets its `menu_revisions` row (and so moves the change stamp, section 6.7) but no before-and-after values, because no check reads them. *Outgrown when* a requirement asks to audit who changed what — Stage C, with staff sign-in.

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
    note_is_allergy_statement  boolean NOT NULL DEFAULT false,                             -- REQ-033; BR-047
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
    built_at                       timestamptz NOT NULL,                                   -- engine clock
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
    blocking_reasons               text[] NOT NULL DEFAULT '{}',                           -- ADR-0008 rule 3: why it cannot be confirmed
    CHECK (total_cents = subtotal_cents + tax_cents),                                      -- BR-011
    CHECK (tax_cents = round(subtotal_cents * tax_rate_percent / 100)),                    -- BR-011: half a cent goes up
    CHECK (estimated_pickup_at IS NULL OR pickup_kind IS NOT DISTINCT FROM 'asap'),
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
    note_is_allergy_statement  boolean NOT NULL DEFAULT false,
    is_available               boolean NOT NULL,                                           -- REQ-005.2: shown as no longer available
    CHECK (line_total_cents = unit_price_cents * quantity)                                 -- BR-004
);

CREATE TABLE cart_review_line_options (
    review_line_id          bigint NOT NULL REFERENCES cart_review_lines (id),
    modifier_option_id      bigint NOT NULL REFERENCES modifier_options (id),
    group_name              text NOT NULL,
    option_name             text NOT NULL,
    price_adjustment_cents  integer NOT NULL CHECK (price_adjustment_cents >= 0),
    PRIMARY KEY (review_line_id, modifier_option_id)
);
```

A review is written once and never altered (ADR-0008, rule 3). Its nullable columns reflect that a review may be of a cart that cannot yet be confirmed; `blocking_reasons` then lists why, and the review is confirmable exactly when the list is empty — one fact, not a flag beside a list. The reason codes the requirements imply are: no lines; contact details missing (REQ-020); pickup choice missing or no longer eligible (REQ-021, BR-025); ordering closed (REQ-022); a line unavailable (REQ-004); an unresolved allergy text (REQ-036). Their spellings are fixed with `docs/api.md`, since the same codes travel in the contract; the migration then adds a `CHECK` on the list.

The **latest** review of a cart is the one with the greatest `id` for that `cart_id`. That is well defined because reviews are only ever inserted while the cart's lock is held, and it needs no "latest" pointer to keep in step. The names and prices are copied into the review — it must keep showing "Garlic Naan $3.95" after the menu says $4.25 — while `menu_item_id` and `modifier_option_id` are kept so that the rebuilt review can be compared by identity and the witness of section 4.4 can be consulted.

The tax `CHECK` is a second, independent statement of BR-011 in the database: `round` on PostgreSQL's exact `numeric` type breaks ties away from zero, which for positive amounts is "a half cent rounds up". For RO-3, 200 × 8.250 / 100 = 16.5 → 17. The engine remains the one place that *computes* tax; the database only refuses a stored review or order that disagrees. A migration test asserts the constraint against RO-1, RO-2, RO-3 and REQ-013.5's $2.95 case (section 14, not verified item 3).

### 4.7 Order

```sql
CREATE TABLE order_number_counters (
    restaurant_id      bigint PRIMARY KEY REFERENCES restaurants (id),
    last_order_number  integer NOT NULL CHECK (last_order_number BETWEEN 0 AND 999999)     -- BR-031; section 6.6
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
    contact_name                   text CHECK (char_length(contact_name) BETWEEN 1 AND 50),
    contact_phone                  text CHECK (contact_phone ~ '^[0-9]{10}$'),
    allergy_declaration            text CHECK (char_length(allergy_declaration) BETWEEN 1 AND 500),
    allergy_declaration_interface  text CHECK (allergy_declaration_interface IN ('cart', 'chat')),
    has_allergy_statement          boolean NOT NULL DEFAULT false,                         -- REQ-073: fixed at creation
    allergy_reviewed_at            timestamptz,                                            -- REQ-074.2: recorded with the acceptance
    UNIQUE (cart_id),                                                                      -- REQ-025: one cart, at most one order
    UNIQUE (restaurant_id, order_number),                                                  -- BR-031 as accepted: unique within its restaurant
    UNIQUE (restaurant_id, id),
    FOREIGN KEY (restaurant_id, cart_id) REFERENCES carts (restaurant_id, id),             -- ADR-0007
    FOREIGN KEY (cart_id, review_id)     REFERENCES cart_reviews (cart_id, id),            -- the review is of this cart
    FOREIGN KEY (restaurant_id, menu_revision) REFERENCES menu_revisions (restaurant_id, revision),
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
    note_is_allergy_statement  boolean NOT NULL DEFAULT false,
    CHECK (line_total_cents = unit_price_cents * quantity)                                 -- BR-004
);

CREATE TABLE order_line_options (
    order_line_id           bigint NOT NULL REFERENCES order_lines (id),
    modifier_option_id      bigint NOT NULL REFERENCES modifier_options (id),
    group_name              text NOT NULL,
    option_name             text NOT NULL,
    price_adjustment_cents  integer NOT NULL CHECK (price_adjustment_cents >= 0),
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

**Fields that staff actions set.** Only three columns of an order ever change, each set once: `status`, `confirmed_pickup_at`, `allergy_reviewed_at`. The last `CHECK` makes REQ-074.6 a property of the table: a row that says "accepted, carries an allergy statement, no allergy review recorded" cannot be stored, by any code path. `has_allergy_statement` is a stored summary of the order's content (declaration, flagged notes, and from A3 attached statements); it can never go stale because the content never changes.

*Enforced by the engine and verified by the integrity check, not by constraint:* that subtotal is the sum of the lines and `unit_price_cents` is base plus the options' adjustments (several rows); that the copied rows equal the review's; and that nothing ever updates the copied columns. On the last point, said plainly: PostgreSQL could refuse such updates through access rights, but in Stage A the application connects as a superuser (ADR-0004, arrangement item 5), whom access rights do not bind. Immutability therefore rests on the engine containing no statement that updates those columns, on tests, and on the integrity check. A role with fewer rights (Group 5) would make it a database guarantee.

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
    PRIMARY KEY (order_id, to_status),                                                     -- BR-040: a status is entered, and recorded, once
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

**How the database refuses an illegal change — a significant decision.** Three layers, each catching what the one before cannot.

1. **A conditional update in the engine decides.** A staff action is one statement that names the status it expects to leave (ADR-0008, rule 7): `UPDATE orders SET status = 'accepted', … WHERE id = $1 AND status = 'submitted'`. If the order has moved on, the statement matches nothing and changes nothing. This is what makes a double press and two racing tabs safe (section 6.5).
2. **Constraints on the history make an illegal history impossible to store.** Taken together: the `CHECK` admits only the six permitted pairs; the primary key lets an order enter a status once; `UNIQUE (order_id, from_status)` lets it leave a status once; and the self-reference means the status being left must be one this order actually entered. So the rows for one order can only ever form a legal path — `submitted → accepted → ready → collected`, or a shorter one ending in `rejected` or `cancelled`. `submitted → ready` is refused by the `CHECK`; a second `accepted` by the primary key; `accepted` followed by `rejected` by the `CHECK`; both `accepted` and `rejected` from `submitted` by the unique rule.
3. **A deferred reference ties the order's status to its history.** `orders_status_has_history` says: the order's current status must have a history row. *Deferred* means it is checked at commit, not statement by statement — necessary because an order and its first history row are created together. A transaction that changes a status and forgets the history row cannot commit.

What remains outside the constraints, said plainly: an update that set an order's status *back* to one it had already been through — `ready` to `accepted` — would satisfy all three, because that history row exists. A `CHECK` cannot compare a row's old and new values. This is prevented by layer 1 (every status update in the engine is one of the five legal forward moves), detected by the integrity check ("orders whose status is not the end of their history chain", expected 0), and covered by tests.

| Rule (requirements §2.2; BR-040) | Constraint | Conditional update | Test / check |
|---|---|---|---|
| Six statuses, no others | `CHECK` on `status` | — | — |
| Only the permitted changes; no skipping | History `CHECK` | The `WHERE status = …` | EVAL-030 |
| No re-entering; an action pressed twice records once | History primary key | Second press matches nothing | EVAL-030: two accepts, accept racing reject |
| No going back | — (see above) | Only forward moves exist | Integrity check; tests |
| Reject only from `submitted`, cancel only from `accepted` (REQ-068.3, REQ-071.4) | History `CHECK` | The `WHERE` | Tests |
| A reason for every rejection and cancellation, from the right list (BR-041, BR-046) | History `CHECK` | — | — |
| A preparation time on every acceptance (BR-026; REQ-067.2) | History `CHECK` | — | — |
| No "confirmed" time before acceptance (REQ-031.3) | `orders` `CHECK` | — | — |
| No acceptance of an allergy order without the review (REQ-074.6) | `orders` `CHECK` | `AND (NOT has_allergy_statement OR $reviewed)` | EVAL-034 |
| The product never changes a status (BR-044) | `actor` `CHECK` | — | Test: no timer or read changes an order |
| Status has its history row (NFR-030.1) | Deferred reference | — | Test: a status update without a history row fails at commit |
| Overdue is not a status (REQ-072.3) | Not stored at all: derived from `submitted_at` and the clock | — | — |

*The stronger alternative* is a database *trigger* — a small procedure the database runs on every update, which can see old and new values and so could also forbid going back and forbid any change to an order's copied columns. It is not proposed now: it is procedural code that runs unseen, outside the engine's reviewed SQL (ADR-0005: "integrity-critical statements in plain view"), and a second place where the status table lives. It becomes the right tool if the integrity check ever reports a status that went back, or when a second program writes to this database.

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
- A **deadlock** is two transactions each waiting for a lock the other holds. PostgreSQL detects one and cancels a transaction; the design's aim is that none can form.

*A refinement of ADR-0008's rule 9, stated openly.* The rule says menu commands take the menu lock "exclusively". PostgreSQL offers two exclusive row locks. `FOR NO KEY UPDATE` is used because it excludes exactly what the rule needs excluded — cart commands holding the shared lock, and other menu commands — without also making unrelated inserts wait: starting a cart or recording a staff action inserts a row that refers to the restaurant, and such a reference check is blocked only by the stronger `FOR UPDATE`. (That reference checks take the weakest lock is long-standing PostgreSQL behaviour but was not on the pages read: section 14, not verified item 1. If it were otherwise the only effect would be a short wait.)

### 6.2 The lock-ordering rule

Every command takes its locks in this order and never in another:

| Level | Lock | Taken by |
|---|---|---|
| 0 | Table locks on `carts` and `orders` | Only the reset and the participant-deletion command (section 6.8) |
| 1 | One cart's row, `FOR UPDATE` | Every command that changes, reviews or confirms a cart |
| 2 | The restaurant's row — `FOR SHARE` by cart commands; `FOR NO KEY UPDATE` by menu and settings commands | As named |
| 3 | The restaurant's row in `order_number_counters` | Only the confirm command, on the path that creates an order |

With these rules, which each need a test:

- **L-1. The cart lock is a statement of its own, on the cart's row alone, and is the first statement that reads anything mutable** — `SELECT … FROM carts WHERE id = $1 FOR UPDATE`, selecting by primary key only, joined to nothing (ADR-0008, follow-up caution). Everything else about the cart is read by later statements, which under Read Committed see whatever the transaction it waited for has committed. One read may precede it: the confirm command looks up which cart a review belongs to. That is safe because a review's `cart_id` never changes.
- **L-2. No command locks two carts.** (ADR-0008, rule 2.)
- **L-3. A menu or settings command takes the exclusive menu lock as its first statement, and never locks or writes a cart, a review or an order.** (ADR-0008, rule 9.)
- **L-4. Nothing but a menu or settings command ever updates the `restaurants` row.** This is why the order-number counter and every other counter live elsewhere. If a confirm command updated the restaurant's row while holding the shared lock on it, two confirmations would each hold the shared lock and each wait for the other to release it — a deadlock on the busiest path.
- **L-5. A staff action locks one order's row and nothing else**; its conditional update names the order's row and expected status directly — no subquery, no join (ADR-0008, follow-up caution). Facts about the order that never change (`has_allergy_statement`, `requested_pickup_at`) may be read beforehand and passed as values; the one fact that changes (`status`) is tested only inside the statement that changes it.
- **L-6. No transaction waits for a person or a network call.** The AI provider is never called inside an engine command (ADR-0002), so a lock is held for milliseconds.

**Why no deadlock can form.** A cart command holds a cart (level 1) and waits at most for the restaurant (2) or the counter (3). A menu command holds the restaurant and waits for no cart, by L-3. A confirmation holding the counter waits for nothing further. A staff action holds one order and takes nothing else; the rows it inserts refer to the restaurant, which never waits on the menu lock (section 6.1). Nobody ever holds a later lock while waiting for an earlier one, so no cycle exists. The reset is the one command that touches both carts and the menu; section 6.8 says how it stays inside the rule.

### 6.3 Every writing command

Every transaction is Read Committed. "Clock" means the engine reads its clock once, after its locks are held, so that time spent waiting for a lock does not backdate the command (`ASSUMPTION` DM-3).

| Command | Transaction: locks in order, then work | What a concurrent command sees |
|---|---|---|
| **Start a cart** (a browser's first read) | No lock. `INSERT INTO carts … ON CONFLICT (restaurant_id, holder_key) WHERE NOT is_submitted DO NOTHING`, then read the open cart | Two tabs at once: the second insert waits for the first, then does nothing; both read the same cart (ADR-0009, rule 4) |
| **Add, change or remove a line; empty the cart; set pickup choice, contact details, allergy declaration; record or resolve an over-limit text** | Cart lock → refuse if submitted → shared menu lock → clock → read lines and menu → validate (BR-002…BR-008) → write → `change_count + 1` → commit | Another change to the same cart waits at the cart lock, then applies its intention to the cart as it now stands: different lines both survive; the later change to one line wins (REQ-016.2, .3). Readers see the old cart until commit, then the new one |
| **Build a review** | Cart lock → shared menu lock → clock → read cart, menu, settings → price and check → if the latest review has the cart's current `change_count` and equals the rebuilt one, return it; else insert a new review → commit. Does not advance `change_count` | Two tabs reviewing at once take turns and receive the same review (ADR-0008, rule 3) |
| **Confirm** | Section 6.4 | — |
| **Accept, reject, mark ready, mark collected, cancel** | One conditional `UPDATE orders … WHERE id = $1 AND status = $expected` → if it changed a row, insert the history row → commit. If it changed nothing, read the order and report it as it stands (BR-040) | A second action on the same order waits for the first to commit, then re-checks its condition against the new row and matches nothing |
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
UPDATE order_number_counters SET last_order_number = last_order_number + 1
 WHERE restaurant_id = $restaurant RETURNING last_order_number;          -- 7  the number (6.6)
INSERT INTO orders (…)      SELECT … FROM cart_reviews             WHERE id = $review;   -- 8  the copy
INSERT INTO order_lines (…) SELECT … FROM cart_review_lines        WHERE review_id = $review;
INSERT INTO order_line_options (…) SELECT … FROM cart_review_line_options …;
INSERT INTO order_status_events (…) VALUES (…, NULL, 'submitted', $clock, 'diner');      -- 9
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

**How it works.** `order_number_counters` holds one row per restaurant. Step 7 of the confirmation adds one and takes the result, inside the confirming transaction. The update locks that row until commit, so two confirmations for one restaurant take numbers one after the other; if the transaction fails, the addition is undone with everything else.

**Gaps.** None from failures: a number is used only by an order that committed. Numbers follow the order in which confirmations commit. A gap appears only where the founder later deletes an order (NFR-022.4); numbers are never handed out twice. Whether numbers restart after a reset, and where they start, are DM-1 and DM-2.

**Uniqueness** is guaranteed by `UNIQUE (restaurant_id, order_number)`, not by the counter: if any path produced a duplicate, the insert would fail and the transaction with it.

**The simpler alternative** is a PostgreSQL *sequence* (the mechanism behind identity columns). It never makes transactions wait, but "the value obtained by `nextval` is not reclaimed for re-use if the calling transaction later aborts", so it leaves gaps; and one sequence would give all restaurants a single shared run, where a run for each needs a sequence created per restaurant — schema change as data. The counter row costs a moment's wait between two simultaneous confirmations at one restaurant, which is nothing at thirty orders an hour (NFR-006). *Outgrown when* one restaurant confirms many orders a second — far beyond any stage planned — or at order 999,999, where BR-031's six characters run out and the confirm command fails by constraint rather than issue a seventh digit.

### 6.7 The change stamp (ADR-0010)

**The problem.** Each open tab asks once a second, "has anything I show changed?" The answer must be cheap, must come from committed data, and must never miss a change.

**What it is read from.** No stored stamp exists; it is derived in one statement from values that already change with every relevant commit:

| Tab | Ingredients |
|---|---|
| Dashboard | The restaurant's `menu_revision`; the **count** of the restaurant's rows in `order_status_events` |
| Diner | The restaurant's `menu_revision`; the open cart's `id` and `change_count`; the count of history rows for orders whose cart has this holder key |

Every order created and every status change adds exactly one history row; every cart change advances `change_count`; every menu or settings change advances `menu_revision`. The engine joins the values into one opaque string; its format is `docs/api.md`'s.

Two rules for the implementer, each of which looks optional and is not:

- **A count, never "the newest identifier".** Identifiers are handed out before commit. If staff action A takes identifier 10 and is slow, and B takes 11 and commits first, a stamp of "newest = 11" does not move when A commits — and the dashboard never learns of A. A count rises on every commit, in whatever order they land.
- **An ordinary read computes its stamp before it reads its data.** Under Read Committed the two statements may see different moments. Stamp first: the data is at least as new as the stamp, and the worst case is one unnecessary re-read. Data first: the page could hold old data with a new stamp and stay wrong until something else changed.

Founder deletions lower the counts; the reset also advances `menu_revision`, so a stamp cannot repeat across it.

**Cost and when to revisit.** At Stage A's scale the count runs over at most some thousands of rows and takes well under a millisecond (ESTIMATE). It grows with history, so it is the first thing to revisit: when the stamp read exceeds a few milliseconds or the history passes roughly 100,000 rows, replace the count with a per-restaurant counter row, or take ADR-0010's `NOTIFY` step.

### 6.8 Reset and participant deletion

These two founder commands (NFR-022.1, NFR-022.4) are the only ones that delete, and the reset is the only command that touches carts *and* the menu — outside ADR-0008's command table and, read literally, against its rule that a menu command never writes a cart (section 13, finding F-2). They stay inside the lock order by taking a stronger lock first:

1. `LOCK TABLE carts, orders IN EXCLUSIVE MODE` — the first statement. It waits for every cart command and staff action in flight to finish and holds new ones at their own first statement, before they hold anything. Plain reads continue.
2. Then, for the reset: the exclusive menu lock on each restaurant in the database, in identifier order.
3. Delete, child before parent: order options, order lines, history, orders; review options, review lines, reviews; cart options and lines, unresolved texts, carts; (reset only) the menu, the opening periods and the change history. The deferred reference of section 4.8 lets history and orders go in one transaction.
4. Reset only: each restaurant's row is kept — its identifier, its `code` and its `order_number_counters` row (DM-1) — and its settings and menu are written again from its reference data by the loader (section 9.4), at the next `menu_revision`, which is never set back; `clock_offset` is set to zero (`ASSUMPTION` DM-12).
5. Commit: all of it, or none.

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
| Legal statuses only | Section 5.2, layers 2 and 3 | Layer 1 | "No going back" — check and tests |
| No acceptance without the allergy review (REQ-074.6) | `orders` `CHECK` | The condition in the update | EVAL-034 |
| Unique order number per restaurant (BR-031) | `UNIQUE (restaurant_id, order_number)` | The counter row | Simultaneous confirmations at one restaurant, and at two |
| Menu commands never touch a cart; nothing else updates the restaurant's row (L-3, L-4) | — | Convention | A test per command, by holding the lock and observing who waits |
| No deadlock | Detection only | The lock order | The concurrency suite completes with no deadlock error in the server's log |

The integrity check of REQ-081 is the standing net beneath the third column: it re-derives from stored rows what the tests proved once.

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
| `menu_item_versions (menu_item_id, revision)` and its siblings | The witness's "latest at or before" lookup |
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
| The dashboard stamp's count by restaurant | Section 6.7 | Section 6.7 |
| "My orders": all carts of a holder key | `carts` is small; the open cart is already indexed | `carts` passes about 50,000 rows |
| Unresolved allergy texts of a cart | The table is nearly always empty | It is not |

The thresholds are ESTIMATEs. The evidence to act on is a measured plan (`EXPLAIN ANALYZE`), not the row count.

## 8. Restaurant scoping (ADR-0007)

ADR-0007 is the basis for everything in this section; no requirement is cited because none exists, by the owner's direction. **Nothing here is isolation.** These constraints stop records being *mis-attributed*; they do not stop one restaurant's staff *reading* another's rows, which needs sign-in and is deferred.

**Which records are owned how.** A table carries `restaurant_id` itself when a root command reads it by restaurant, or when its rows refer to two restaurant-owned parents, which composite keys then force to agree. Otherwise it belongs to its restaurant through its one parent.

| Carries `restaurant_id` | Through a parent | Product-wide |
|---|---|---|
| `restaurants` (is one), `opening_periods`, `menu_categories`, `menu_items`, `modifier_groups`, `menu_item_modifier_groups`, `menu_revisions` and the three version tables, `carts`, `cart_lines`, `order_number_counters`, `orders`, `order_status_events` | `modifier_options` (group), `menu_item_dietary_labels` (item), `cart_line_options` (line), `cart_unresolved_allergy_texts` and `cart_reviews` (cart), review lines and options (review), `order_lines` and options (order) | `dietary_labels`, `product_settings` |

**Making a cross-restaurant reference impossible — a significant decision.**

- *The problem.* A request says "add item 507 to cart 81". If item 507 belongs to the second restaurant, an ordinary reference is satisfied — item 507 exists — and the first restaurant's cart now holds the second's dish at the second's price.
- *How it works.* A *composite foreign key* refers to two columns at once. `cart_lines` stores `restaurant_id` once and uses it in both references: `(restaurant_id, cart_id)` must exist in `carts`, and `(restaurant_id, menu_item_id)` must exist in `menu_items`. One value cannot match two different restaurants, so the line's cart and item are provably of one restaurant. The same device ties an item to its category, an item to its groups, an order to its cart and its menu revision, and a history row to its order. The extra `UNIQUE (restaurant_id, id)` on each parent exists to be the target of such references.
- *The simpler alternative.* Plain single-column references and a check in the engine. Less to read; and a forgotten check is invisible with one restaurant, which is ADR-0007's own warning (assessment, point 3).
- *Where it stops, on purpose* ("where practical"). Rows the engine assembles from independent inputs — a cart line, a menu link — are constrained. Rows that are mechanical copies of constrained rows — review lines, order lines and their options — are not: they inherit their restaurant from what they copy, and the scoping tests and the integrity check verify it. Constraining them too would add a column and a unique index to six more tables for a mistake the copy statement cannot make.
- *Outgrown when* two real restaurants share the database: recorded ownership is then not enough, and enforcement — for example PostgreSQL's row security — needs its own decision record (ADR-0007, "Revisit when").

**Scoped uniqueness.** One open cart per holder key *per restaurant*; order numbers unique *per restaurant*; category and item names unique *per restaurant*. Order 1042 may exist at both restaurants.

**A record's restaurant is fixed when it is created** (ADR-0007). No engine statement updates a `restaurant_id`, and wherever children exist the composite references would refuse it.

**Root commands take the restaurant; the rest derive it** (ADR-0007). Reading a cart or order by identifier returns its `restaurant_id`; nothing from outside is trusted to supply it.

**The second-restaurant fixture.** Every integration-test database holds two restaurants, loaded by the loader of section 9.4 from two data files: the reference restaurant, and a second with a different time zone, tax rate, hours and menu — including an item named exactly "Garlic Naan" at a different price — and at least one order, created through the confirm command (ADR-0007, condition 1). The development database holds only the reference restaurant. **What the scoping tests assert:**

1. The second restaurant's items, categories, carts, orders and numbers never appear in the first's menu, queue, finished orders, tracking, change stamp, integrity report or (A3) conversation and cost reports — and the reverse.
2. A direct insert of a cart line joining one restaurant's cart to the other's item is refused by the database; likewise an item in the other's category, and an order on the other's cart.
3. Both restaurants can hold the same order number and the same holder key with an open cart each.
4. An order lookup by number in the configured restaurant never returns the other's order of that number.
5. A menu command for one restaurant advances only its `menu_revision` and does not make the other's cart commands wait.
6. After the whole suite, every copied row (review and order lines) belongs to the same restaurant as its menu item — a query, expected 0.

## 9. Migrations and initialisation

### 9.1 Files, order and naming

dbmate applies files from `db/migrations/`, named `[version]_[description].sql`, in version order, each inside one transaction, and records each version in the table `schema_migrations`. Versions are the timestamps dbmate generates, so files sort in the order they were written. Each file has an `-- migrate:up` and an `-- migrate:down` part; dbmate requires both markers.

- **One migration per step of a slice**, named for what it adds (`…_create_menu.sql`). Tables are created in the order of section 4, because a table must exist before another refers to it; `orders_status_has_history` is added last, after both of its tables exist.
- **A column arrives with the slice that first writes it.** Section 4 shows the whole of Stage A's ordering core; the mapping to architecture §5 is:

  | Arrives with | What |
  |---|---|
  | First slice | Restaurant (without the cutoff), menu, change history, carts, lines and options (without notes), reviews, orders, history, counter — "as soon as possible" pickup only |
  | The next slice (free text, allergy handling, contact details) | `note`, `note_is_allergy_statement`; the allergy declaration columns; `cart_unresolved_allergy_texts`; `has_allergy_statement`, `allergy_reviewed_at` and their `CHECK`; contact columns (DM-11) |
  | Widening within A2 | `opening_periods`, `ordering_cutoff_minutes`, `product_settings` |
  | A3 | Section 11 |
  | A4 | `pickup_scheduled_for`, `requested_pickup_at` |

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

1. **Add, do not alter.** A new column is nullable, or has a constant default (PostgreSQL then records the default without rewriting the table). Example: `has_allergy_statement boolean NOT NULL DEFAULT false` arrives after first-slice orders exist; `false` is true of every one of them, since no free text could reach them.
2. **A rule for new rows first.** A constraint that old rows may not satisfy is added `NOT VALID` — enforced for every new and changed row, not checked against old ones — and validated later, if ever. Example: DM-11.
3. **Never rewrite an order.** No migration changes the copied columns of `orders`, `order_lines`, `order_line_options` or any history row (BR-032). A new fact about old orders is a new nullable column whose absence means "not recorded then".
4. **Change a list by replacing its `CHECK`** in one migration; widen before the code uses a new value, narrow only after no row holds the old one.
5. **Rename and drop in two steps**, in two releases: stop using, then remove.
6. **Separate structure from backfill.** A migration that changes many rows is its own file, after the structural one.
7. Take a dump before applying any migration to the development server after A3 (ADR-0004, disadvantage 4).

Every migration gets the workflow's focused migration review.

### 9.4 Initialisation and reference data

Three kinds of starting data, three routes:

| Data | Route | Why |
|---|---|---|
| Rows the code depends on and that are the same in every database: the four `dietary_labels`, the one `product_settings` row | **Migration** | They are part of what the schema means; a database without them is not at that version |
| The reference restaurant: its row, settings, opening periods, menu, and its `order_number_counters` row | **A founder command — the loader — through the engine**, reading a data file kept in the repository | It is content, and it changes (REQ-001 is loaded in stages; REQ-084 times it). The reset must be able to restore it (NFR-022.1), so a loader must exist anyway; a migration would be a second copy that cannot be re-run. Going through the engine applies the same validation as any change and writes revision 1 of the change history |
| The second restaurant; test carts and orders | **Test fixtures**, calling the same loader with a second data file and the engine's ordinary commands | ADR-0007: the fixture "cannot hold what the rules would refuse" |

The loader is the only code that creates a restaurant (ADR-0007's list of what is not built: no other way to create one). On its own it refuses to load a restaurant whose `code` already exists; writing an existing restaurant's settings and menu again happens only inside the reset (section 6.8).

**Creating a database**, each step one command recorded in `AGENTS.md` (architecture §8.5): start the servers; `dbmate` applies every migration; the loader loads the reference restaurant. The test run does the same against the test server at its start, with both data files, and empties tables between tests.

### 9.5 The guard against destroying the wrong database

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

## 10. Personal and sensitive data, retention and deletion

**What is stored.**

| Data | Where | Nature in Stage A |
|---|---|---|
| Name, phone number | `carts`, `cart_reviews`, `orders` | Made up, by rule (NFR-020.2; BR-030) |
| Allergy declaration, notes, over-limit texts | `carts`, `cart_lines`, `cart_unresolved_allergy_texts`, and their review and order copies | Free text that in real use would be health information; in Stage A fictional, or a consenting volunteer's (NFR-020.4) |
| Holder key | `carts` | A fingerprint of a random token; identifies a browser, not a person |
| Conversations and AI usage | Section 11 | As NFR-022 |

No payment detail is stored anywhere (REQ-030.2); no email or address column exists (REQ-020.1).

**Protection in Stage A** is the isolation of NFR-033 — both database servers reachable only from the founder's machine (ADR-0004) — plus the holder key being stored as a fingerprint. There is no column-level encryption and no restricted database role; both belong to Stage C's "protection, retention and deletion of real customers' data" (requirements §7). This model must not be read as fit for real customer data.

**Retention.** Carts, orders and their records are kept until the founder removes them (NFR-022); nothing expires on a timer, and a cart has no server-side lifetime (ADR-0009, rule 1). No Stage A record outlives 90 days after A5 (NFR-022.3): the founder's reset is how. Database dumps taken before upgrades (ADR-0004) contain the same data and fall under the same limit — a point for the trial procedure, since no table can enforce it.

**Deletion.** Two commands, both real deletions (section 6.8):

- **Reset** (NFR-022.1): no carts, reviews, orders or conversations; the menu and settings as in the reference data.
- **A participant's request** (NFR-022.4): that participant's conversations and "the orders made from them", with their carts, reviews, lines and history. The participant is identified by the holder key of the private window they used (ADR-0009, rule 9) and their conversations. Afterwards the records "can no longer be retrieved"; reports keep their counts. The order numbers are not reused.

This is the one exception to BR-032, as that rule itself states.

**What may be sent to an AI provider** is `docs/ai-design.md`'s to specify. From the data side, two facts are already fixed: Stage A holds no real person's details (NFR-020), and the holder key has no use outside the engine and is never part of any conversation record handed to a provider.

## 11. Conversation, AI-usage and evaluation records — outline

**To be completed with `docs/ai-design.md`.** Nothing below is a table definition. It records what the approved requirements already fix, so that the AI design starts from them; the provider, the conversation design and the shape of a "turn" are open (Group 4).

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
- **Ordering and tracking by SMS, WhatsApp and voice.** A cart is found by `(restaurant_id, holder_key)`, and the key is opaque text the engine stores as given: it is not a cookie and nothing in the schema says "browser". A messaging or voice adapter would supply its own key — a fingerprint of the sender's number or of the call — and `interface` would gain a value. Carts, reviews, the confirmation mechanism, orders and history would not be redone.
- **Staff authentication.** Every status change is a row in `order_status_events` with an `actor`. Later, a staff table and a nullable reference from that row would be added, and `actor`'s fixed value "staff" would be joined by an identity. Orders, their history so far and the state machine would not be redone.

## 13. Assumptions, questions and findings

### 13.1 For the owner, or for the document named — DM-1 to DM-12

None is written into a task yet. Each is to be logged in `docs/open-questions.md` by the main session.

| ID | Question or assumption | Options | Recommendation |
|---|---|---|---|
| DM-1 | **Do order numbers restart after a reset?** NFR-022.1 says a reset leaves "no carts, orders or conversations" and that "evaluation reports already produced are unaffected" | (a) Numbers continue: the counter survives the reset. (b) Numbers restart | **(a).** A number quoted in an earlier report then never comes to mean a different order. Cost: after many resets the demonstration's numbers are larger |
| DM-2 | **The first order number.** BR-031 gives only "unique, at most 6 characters" | (a) 1. (b) 1001, so every number has four digits, as in the records' examples ("order 1042") | **(b)**, as a value in the reference data file — not schema; changed in a minute |
| DM-3 | **The settable clock is a running clock, product-wide, stored as an offset from the database server's time**, and read once per command after its locks are held (NFR-031; ADR-0007's product-wide assumption) | (a) As stated. (b) A frozen clock that stands still until changed. (c) The application's own time as the base | **(a).** Reminders and the overdue mark need time to pass (NFR-031.2); one time source for the application and the founder's terminal commands. For `software-architect` to confirm in architecture §8.1 |
| DM-4 | **A scheduled pickup time (‡, A4) is stored as an exact moment.** A cart left overnight with "6:30 pm" then holds yesterday's 6:30 pm, which is no longer eligible, and the diner chooses again | (a) As stated. (b) Store the time of day and reinterpret it as today's | **(a).** (b) would have the product move a diner's choice to another day unasked |
| DM-5 | **An over-limit allergy text is stored whole so that it survives a reload (REQ-036.2), and the requirements set no upper bound on it.** Two sub-points: the bound, and that the line an over-limit *note* was typed against is not recorded | (a) `docs/api.md` sets a transport ceiling — proposed 10,000 characters; above it the request is refused whole, nothing stored. (b) No ceiling | **(a)**, through `business-analyst` if the owner sees it as a rule rather than a technical limit. The line is not recorded: the mark and the text are what REQ-036 requires |
| DM-6 | **The database stores a SHA-256 fingerprint of the cookie's token, computed by the adapter**, not the token (ADR-0009, rule 3 leaves the choice here) | (a) Fingerprint. (b) The token itself | **(a).** One hash call; a database dump then contains nothing that works as a cookie. `docs/api.md` and the foundations task carry it |
| DM-7 | **Dietary labels are one product-wide list, seeded by migration.** ADR-0007's product-wide assumption names the allergy terms and reason lists, not the labels, though its Consequences, item 8, treats labels as fixed for now | (a) Product-wide. (b) Each restaurant's own, loaded with its menu | **(a)**; changing the list is a migration |
| DM-8 | **Some product-wide lists are not stored as data at all:** the allergy terms (BR-047), the reason lists (BR-041, BR-046 — codes in a `CHECK`), the preparation times (BR-026), the escalation timings (BR-045). They are constants in the engine or the schema; changing one is a reviewed change, not a founder command. NFR-031 does not list any of them as a condition to produce on demand | (a) As stated. (b) Tables the founder can edit | **(a)** |
| DM-9 | **Menus are presented in the order they were loaded**; there is no column to reorder categories, items, groups or options, and a shared group appears in the same position on every item that offers it | (a) As stated. (b) Position columns | **(a)** until a requirement asks for reordering (menu management, Stage C) |
| DM-10 | **A menu item is never deleted outside a reset**; taking a dish off is marking it unavailable, which REQ-004.1 shows to the diner as "Unavailable" | (a) As stated. (b) A "removed from the menu" state that hides it | **(a)**; (b) would be a new requirement |
| DM-11 | **Contact details on first-slice orders (architecture AS-1, still open).** The model works under each option: the columns are nullable and paired. *(a) neither:* the columns arrive with the next slice; from then a `CHECK` "contact details present" is added `NOT VALID`, so new orders must have them and first-slice orders stay as they were. *(b) both:* the columns are `NOT NULL` from the first migration. *(c) phone only:* phone as in (b), name as in (a), and the pairing `CHECK` is dropped | — | No preference from the data model; (a) and (b) are equally clean, (c) is the least tidy |
| DM-12 | **A reset also restores the restaurant's settings and sets the clock back to real time** — "a known starting state" (NFR-022.1 names only carts, orders, conversations and the menu) | (a) As stated. (b) Settings and clock survive a reset | **(a)** |

### 13.2 Findings in accepted records and approved requirements

None blocks this document. Each is reported instead of smoothed over; none changes an accepted record's text, and the owner may judge any of them to be a departure that needs a new record.

| # | Finding | Where | Handled here by |
|---|---|---|---|
| F-1 | "Menu commands take the same lock **exclusively**" — PostgreSQL has two exclusive row locks. The weaker (`FOR NO KEY UPDATE`) meets the rule's purpose and avoids blocking unrelated inserts | ADR-0008, rule 9 | Section 6.1. A refinement, in this document's reading |
| F-2 | "A menu or settings command never locks or writes a cart", and the command table has no row for the **reset**, which reloads the menu *and* deletes carts and orders (NFR-022.1) | ADR-0008, rules 1 and 9 | Section 6.8: table locks first. The rule as written holds for every command except the two founder deletions |
| F-3 | "A history of menu and settings changes, **each with the time it committed**" — a transaction cannot record its own commit time, and NFR-031's settable clock means time does not order events reliably | ADR-0008, follow-up; NFR-031 | Section 4.4: a revision counter orders changes; a real time is kept for reading |
| F-4 | The owner's direction to verify "database identity and credentials" needs the two servers to have different database and role names; the arrangement's sketch sets only passwords | ADR-0004, Acceptance; arrangement, sketch | Section 9.5. For the foundations task |
| F-5 | "Cart commands arriving meanwhile wait for it" (behind a waiting menu command) — whether PostgreSQL queues new shared lockers behind a waiting exclusive one was not verified. Safety does not depend on it; only how long a founder's command could wait under unbroken cart traffic, which NFR-006's load does not produce | ADR-0008, rule 9 | Section 14. The tests assert exclusion, not queueing order |
| F-6 | "ADR-0008's cart change count is an obvious ingredient" of the stamp — true; two less obvious rules are also needed: count, not newest identifier; stamp before data | ADR-0010, rule 2 | Section 6.7. For `docs/api.md` |
| F-7 | "Orders with no recorded confirmation" and "confirmations with more than one order" are to be *reported* by the check — under this model neither can be stored. The check still runs both counts; a non-zero result would mean a constraint was removed | REQ-081.2 | Sections 4.7, 6.9 |
| F-8 | BR-032 says nothing "alters" an order; with the application connecting as a superuser, the database cannot enforce that by access rights in Stage A | BR-032; ADR-0004, arrangement item 5 | Section 4.7: engine, tests and integrity check; a database guarantee with Group 5's restricted role |
| F-9 | The workflow's "applies cleanly … to a database at the previous schema version" passes trivially when that database is empty | Workflow, automated quality checks; architecture §8.5 | Section 9.2: a populated previous version. For the foundations task |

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

**Not verified — each is covered by a named test, and none is a safety assumption without one:**

1. That a foreign-key check takes the weakest row lock, which `FOR NO KEY UPDATE` does not block. Long-standing behaviour, not stated on the pages read. *Test:* a cart is started and a staff action recorded while a menu command holds its lock. If false: a short wait, nothing more.
2. Whether a new `FOR SHARE` request queues behind a waiting `FOR NO KEY UPDATE` (F-5). *Tests assert only* that each excludes the other while held.
3. That `numeric` division by 100 is exact at PostgreSQL's default scale, which the tax `CHECK` relies on; the page shows sixteen fractional digits in an example but states no rule. *Test:* the migration test of section 4.6. If it fails, the constraint is rewritten without division.
4. That a subquery inside a conditional update is re-checked after a wait — not relied on; L-5 forbids it (ADR-0008, follow-up).
5. The stamp read and index thresholds in sections 6.7 and 7 are ESTIMATEs, not measurements.
6. That the official image's two servers accept distinct database and role names through its documented environment settings — standard for that image, not re-read here; confirmed in the foundations task.
7. That the reset's table lock (section 6.8) cannot deadlock with a cart command that already holds its cart: the cart command's later writes need a table-level lock that conflicts with the reset's *waiting* request, and the design relies on PostgreSQL letting a transaction that already holds a conflicting lock go ahead of the waiter. That is how its lock manager is understood to behave; it is not stated on the page read. *Test:* a reset started while a cart command is held between its lock and its write; both complete. If false, PostgreSQL cancels one of the two with a deadlock error and the founder runs the reset again — or runs it with the application stopped.
8. Stated from general knowledge of PostgreSQL and not re-read for this document: that an explicit cast to `varchar(n)` cuts an over-length value without an error; that an `ENUM` type's values can be added but not removed; that `char_length` counts characters and not bytes (which assumes the database's encoding is UTF-8, the official image's default — to be confirmed in the foundations task); and that PostgreSQL does not create an index on the referring columns of a foreign key.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft: conventions; the ordering core's 26 tables with constraints; cart and order state machines; transactions, locks and the RO-1 cases; order numbers; the change stamp; indexes; restaurant scoping under ADR-0007; migrations, initialisation and the destructive-operation guard; data handling; an outline of conversation and AI records to be completed with `docs/ai-design.md`; NFR-032 sentences; assumptions DM-1 to DM-12 and findings F-1 to F-9. | — |
