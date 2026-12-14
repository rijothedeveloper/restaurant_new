# ADR-0006: Web front end and deployables — a React and TypeScript application served by the backend

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-002, REQ-013, REQ-016, REQ-028, REQ-062, REQ-063, REQ-064, REQ-065, REQ-066, REQ-072, NFR-004, NFR-005, NFR-010, NFR-015, NFR-033; workflow (one deployable by default) |
| **Review group** | 2 — the core stack. Depends on ADR-0002 and ADR-0003 |

## Context — the decision and the problem it solves

**Decision needed:** what the screens are built with, and whether building them adds a second program that has to be kept running.

Stage A has three screens: the diner's site (menu, item options, cart, checkout, tracking), the chat beside it, and the staff dashboard. What they must do in the browser is more than show pages:

- a cart open in two views shows a change made in the other within two seconds, without reloading (REQ-016.1); tracking follows the order's status (REQ-028);
- the dashboard sounds an alert when an order arrives, repeats it every thirty seconds for each waiting order, marks an order overdue at sixty seconds, shows within ten seconds that it has lost its connection, and on reconnecting resumes by each order's age (REQ-062 to REQ-066, REQ-072). Much of that must keep working *while disconnected*, so it has to run in the browser;
- the diner site works on a laptop and on an iPhone down to 360 pixels wide, the dashboard in a 1024 × 768 window, with keyboard operation and labelled inputs (NFR-010, NFR-015).

And one thing they need not do: be found. Nothing in Stage A is public or indexed by a search engine (NFR-033.2). The workflow's default is one deployable application; "a second service" must be forced by an approved requirement. The owner's candidate is "Next.js and TypeScript".

## Options considered

### Option A — A React and TypeScript single-page application, built with Vite and served by the backend (recommended)

*React* is a library for building screens from components. *TypeScript* is JavaScript with types checked before the code runs. A *single-page application* loads once and then redraws itself in the browser, fetching data from the backend. *Vite* is the build tool that turns the source into the plain files a browser loads. Those files are then served by the same FastAPI application that serves the data — FastAPI documents this directly: its `app.frontend()` is "for frontend tools that generate static files, like React with Vite", "does not run server-side rendering", and "checks path operations first", so the product's own addresses are unaffected.

Verified on 2026-12-13: React 19.3.1 (MIT), TypeScript 7.0.2 (Apache-2.0), Vite 8.4.2 (MIT; needs Node.js 20.19 or 22.12 and newer). Node.js 26 is the newest long-term-support line; it is needed to build and to develop, not as a running server.

- **For:** one running program and one address for everything — simple cookies, no cross-address permissions, one port to confine under NFR-033. The dashboard's timing logic is typed, falls under the type-check quality gate, and can be unit-tested with a controllable clock. The browser's data types can be generated from the backend's OpenAPI description (FastAPI's documentation names tools for this), so the two languages cannot silently disagree. The components would carry over if Next.js were adopted later.
- **Against:** a second language and toolchain — package manager, type checker, linter, test runner — for the checks, the reviewers and the owner to learn. A single-page application handles loading states, errors and keyboard focus itself, which takes care to keep accessible. No server-side rendering. It also departs from React's own general advice, which is to start "with a framework".

### Option B — Pages rendered by the Python application, with htmx and a little hand-written JavaScript (the simpler alternative)

The backend sends finished HTML; *htmx* (2.0.11, 0BSD licence) swaps parts of the page when something changes; a small script handles sound and timers.

- **For:** one language for nearly everything; no build step and no Node.js; the server is the only place that decides what is shown; forms are accessible by default. The least tooling of any option.
- **Against:** the dashboard's alert, reminder, overdue and connection logic is still JavaScript — now untyped, outside the type check, and testable only by driving a real browser. The chat and the live shared cart are fiddlier. The contract between browser and server becomes fragments of HTML, which are harder to specify in `docs/api.md` and to test exactly; page templates are not type-checked either.
- **Cost to migrate later (B to A):** every screen is rewritten; the engine, the database and their tests are untouched. ESTIMATE: 40–60% of the screen-building effort repeated.

A fair summary: if the dashboard were a list that refreshed itself, B would be the recommendation. What tips it is the amount of requirement-bearing logic that has to live in the browser.

### Option C — Next.js and TypeScript in front of the Python backend (the owner's candidate)

*Next.js* (16.5.1, MIT, maintained by Vercel) is a React framework with its own server, which can prepare pages before they reach the browser (*server-side rendering*). Two forms:

- **C1 — Next.js running its server.** What it buys: pages that search engines read easily and that appear quickly on slow phones; routing by file layout; a large ecosystem. What it costs: a second program to run beside the Python application, two addresses or a relay between them, and a second place where server-side code *can* be written — a standing temptation to put a rule outside the ordering engine. Nothing Stage A requires is among the things it buys.
- **C2 — Next.js exported as static files** and served by the backend. One program again, so the objection to C1 does not apply. Next.js presents this mode as "starting as a static site or Single-Page Application (SPA), then later optionally upgrading to use features that require a server", and says that in it "route transitions happen client-side, this behaves like a traditional SPA". What the export leaves out is what needs Next's own server — among others "Server Actions", "Rewrites", "Proxy", the server-side `cookies` function, and "Dynamic Routes without `generateStaticParams()`". None of that stops Stage A: cookies set by the Python backend work exactly as in Option A, and a tracking page for one order can take its order number as a query parameter or be routed in the browser; it only cannot be a dynamic route of the ordinary kind. What it buys: the owner works in Next.js from the first screen, routing by file layout, and the shortest road to server-side rendering later. What it costs: a framework used mainly as a build tool and router — its split between server and client components and the export's rules must be learned and kept to, for benefits Stage A does not use; and because the export is "an HTML file per route", the backend must map each address to its file (Next's guide shows the rule for a static web server; whether FastAPI's static serving does this without extra work was not verified).
- **Cost to migrate later:** A to C1 — the React components and the types carry over; routing, data fetching and the build change. ESTIMATE: one to two weeks of Stage-A-sized work, worth doing when a public page that needs server-side rendering exists. A to C2 is much the same work without the second program, and C2 to C1 would be less, since routing and the build are already Next's (architect's judgement; not estimated).

### Option D — TypeScript for everything, in one Next.js application

- Evaluated as Option B of ADR-0003. If the owner chose it there, this ADR would be redrafted: Next.js would then be the one program.

### Option E — Another component library (Vue, Svelte)

- Equally able. React is what the owner's candidate is built on, so components and skills transfer.

### Comparison

| | A — React SPA, served by the backend | B — server-rendered + htmx | C1 — Next.js server | C2 — Next.js static export |
|---|---|---|---|---|
| Development complexity | Two languages; typed UI logic | One language; untyped browser logic | Two languages; two places for server code | Two languages; typed UI logic; a framework's rules with its server features off |
| Operational complexity (one person) | One program | One program | Two programs | One program |
| Order integrity (I-1…I-4) | Browser only displays what the engine returns | The same | The same, if no rule leaks into the Next.js server | The same |
| Cost to move away later | To C1: one to two weeks (ESTIMATE) | To A: 40–60% of UI work (ESTIMATE) | To A: remove server features, then similar | To C1: less than from A (not estimated) |

## Decision — recommendation and justification

We propose **Option A**, and with it the count of what runs in Stage A:

- **one application process** — the data interface, live updates however they are delivered (Group 3), the conversation, and the built screens;
- **one PostgreSQL database** (ADR-0004);
- **nothing else**: no separate front-end server, queue, cache, background worker or relay.

Menu loading, test conditions, the evaluation run, the integrity check and the reset are commands in the same codebase, run from a terminal — not services. During development Vite's own development server is used for instant reloading; it is a tool on the developer's machine, not something that is deployed.

This is where the recommendation departs from the owner's stated preference. Next.js is a sound choice in general; in Stage A its distinguishing features serve a public website, and Stage A is by requirement not public. Running its server (C1) would add a second program that no approved requirement forces — the situation the workflow's simplicity rule and the owner's instruction "do not add new infrastructure … merely to accommodate hypothetical future requirements" both address. Option A keeps the part of the preference that carries forward (React and TypeScript) and defers the part that needs a reason.

**How firm this is.** Against C1 the case is firm: it rests on the workflow's rule. Against C2 it is a matter of degree. C2 is also one program and can do everything Stage A needs; A is preferred because it brings fewer concepts and no export rules to work around, while C2 gives the owner's preferred framework from the first screen and a shorter road to server-side rendering later. Both are independently reasonable, so under the brief's rule L-6 the owner's wish to work in Next.js may fairly decide between them. If the owner chooses C2, this ADR is revised to say so; the rest of the architecture — one program, the engine, the JSON contract — does not change.

One rule goes with it, whatever the option: **the browser never computes money and never decides validity.** It shows what the engine returned (REQ-013, REQ-054).

## Estimated costs

- **Stage A:** $0 — everything is open source, and nothing is hosted. Founder time, ESTIMATE: 3–6 hours more than Option B in A0 and A1, for the second toolchain's set-up task and its commands — judgement, on the 4–8 hours per task of requirements §10.4.
- **Indicative, later:** none for A — the built files travel with the backend. C1 would add one more running service to host; its price belongs to the hosting decision (Group 5).

## Learning value

Front-end engineering in TypeScript and React, and automated testing of user-interface logic. Next.js, which the owner listed, is deferred and not ruled out. Learning value did **not** decide this: under L-2 it could not justify a second running program that no requirement needs (C1). Between A and C2, which are both one program, it legitimately could (L-6) — see "How firm this is" under Decision.

## Vendor lock-in and reversibility

No vendor; React, TypeScript and Vite are open source. The direction that stays cheap is the one most likely to be wanted — toward Next.js — because components and types are reused.

## Consequences

- **Gains:** one program and one address; typed and tested browser logic for the dashboard; a JSON contract that `docs/api.md` can state exactly.
- **Costs:** two toolchains in the quality checks; accessibility of a single-page application needs attention from the first screen (NFR-015); no server-side rendering if a public page is wanted later.
- **Future voice and messaging channels:** none of them has a browser screen; they are server-side adapters (ADR-0002) and are unaffected. The dashboard that would show their orders is the one built here. Nothing is built for them now (NFR-032).
- **Follow-up:** the foundations task sets up the TypeScript checks beside the Python ones and the build step that hands the built files to the backend; the design must not rely on browser features that work only on secure (HTTPS or same-machine) addresses, because an iPhone on the founder's network reaches the site over plain HTTP (architecture.md, section 8.3).

## Revisit when

- A public, search-indexed page becomes a requirement (Stage C, M-2) **and** either search visibility or a measured first-load time on a mid-range phone misses a target the owner has set.
- The amount of hand-assembled routing and data fetching becomes a maintenance burden.
- The owner decides ADR-0003 in favour of TypeScript throughout.

## Background for the owner

**What problem it solves.** The ordering rules live on the server, but a good deal of this product has to happen in front of the user, and some of it with no help from the server. At 6:00:30 pm the dashboard must sound again for an order that arrived at 6:00:00 — and nothing arrived from the server at that moment to prompt it. Only code running in the browser can do that, and it must keep doing it if the connection drops.

**How it works.** There are two different moments. At *build time*, on the developer's machine, a tool turns the TypeScript source into ordinary files. At *run time*, the one application hands those files to the browser and then answers its requests for data:

```
build time    TypeScript + React source ──(Vite, on Node.js)──▶ built files: HTML, JavaScript, CSS

run time      Browser ◀── one address ──▶ the application ──▶ PostgreSQL
                        /api/…   data (JSON)
                        /…       the built files
```

With Next.js running its server there would be a second box between the browser and the application, alive at run time. *Server-side rendering* is that box drawing the page before sending it — valuable when strangers and search engines arrive at a public page, and unused when the only visitors are the founder's own devices.

**Why it is appropriate here.** It gives the dashboard's browser-side logic types and tests while adding nothing to what must be started, watched and confined to the founder's machine.

**What would happen without it.** With pages rendered only on the server (Option B), the reminder and overdue logic would still exist in the browser, as an untyped script that the automated checks barely reach — in the part of the product where a missed alert is a failure the brief singles out to be counted (V-3). With Next.js's server (C1), every demonstration would start two programs, and every review would have to confirm that no ordering rule had settled in the second one.

**When we would outgrow the simpler solution.** Option B is outgrown inside Stage A, at the dashboard's alerts (A2 and A4). Option A is outgrown when a public page must be fast and findable for strangers — a Stage C question, to be decided on evidence then.

**Sources** (all checked 2026-12-13). FastAPI, "Frontend" — <https://fastapi.tiangolo.com/tutorial/frontend/>; generating TypeScript clients — <https://fastapi.tiangolo.com/advanced/generate-clients/>. Next.js static exports, unsupported features (page updated 2026-12-02) — <https://nextjs.org/docs/app/guides/static-exports>. React, "Creating a React App" — <https://react.dev/learn/creating-a-react-app>. Registry metadata: <https://registry.npmjs.org/react/latest>, <https://registry.npmjs.org/typescript/latest>, <https://registry.npmjs.org/vite/latest>, <https://registry.npmjs.org/next/latest>, <https://registry.npmjs.org/htmx.org/latest>. Node.js release lines — <https://nodejs.org/en/about/previous-releases>.

## Acceptance

Accepted by the product owner on 2026-12-13: **Option A** — not Option C2, which the Decision section had left open to the owner. The text above is unchanged from what was accepted and is now fixed; "We propose" in the Decision section reads as "We will". The owner's words for this record, as recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0002 to ADR-0006, and directions for the next pass (2026-12-13)":

> ADR-0006 — ACCEPTED
>
> React, TypeScript and Vite.
>
> Serve the built frontend through FastAPI for Stage A.
>
> Keep public marketing websites and future SEO requirements outside the current frontend decision.
>
> Ensure the diner interface is mobile-first and the staff dashboard is suitable for laptops and tablets.

| Owner's direction | Where it will be met |
|---|---|
| "Serve the built frontend through FastAPI for Stage A" | The Decision above: one application process. The decision is made for Stage A |
| "Keep public marketing websites and future SEO requirements outside the current frontend decision" | Nothing in this record decides them. They are taken up, in a new ADR, when a public page becomes a requirement (the first "Revisit when" signal; Stage C, M-2) |
| "Ensure the diner interface is mobile-first" | NFR-010.1: the diner journeys completed in Safari on an iPhone at widths down to 360 pixels; the screen tasks design for that width first. architecture.md section 9 |
| "…and the staff dashboard is suitable for laptops and tablets" | NFR-010.2 and NFR-010.3: Chrome on a laptop, and a tablet-sized 1024 × 768 window with nothing hidden or cut off. architecture.md section 9 |

**A reading, put to the owner by the main session.** Within the approved NFR-010, "mobile-first" is the 360-pixel phone width of NFR-010.1 and "tablets" is the tablet-sized window of NFR-010.3. No tablet device and no touch operation is tested in Stage A (they are the brief's M-7). If more was meant, that is a change to an approved requirement.

The version numbers cited in this record are what was current when it was written; they are not pins. Exact versions are set in the foundations task after the compatibility check in architecture.md section 8.5.
