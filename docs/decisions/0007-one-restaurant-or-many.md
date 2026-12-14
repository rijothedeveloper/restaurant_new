# ADR-0007: One restaurant or many — one restaurant in operation, every record owned by a restaurant, no isolation built

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect (`database-architect` to confirm when `docs/data-model.md` is drafted) |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | Brief D-8, F-5, G-7, G-8, G-9, L-6 and the single-restaurant constraint (§5); BR-012, BR-020, BR-021, BR-022, BR-028, BR-031; REQ-083; NFR-020, NFR-022, NFR-031, NFR-032, NFR-033; requirements §7, "Deliberately left for later"; workflow (ADR triggers: the tenancy model, and who owns which data) |
| **Review group** | 3 — data ownership, identity and integrity. `docs/data-model.md` waits for this decision |

## Context — the decision and the problem it solves

**Decision needed:** whether the product's records say which restaurant they belong to, and how much of serving several restaurants from one system is built in Stage A.

Stage A runs one fictional restaurant. The approved brief says "The initial MVP serves a single restaurant at a single location. Serving many restaurants from one system is a future intention (D-8)", lists many restaurants on one system as F-5 ("Later"), and makes D-8 due "Before the Stage A architecture is approved". On 2026-12-13 the owner directed that three alternatives be evaluated — "1. Strictly single-restaurant architecture. 2. Single-restaurant operation with restaurant-aware data structures. 3. Full multi-tenant SaaS architecture." — on "implementation effort, data isolation, future migration costs, operational complexity and commercial scalability", and added: "My current preference is option 2, subject to your independent assessment." This record tests that preference; it does not start from it.

Terms. A *tenant* is one customer of a shared system — here, a restaurant. *Multi-tenant* means one running system and one database serve many of them. *Isolation* means that one tenant can never see or change another's data, whatever mistake is made elsewhere in the code.

Four things the approved documents settle before any opinion is offered:

1. **This is not one of NFR-032's three later capabilities.** Those are "availability of an individual modifier option; ordering and order tracking through SMS, WhatsApp and voice channels; and staff authentication". So no requirement obliges Stage A to keep many restaurants possible, and NFR-032.3's ban on a "stored item" kept for a later capability does not literally reach a restaurant reference. What does apply is the workflow's general rule — "Code and specification that no requirement asks for is scope creep and is reported as such in review" — and the owner's boundary, recorded in NFR-032's note: "Do not add new infrastructure or production capabilities merely to accommodate hypothetical future requirements." Anything chosen here beyond Option 1 therefore rests on this record alone, not on a requirement.
2. **Separation is placed later.** Requirements §7, "Deliberately left for later", lists under Stage C: "sign-in, roles and permissions for staff; diner accounts; separation of one restaurant's data from another's". Stage A has no sign-in of any kind (NFR-033). (The brief describes Stage C as "One restaurant, one location (OC)" and lists many restaurants on one system as F-5, "Later" — so the two documents place this work in different stages. The difference is reported to the owner; it does not change the choice below, which concerns Stage A only.)
3. **Nothing stored in Stage A ever becomes real data.** It is fictional (NFR-020), a reset returns it to the reference state (NFR-022.1), and none of it is kept more than 90 days after A5 (NFR-022.3). Real data first appears in Stage C, for one restaurant.
4. **A record describing the restaurant exists under every option.** The requirements call the tax rate, the opening hours and the ordering cutoff each "a restaurant setting" (BR-012, BR-021, BR-028), with the default preparation duration and the time zone beside them (BR-022, BR-020), and NFR-031 has the founder change them "without changing the product". They are stored data whichever option is chosen. The options differ only in whether *other* records point at that one.

One difference of wording, reported and not smoothed over: the brief's option 2 is a restraint — "Operate one restaurant, but build nothing that assumes there will only ever be one" — while the owner's is a construction: "restaurant-aware data structures". That phrase can mean very little or a great deal, so Option 2 below says exactly what it would and would not contain.

## Options considered

### Option 1 — Strictly one restaurant (the simpler alternative)

- **In the data:** no record refers to a restaurant. The settings of fact 4 sit in one settings record. An order number is unique across the whole database.
- **In the engine's commands:** none takes a restaurant. **In addresses:** nothing names one. **In tests:** one menu per test database.
- **In operation:** one installation *is* one restaurant. A second restaurant means a second installation — its own process, database and address — or the conversion below.
- **For:** the least to build, read and review; nothing exists that is only half used; it is exactly what Stage A requires.
- **Against:** every query, uniqueness rule and test is written on the assumption of one restaurant, so serving a second from the same system means visiting all of them.
- **Cost to migrate later (to Option 2's shape):** almost entirely code and tests, not data (assessment, point 1). ESTIMATE: 3–5 tasks, about 12–40 founder hours at the 4–8 hours per task of requirements §10.4 — every table, query, command and fixture is touched — plus re-running every integrity test and reassessing the milestones accepted on them (EVAL-030). Done at the start of Stage C it meets no real data; done when a second restaurant appears it adds a migration of the first restaurant's live data (mechanical: every existing row belongs to the one known restaurant) while that restaurant is being supported.

### Option 2 — One restaurant in operation; every record owned by a restaurant (recommended, on three conditions)

**It contains exactly this:**

- **A restaurant record** holding the settings of fact 4 — as under Option 1, but as the thing other records belong to.
- **Ownership.** Everything that belongs to a restaurant says so, directly or through its parent, and the database refuses a record that does not: the menu and all its parts; carts; orders and their histories; conversations and their AI usage. A record's restaurant is fixed when it is created.
- **Uniqueness with a scope.** A browser has one unsubmitted cart *per restaurant* (ADR-0009). For order numbers there is a reading for the owner to settle, not a citation: BR-031 says only that the number is "unique", with no scope. *Proposed reading:* unique within its restaurant — then a number alone does not say which restaurant, so every lookup by order number (a tracking or dashboard address, the founder's retrieval "by order number" in NFR-030.3) is a root command that takes the restaurant like the others below. *The other reading:* unique across the whole product, which is BR-031 exactly as written, needs no restaurant to look a number up, and would have to be re-scoped later if two restaurants are each to have their own run of numbers.
- **The restaurant as an argument.** The few commands that start from nothing — show the menu, find or start a cart, list the queue, find an order by its number, the founder's menu and settings commands — take the restaurant explicitly. A command that acts on an existing cart or order takes that cart's or order's identifier, derives the restaurant from it, and accepts none from outside.
- **One source at run time.** Each adapter learns "which restaurant" from one place: a single configuration value naming the restaurant this installation serves. Not from an address, a cookie, a request, or anything a diner or a model says.
- **A second restaurant in every test database.** The integration tests always run beside a second fictional restaurant with a different menu, prices, tax rate and an order of its own — created through the engine's confirm command like any other, never inserted directly, so that the fixture cannot hold what the rules would refuse — and a handful of tests assert that nothing of it ever appears in the first one's menu, carts, queue, tracking, records or reports.

**It does not contain:** a second restaurant in the demonstration database; any way to create one beyond the test fixture and the reset's reference data; the restaurant in any address, cookie, screen or API contract; any *enforcement* of isolation (no row-level security, no separate schemas or databases); any working-out of the restaurant from a request; accounts, memberships, roles, billing or plan limits; per-restaurant AI settings, spending ceilings or clocks.

- **For:** the part of a later conversion that is expensive — the sweep through every query and test, and the re-proving of integrity — is done once, cheaply, from the first migration. AI cost recorded per conversation (REQ-083) becomes cost per restaurant with no further work, which G-8's margin per restaurant needs.
- **Against:** one more idea in every query and task; nothing in the demonstration ever uses it, so it must be kept true by tests alone; it invites the misreading "multi-tenant is done", and it invites growth (a restaurant in the address, a restaurant switcher) that must be refused.

### Option 3 — Full multi-tenant

Everything in Option 2, plus: the restaurant worked out and verified on every request (from the site's address for diners, from sign-in for staff); isolation enforced by the database itself — for example PostgreSQL's row security policies, which "restrict, on a per-user basis, which rows can be returned by normal queries or inserted, updated, or deleted" — and tested at every entry point; accounts, memberships and roles; onboarding; per-restaurant settings, limits, export and deletion.

- **For:** nothing to convert when a second restaurant signs.
- **Against:** it cannot be built within the approved baseline. Isolation means checking *who is asking*; Stage A has nobody to check — "accounts or sign-in for diners or staff" is on the list of what Stage A is not, and NFR-032 says Stage A "shall build nothing" for staff authentication. Without sign-in the result would be Option 2 plus machinery with nothing to key on. It also pulls Stage C's deferred list forward before any restaurant has agreed to anything (brief L-3; §14, risk 7).

### Comparison

| | 1 — strictly one | 2 — owned records, one in operation | 3 — full multi-tenant |
|---|---|---|---|
| Implementation effort in Stage A | Baseline | ESTIMATE: 3–6 founder hours more, spread over Stage A; no extra task | ESTIMATE: 6–10 further tasks, about 24–80 founder hours; and a change to approved requirements |
| Data isolation | Complete between installations (separate databases); nothing to isolate within one | **None enforced.** Ownership is recorded and its scoping is tested against a second restaurant | Enforced by the database and tested at every entry point — meaningful only with sign-in |
| Future migration cost, to serve a second restaurant from one system | ESTIMATE: 12–40 founder hours of code and tests, integrity re-proved; plus a live-data migration if real orders exist by then | The Stage C additions listed under Consequences; no sweep through what exists | None |
| Operational complexity | Lowest per installation; grows with every restaurant — n processes, databases and upgrades | One installation; one more argument in root commands | One installation, plus onboarding, access and per-tenant operations from the first day |
| Commercial scalability | Two or three restaurants as separate installations; poor at the brief's 5–10 for one person | As Option 1 on the first day; the road to 5–10 on one installation is additions, not rework | Ready earliest — before there is evidence that it is needed |
| Fit with the approved documents | Fits, and is what the workflow prescribes by default | Required by none; needs one requirement added, or an owner-granted exception (assessment, point 7) | Needs the baseline changed substantially |

Bases: the hours are the architect's judgement on requirements §10.4 (25–35 tasks, 4–8 founder hours each), not measurements. Option 2's figure assumes no added task — one more constraint to read in each task, and one fixture and a few scoping tests to review.

## Decision — recommendation and justification

### Independent assessment of the owner's preference

1. **A later conversion is code-and-test work, not data work.** Stage A's data is disposable (fact 3), so nothing is migrated out of it; and when real data exists it belongs to one known restaurant, which is the easiest backfill there is. What costs effort is every query gaining a condition, every uniqueness rule gaining a scope, every test gaining a fixture, and the integrity proofs being run again. The brief's reasoning for D-8 — "Which restaurant owns which data is among the choices hardest to reverse once real orders exist" — therefore overstates the data side and understates the code side. The preference survives, but on different grounds than the ones given for it.
2. **Option 2 delivers the shape of isolation and none of the substance.** With no sign-in, anyone who can open the dashboard can reach everything, under every option. A restaurant reference on a row stops nothing. What it buys is that Stage C *adds* enforcement to queries that already carry their scope, instead of rewriting them first.
3. **The shape decays unless something exercises it.** With one restaurant, a query that forgets its scope returns exactly the right rows, so no demonstration and no ordinary test will ever notice — and an AI implementer takes the shortest path. A reference that nothing checks gives the cost of Option 2 and the conversion bill of Option 1, plus false confidence. The second restaurant in the test database is what makes the choice real; **without it, Option 1 is the more honest design.**
4. **The commercial case is weaker than the brief states, and still points the same way.** A second restaurant does not need any of this: it can be given its own installation under any option. What separate installations cannot carry is the planning figure of 5–10 paying restaurants run by one person — each release and each migration repeated per restaurant, and a database apiece (ESTIMATE: $10–$40 a month each, ADR-0004's unverified figure, before the application's own hosting) against a contribution margin the brief puts at "about $68–$76 a month at $99" (C-11). The brief's risk 6 — "Nothing is validated" — means that day may never come, so the amount staked on it now should be small. Under Option 2 it is.
5. **It stays inside the owner's boundary only in the narrow form above.** That form adds no running part, no capability, no screen and nothing a user can reach — one configuration value is its only setting — so it is neither "infrastructure" nor a "production capability". The moment it grows a restaurant in an address or a way to create restaurants, it is the speculative feature the owner ruled out.
6. **Option 3 is not available in Stage A** without changing approved requirements, and would have nothing to enforce against if it were.
7. **Is Option 2 "building for it now"? In part, yes — and the process does not currently allow that part.** The workflow says to design for the MVP's real scale "and write down the point at which the design should be revisited instead of building for it now", that "Code and specification that no requirement asks for is scope creep", and that every acceptance criterion cites a requirement. The restaurant record and its settings are required (fact 4). The rest of Option 2 — the ownership references, the restaurant argument, the configuration value, the second restaurant in the tests and the tests that use it — serves no approved requirement: it is built now for a need that may not arrive, and its acceptance criteria would have nothing to cite. It is small, and it is not infrastructure or a capability, but it is not nothing, and point 5 must not be read as saying otherwise. Applied as written, the workflow's answer is Option 1 with the "Revisit when" below as the written point. The one argument for doing otherwise is that this deferral, unlike most, grows: a cache or a second process can be added to a finished system at much the same cost at any time, while every task written without ownership adds queries and tests to the later sweep. That argument is real but it is a judgement about cost, not a requirement, and only the owner can turn it into one.

### Recommendation

We propose **Option 2, exactly as defined, on three conditions:**

1. the second restaurant is in every integration-test database;
2. nothing on the "does not contain" list is built;
3. **the owner gives it a basis in the approved documents before any task relies on it** — either (a) one requirement added to the baseline through `business-analyst` and approved by the owner as a change to an approved document, saying that every restaurant-owned record identifies its restaurant, that no Stage A behaviour depends on there being only one, and — as a testable limit — that none of the "does not contain" list exists; or (b) an explicit exception to the traceability rule, granted by the owner for this record and written into it, under which scoping criteria cite ADR-0007 in place of a requirement.

Between (a) and (b) we recommend **(a)**. It leaves the rule "every acceptance criterion cites a requirement" without an exception to remember, gives reviewers an identifier to hold tasks against in both directions — too little scoping and too much — and costs one short requirement and one approval. (b) is quicker and sets the precedent that a decision record can stand in for a requirement.

**If the owner would rather not change the baseline or grant the exception, the recommendation is Option 1**, with conversion at the start of Stage C at the estimate above — a calm moment, before real data. The same holds if the owner prefers not to carry condition 1 or 2.

The owner's preference is, on this assessment, defensible — for three specific reasons: the restaurant already exists in the data as the owner of its settings (fact 4), so the only question is whether other records point at it; pointing at it now costs little and falls mostly on the implementer and the test suite, while doing it later is a sweep plus a re-proof; and it adds nothing that runs. **How firm:** the margin over Option 1 is modest, not decisive — a few founder hours now against a probable, not certain, larger bill later — and Option 1 is the choice that needs no change to anything already approved.

## Estimated costs

- **Stage A:** $0 under every option — no service is involved. Founder time as in the comparison (ESTIMATE).
- **Indicative, later:** Options 2 and 3 serve further restaurants from one installation, at close to no added infrastructure cost each. Option 1 kept as separate installations costs one database and one running application per restaurant — the ESTIMATE in point 4; hosting is unpriced until Group 5.

## Learning value

Database engineering and software architecture: modelling ownership, uniqueness within a scope, and — the more valuable lesson — the difference between recording who owns a row and guaranteeing that nobody else can read it. Learning value does not decide this and cannot carry it. L-6 lets learning objectives influence a choice between independently reasonable alternatives, and adds: "The complexity rule in the approved workflow still applies." Point 7 is that rule. So the lesson is a benefit of Option 2 if the owner gives it a basis, and no part of the case for giving it one.

## Vendor lock-in and reversibility

No vendor. The cheap direction is from 2 to 1: stop passing the argument and the reference becomes a constant. From 1 to 2 is the sweep. From 2 to 3 is additions. Once real orders exist, changing which record owns what is the expensive direction under every option — which is why the ownership list is settled now and the enforcement is not.

## Consequences

- **Gains:** `docs/data-model.md` can be written with ownership and uniqueness scopes fixed; tests that create their own restaurant do not disturb each other; cost and usage can be reported per restaurant from the first paid conversation.
- **Costs:** an argument and a condition that the demonstration never needs; reviewers must check scoping, against the basis the owner chooses under condition 3; a change to the approved baseline, or a recorded exception to a workflow rule.
- **What Stage C would still have to add — so that nobody reads this as "multi-tenant is done":** (1) enforcement of isolation, chosen in its own decision record and tested at every entry point; (2) working out the restaurant from each request — the site's address, the number a caller dialled, a staff member's sign-in; (3) staff sign-in tied to a restaurant, with roles (NFR-033's gate; Group 5); (4) onboarding — creating a restaurant and loading its menu, hours and tax within G-9's eight founder hours (M-1, M-11); (5) billing, plan state and usage counted per restaurant (D-7, M-17); (6) export, retention, deletion and restore for one restaurant alone; (7) live updates, limits and AI spending ceilings per restaurant; (8) deciding which fixed lists — rejection and cancellation reasons, dietary labels — become each restaurant's own.
- **Future voice and messaging channels:** an SMS, WhatsApp or voice adapter would learn the restaurant from the number that was called or texted and pass it to the same root commands; nothing in the engine would change. Nothing is built for them now (NFR-032).
- **Follow-up:** `database-architect` writes `docs/data-model.md` on this basis and decides which records carry the reference directly, whether the keys themselves make a reference across restaurants impossible, and which data is product-wide — `ASSUMPTION`: the settable clock, the AI provider choice and daily spending ceiling (NFR-023), the allergy terms (BR-047) and the reason lists (BR-041, BR-046). Scoping criteria in tasks cite the requirement added under condition 3(a) — or, under 3(b), this record by the owner's recorded exception; until one of the two exists, no task contains them. ADR-0008 scopes its uniqueness rules accordingly; ADR-0009 and ADR-0011 keep the restaurant out of cookies and addresses.

## Revisit when

- A second restaurant is in sight — a signed pilot agreement with a second restaurant, or the owner deciding to offer one. Items 1 to 3 above then need their own decision records before any real data is shared between two restaurants.
- The owner decides that early restaurants will each get their own installation as a matter of policy: Option 2 costs nothing to keep, but the test fixture could then be dropped.
- Reviews show the scoping costs noticeably more than estimated: fall back to Option 1, the cheap direction.

## Background for the owner

**What problem it solves.** Order number 1042 at Example Indian Kitchen is one Butter Chicken, two Garlic Naan at $3.95 and a Mango Lassi, taxed at Tracy's 8.25%. A second restaurant on the same system might — under the proposed reading of BR-031 — also have an order 1042, sell Garlic Naan at $4.50, charge a different tax rate, keep different hours and sit in another time zone. The question is whether the product's records can tell the two apart — and, separately, whether one restaurant's staff could ever *see* the other's.

**How it works.** *Ownership* is the first half: every record can be traced to one restaurant.

```
restaurant ─── its settings: tax rate, time zone, opening periods, cutoff, preparation duration
   ├── menu ─── categories ─── items ─── modifier groups ─── options
   ├── carts ─── lines, allergy statements, reviews
   │      └── order (at most one per cart) ─── lines, status history
   └── conversations ─── messages, AI usage
product-wide, owned by no restaurant: the settable clock · the AI provider choice and spending ceiling · fixed lists
```

(A sketch of who owns what; the tables are `docs/data-model.md`'s.) *Isolation* is the second half: a guarantee, enforced below the application, that a request made for one restaurant cannot touch another's rows even if a query is written wrongly. Option 2 builds the first half and deliberately not the second.

**Why it is appropriate here.** The first half is nearly free at the first migration and tedious afterwards; the second half is meaningless until there is sign-in, which Stage A by requirement does not have.

**What would happen without it.** Under Option 1, nothing at all in Stage A or with the first pilot restaurant. When a second restaurant is to share the system, "which of the two has order 1042?" has to be answered in every query, test and report at once — on a product that by then has a paying customer.

**When we would outgrow the simpler solution.** Option 1 is outgrown at the restaurant that makes separate installations too much for one person to run; no figure for that is offered, because none has a basis yet. Option 2 is outgrown the moment two real restaurants share one database: recorded ownership is then no longer enough, and enforcement must exist before that day.

**Sources.** Product brief §5, §6d (F-5), §12 (C-11), §14 (risk 6), §16 (D-8), §18. Requirements §5.3–5.5, §7 (NFR-020, NFR-022, NFR-031, NFR-032 and "Deliberately left for later"), §10.4. Owner's direction of 2026-12-13, discovery-notes §2. PostgreSQL 18, "Row Security Policies" — <https://www.postgresql.org/docs/18/ddl-rowsecurity.html> (checked 2026-12-13; cited only to show what enforcement would be, not proposed).

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)":

> ADR-0007:
> Accept option 2, restaurant-owned records with single-restaurant operation.
>
> Record this as an architectural exception justified by future commercial scalability and modest implementation cost. Do not create another product requirement.
>
> Use restaurant-scoped database constraints where practical and retain the second fictional restaurant in tests.
> Defer full multi-tenancy.

| Owner's direction | Where it will be met |
|---|---|
| "Record this as an architectural exception … Do not create another product requirement" | Condition 3 is met by route (b): **this record is the owner-granted exception to the workflow's traceability rule.** Tasks and acceptance criteria for restaurant scoping cite ADR-0007; reviewers do not report that work as scope creep. No requirement is added |
| "Use restaurant-scoped database constraints where practical" | `docs/data-model.md` (database-architect): ownership references, and uniqueness scoped to the restaurant — including the order number, the accepted reading of BR-031 |
| "retain the second fictional restaurant in tests" | Condition 1; the foundations and first-slice task plans |
| "Defer full multi-tenancy" | Option 3 and everything on the "does not contain" list stay unbuilt (condition 2) |

The owner also accepted the main session's remaining interpretations as stated (open-questions Q-024 and Q-025).
