# ADR-0003: Backend language and framework — Python, FastAPI and Pydantic

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-013, REQ-041, REQ-053, REQ-080, REQ-083, REQ-085, BR-011, NFR-001, NFR-003, NFR-004, NFR-006; brief §18 (L-2, L-5, L-6) |
| **Review group** | 2 — the core stack. Depends on ADR-0002 |

## Context — the decision and the problem it solves

**Decision needed:** the programming language the one backend application (ADR-0002, as proposed) is written in, and the web framework it is built on.

This is the least reversible choice in the group: every line Codex writes, every automated check, and the owner's ability to read and debug the product follow from it. What the approved requirements ask of it:

- exact money arithmetic — tax worked out once on the subtotal, half a cent rounding up, the same answer every time (BR-011, REQ-013);
- talking to an AI service, with a simulated stand-in, and recording what each conversation cost (REQ-041, REQ-085, REQ-083);
- an evaluation run that executes scripted conversations and produces a report (REQ-080);
- getting an order to the dashboard and a status to the diner within five seconds, however live updates are delivered (Group 3) (NFR-001, NFR-003), and letting the diner see at once that the assistant is working (NFR-004);
- a load of five diners and thirty orders an hour (NFR-006) — so raw speed is not a criterion.

The owner's candidates are "Python and FastAPI", "Pydantic" and "Rust where justified", stated as candidates to be challenged.

## Options considered

### Option A — Python 3.14 with FastAPI and Pydantic (recommended)

*FastAPI* is a Python web framework: it maps web addresses to functions. *Pydantic* is the library it uses to declare the exact shape of the data going in and out, and to reject anything that does not fit.

Verified on 2026-12-13: FastAPI 0.168.0 was released on 2026-12-11 under the MIT licence, requires Python 3.11 or newer, and builds on Starlette (1.6 or newer) and Pydantic (2.9 or newer); its own classifier is still "Development Status :: 4 - Beta" and its version is still 0.x. Pydantic 2.14.4 (2026-11-19) is MIT-licensed and marked Production/Stable. Python 3.14 was first released on 2025-10-07 and receives fixes until October 2030; Python 3.15 came out on 2026-10-09 and is two months old.

- **For:** request and response shapes are declared as typed models, checked automatically, and published as an OpenAPI description (a machine-readable statement of the API) — which reviewers can compare with `docs/api.md` and from which the browser's types can be generated. Asynchronous handling of slow network calls suits a product whose slowest step is waiting for an AI service. The AI providers on the owner's list publish official Python libraries. It is the owner's stated preference, heavily documented, and written fluently by AI implementers.
- **Against:** if the browser side is TypeScript (ADR-0006, as proposed), this makes two languages and two toolchains. FastAPI supplies no database layer, migrations, administration screen or sign-in; each is a separate choice (ADR-0005; authentication later). Asynchronous code has one sharp rule — a single slow, blocking call stalls every request, live updates to the dashboard included, however they are delivered (Group 3) — which needs a review rule. A 0.x framework can change between releases, so versions are pinned and upgraded deliberately. Python does not check types when it runs, so the type-check quality gate is not optional.

### Option B — TypeScript for the backend as well (the simpler alternative: one language)

The backend written in TypeScript on Node.js — most plausibly as a single Next.js application whose server side holds the ordering engine.

- **For:** one language, one toolchain, one linter, one type checker and one test runner for the whole product; types shared between server and browser with nothing generated; one deployable is still possible. The same AI providers publish official TypeScript libraries, so the assistant is no harder to build.
- **Against:** the ordering engine would live inside a user-interface framework's server conventions (rendering modes, caching rules), which change quickly and are harder to reason about alone. JavaScript has no exact decimal number, so money must be whole cents — also the right design in Python, so this is a caution, not a blocker. It is not the language the owner asked to work in, and the owner's learning objectives (AI engineering, backend engineering) are most often practised in Python.
- **Cost to migrate later:** a rewrite of the backend — the engine, the data access and every test. In practice this decision is not revisited within Stages A to C.

### Option C — Python with Django

A larger Python framework that includes a database layer, migrations, an administration screen and sign-in. Django 6.1.4 is current; 5.2 is the long-term-support release until April 2028 (checked 2026-12-13).

- **For:** fewer separate choices; very widely used and stable. Its administration screen would give the founder a ready-made way to change prices, availability and the tax rate (REQ-005, NFR-031), and its sign-in would be at hand when staff authentication becomes due.
- **Against:** it is built around its own database layer, which pulls against keeping the exact SQL of order creation in plain view (ADR-0005) and against the owner's preference for native SQL; typed API contracts need an add-on; and the administration screen is a screen no Stage A requirement asks for (A-44).

### Option D — Go

- **For:** one small compiled program; simple concurrency. **Against:** more hand-written code for the same result, a thinner AI ecosystem, and no advantage at this load. Not on the owner's list.

### Option E — Rust, in whole or for the engine

- **Against:** not justified in Stage A. Nothing is limited by processor speed: the load is thirty orders an hour, and the assistant's response time is dominated by the AI service (NFR-004). Rust is slower to write and to review, and as an engine library it would be a second or third language.

### Comparison

| | A — Python + FastAPI | B — TypeScript throughout | C — Python + Django |
|---|---|---|---|
| Development complexity | Moderate: several small libraries to combine | Lowest in tooling; framework conventions to master | Low: most parts included |
| Operational complexity (one person) | One process | One process | One process |
| Order integrity (I-1…I-4) | Explicit transactions, SQL in view | Achievable; whole-cent money by discipline | Achievable; the database layer decides when SQL is sent |
| Cost to move away later | Rewrite (language); days (framework only) | Rewrite | Rewrite (language); weeks (framework) |

## Decision — recommendation and justification

We propose **Option A**: Python 3.14, FastAPI and Pydantic 2, written in the asynchronous style, with exact versions pinned.

Said plainly: on the approved requirements alone, A and B are both sound, and B has one fewer language. A is recommended because the two are independently reasonable and the tie is broken by things the brief allows to break it — the owner's stated preference, the learning objectives (L-6), and Python's position as the working language of AI engineering and evaluation. **If the owner reads TypeScript more comfortably than Python, Option B is the better choice,** and ADR-0005 and ADR-0006 would be redrafted to match. ASSUMPTION: the owner reads Python at least as comfortably as TypeScript; the documents do not record this.

Python 3.14 and not 3.15: every library proposed here already supports both, but 3.15 is two months old, and 3.14 has a year of fixes behind it and support until 2030.

Two rules go with the decision. The ordering engine imports nothing from FastAPI, so the framework can be replaced without touching the rules (ADR-0002). And money is never a floating-point number anywhere — the exact representation is specified in `docs/data-model.md`.

Not decided here, because they are library choices within the stack (workflow): the dependency manager, test runner, linter and type checker. They are named in the foundations task and recorded in the Commands section of `AGENTS.md`.

## Estimated costs

- **Stage A:** $0. Python, FastAPI and Pydantic are open source under permissive licences (PSF, MIT), with no fee. Founder time: no difference between A and B if the owner knows the chosen language "moderately well"; if it is new, more hours. Requirements §10.4 gives "add 20–40%" for that case, but as an assumption of its estimate 1 (conventional, with no AI assistance); it states no such factor for the AI-assisted estimate 2 that this project follows, so the figure is borrowed here as an indication only — ESTIMATE.
- **Indicative, later:** hosting cost does not depend materially on this choice at Stage C scale (one small process either way). It is priced in the hosting decision (Group 5).

## Learning value

Backend engineering, API design, asynchronous programming, automated testing, and AI engineering in the language where most provider examples and evaluation tooling appear. **Learning value and the owner's preference did influence this recommendation** (L-5): they decide between A and B, which are each reasonable without them. The simpler alternative is set out beside it above.

## Vendor lock-in and reversibility

No vendor: all three pieces are open source and run anywhere. The *language* is close to irreversible — changing it is a rewrite. The *framework* is not: FastAPI could be exchanged for another Python web framework in days, because the engine does not depend on it.

## Consequences

- **Gains:** typed, self-describing API contracts; a natural fit for calling AI services and for the evaluation run; the owner works in the preferred language.
- **Costs:** a second language beside the browser's; the async discipline; several libraries to choose and keep in step; pinned upgrades of a 0.x framework.
- **Future voice and messaging channels:** those adapters are network code — incoming web calls from a messaging supplier, a long-lived audio or text stream to a voice supplier — which asynchronous Python handles. Nothing in this choice closes them off; supplier-specific libraries are for `ai-architect` to verify when Stage B is designed. Nothing is built for them now (NFR-032).
- **Follow-up:** the foundations task sets up the Python checks (tests, lint, type check) and the pinned versions; `AGENTS.md` Commands is filled in by Codex.

## Revisit when

- A *measured* processor-bound bottleneck appears, or a real-time audio path in Stage B or C is not covered by a managed voice service — the point at which Rust (or Go) for one component deserves its own ADR.
- FastAPI shows signs of neglect (for example, no release for twelve months): move to another Python framework.
- Reading or debugging Python is slowing the owner down.

## Background for the owner

**What problem it solves.** A browser sends requests such as "add Butter Chicken, Medium, Regular, quantity 1 to my cart". Something must receive that at an address, check it is well formed, hand it to the ordering rules, and send back the new cart. A web framework does the receiving and replying, so the product's own code is only the rules.

**How it works.** Two different checks happen, and it helps to keep them apart:

```
Browser ──request──▶ FastAPI route ──▶ Pydantic model ──▶ engine command ──▶ database
                     "which address?"   "is it the right   "is it allowed?"
                                         shape?"
```

*Shape* is Pydantic's job: is the quantity a whole number, is the item identifier present? A quantity of "two" or a missing item never reaches the rules. *Permission* is the engine's job: Butter Chicken with no spice level has a perfectly good shape and is still refused, because a spice level is required (REQ-003.1). *Asynchronous* means the program does not stand idle while waiting — like a waiter who takes another table's order while the kitchen cooks, and does not stand at the pass. While one diner's message is with the AI service for three seconds, the same process keeps serving the dashboard.

**Why it is appropriate here.** The slowest things this product does are waits — for the AI service, for the database — and the framework is designed around waits. The typed models double as the written contract between the Python side and the browser side, which two AI systems and their reviewers can check mechanically.

**What would happen without it.** Without a framework, the code would parse web requests by hand — tedious, and a classic source of security mistakes. Without typed models, malformed input would travel deep into the ordering rules before failing, and the API's real shape would exist only in the code.

**When we would outgrow the simpler solution.** The one-language alternative is not something to grow out of; it is a fork taken once. Python itself would be outgrown for a single component only when a measured hot path needs more speed than it gives — nothing in Stages A to C suggests one.

**Sources** (all checked 2026-12-13). Python release status — <https://devguide.python.org/versions/>. FastAPI 0.168.0, package index metadata — <https://pypi.org/pypi/fastapi/0.168.0/json>. Pydantic 2.14.4, package index metadata — <https://pypi.org/pypi/pydantic/2.14.4/json>. Django supported versions — <https://www.djangoproject.com/download/>. Official libraries in Python and TypeScript: OpenAI — <https://developers.openai.com/api/docs/libraries>; Google Gemini — <https://aistudio.google.com/docs/libraries>. Next.js 16.5.1, registry metadata — <https://registry.npmjs.org/next/latest>.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" in the Decision section reads as "We will". The owner's words for this record, as recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0002 to ADR-0006, and directions for the next pass (2026-12-13)":

> ADR-0003 — ACCEPTED
>
> Python 3.14, FastAPI and Pydantic v2.
>
> Python is my preferred backend language and aligns with my existing experience and AI engineering objectives.
>
> Evaluate uv, pytest, Ruff and a static type checker during the development tooling decisions.
>
> Verify compatibility of all selected dependencies.

| Owner's direction | Where it will be met |
|---|---|
| "Python is my preferred backend language and aligns with my existing experience and AI engineering objectives" | This settles the `ASSUMPTION` in the Decision section (architecture.md, AS-4): the owner works in Python by preference and experience. Option B is not taken up, and ADR-0005 and ADR-0006 stand as written |
| "Evaluate uv, pytest, Ruff and a static type checker during the development tooling decisions" | architecture.md section 8.5, the tooling evaluation. These are library choices within this stack, so no further ADR (workflow); they are fixed in the foundations task and recorded in the Commands section of `AGENTS.md` |
| "Verify compatibility of all selected dependencies" | architecture.md section 8.5, the compatibility table; checked again when exact versions are pinned in the foundations task |
