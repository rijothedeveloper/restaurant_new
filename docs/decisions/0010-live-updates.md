# ADR-0010: Live updates to open screens — one held-open connection per tab that says "ask again"

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-005, REQ-016, REQ-028, REQ-034, REQ-060, REQ-062, REQ-063, REQ-064, REQ-065, REQ-066, REQ-072; BR-045; NFR-001, NFR-003, NFR-006, NFR-010, NFR-012, NFR-021, NFR-031, NFR-032; glossary, "Operational"; architecture AS-7 |
| **Review group** | 3 — data ownership, identity and integrity. Builds on ADR-0006; decided together with ADR-0011; uses ADR-0009's cookie |

## Context — the decision and the problem it solves

**Decision needed:** how a screen that is already open learns that something it shows has changed — a new order, a new status, a changed cart — within the approved tolerances.

The tolerances: a new order is in the queue with the alert sounding within 5 seconds "when the dashboard is connected, operational and has sound enabled" (NFR-001); a status change is on the diner's open tracking within 5 seconds (NFR-003); a cart changed in one tab shows in another "within 2 seconds … without reloading" (REQ-016.1); reminders sound at every 30-second point, "each within 5 seconds of that moment" (REQ-063.1); an order is marked overdue "by 6:01:05" (REQ-072.1); a lost connection is shown "within 10 seconds" (REQ-065.1); and on reconnecting, everything outstanding is back "within 5 seconds", each order with its original time (REQ-066.1).

Three things are already fixed. The architecture says what the live-updates component must never do: "Be the record of anything: a browser that missed a message asks the engine again and gets the truth (REQ-066)". The reminders and the overdue mark are acted on *in the browser*, so that they continue while disconnected (ADR-0006). And there is one application process (ADR-0006).

One obligation is open — architecture AS-7. Neither NFR-001 nor REQ-063 is limited to a tab that is in front, and the glossary's "Operational" — "open in its supported browser, loaded without error and showing the queue" — is true of a tab hidden behind another. Browsers deliberately slow hidden tabs. The design must keep the alert and the reminders on time anyway, or say exactly what remains to be proven.

Terms. *Polling* is the page asking the server again every few seconds. *Server-sent events* (SSE) is a web standard in which the page opens one connection and the server keeps it open, sending short messages down it whenever it likes — one way only. A *WebSocket* is a held-open connection that carries messages both ways. A tab is *hidden* when another tab is in front of it or its window is minimised.

## Options considered

### Option A — One held-open, one-way connection per tab, whose messages say only "this changed — ask again" (recommended)

Each open tab holds one SSE connection. Down it the application sends a regular *tick* — once a second — carrying the engine's clock and a *change stamp*: a small value, read from the database through the engine, that is different whenever anything that tab shows has changed. When the stamp is not the one that came with what the page last read, the page fetches the current state with the same ordinary request it used when it first loaded. The tick never carries the data itself.

- **For:** a message from the server is a network event, not a timer, so it is not subject to the timer slowing that defeats polling in a hidden tab — Chrome's own advice for that situation is "Rather than poll a server, consider" server-sent events. The browser reconnects by itself. FastAPI supports it directly ("Added in FastAPI 0.135.0"). A repeated or out-of-order tick does no harm, and a lost one is repaired by the next, a second later, because every tick states the whole truth about whether to look again — nothing depends on any one message arriving. Because the stamp is read from committed data, it does not matter which process made the change: the application, a founder's terminal command or an evaluation run. There is one way of reading state for first load, change, reconnection and restart — so the recovery path is the everyday path.
- **Against:** a connection held open per tab, with a low ceiling over plain HTTP — "the limit is *per browser* and is set to a very low number (6)" — which matters on a laptop where the dashboard and several diner tabs share one browser. One small database read per open connection per second, whether or not anything has changed. A change is seen up to a second after it is saved, not at once. A second, long-lived kind of request to test.

### Option B — Ask again every few seconds (the simpler alternative)

Every screen fetches its state on a timer: the dashboard and tracking every 2 seconds, an open cart every second.

- **For:** the least to build and to debug — every exchange is an ordinary request in the log. Nothing is held open. It works unchanged with any number of processes. A failed fetch *is* the connection indicator. At Stage A's load it is a few requests a second.
- **Against:** it runs on timers, and a hidden tab's timers are slowed. Chrome checks them "once per second" at first — within tolerance — but once a page "has been hidden for more than 5 minutes" and "has been silent for at least 30 seconds" (among other conditions) it checks them "once per minute". A dashboard that has been quiet behind another tab would then learn of a new order up to a minute late, against NFR-001 as approved.
- **Cost to migrate later (B to A):** small, *if* B is built so that one function re-reads state: add the connection and its tick, and replace the timer as the trigger. ESTIMATE: one task, 4–8 founder hours (requirements §10.4).

Said plainly: if NFR-001 and REQ-063 applied only to a dashboard in front, B would be the recommendation. That would be a change to an approved requirement (AS-7, option b) and is not proposed.

### Option C — A two-way socket (WebSocket)

- **For:** not subject to the six-connection ceiling; could carry other traffic later. **Against:** nothing here needs the second direction — everything the browser has to say is an ordinary request. The browser does not reconnect a WebSocket by itself, so that logic is written by hand on timers; and a socket is not covered by the browser's same-origin rules, so its origin must be checked explicitly.
- **Cost to switch later (A to C):** the transport inside one page-side helper and one server endpoint; the messages and everything around them stay. ESTIMATE: under one task.

### Option D — Messages that carry the data (a variant of A or C)

The message contains the new order or the new cart.

- **For:** one request fewer per change. **Against:** a second representation of every order and cart to keep in step with the API; lost messages must then be detected and replayed in order; and it contradicts the fixed point that live updates is never the record of anything. The saving is a local request of a few milliseconds, thirty times an hour.

### Comparison

| | A — held-open, "ask again" | B — polling | C — WebSocket | D — data in the message |
|---|---|---|---|---|
| Development complexity | Moderate: one stream endpoint, one page helper | Lowest | Moderate, plus hand-written reconnection | Highest: replay and ordering |
| Operational complexity (one person) | A limit on tabs per browser; any number of processes | None | As A | As A or C |
| Hidden dashboard tab (AS-7) | Driven by network events — to be proven by the named check | Fails after 5 hidden minutes | As A | As A |
| Missed or repeated message | Repaired by the next tick, a second later | Not applicable | As A, if built the same way | Must be detected and repaired |
| Cost to move away later | To C: under a task (ESTIMATE) | To A: one task (ESTIMATE) | To A: the same | To A: remove the replay |

## Decision — recommendation and justification

We propose **Option A**, under six rules. It is recommended over the simpler Option B for one reason: polling cannot meet NFR-001 for a hidden dashboard tab, and the approved requirements do not exempt one.

1. **One connection per tab**, opened with the browser's built-in mechanism. A diner tab is told about *its* cart and orders, found by ADR-0009's cookie; a dashboard tab about the queue. Over plain HTTP one browser holds at most six connections to one site, and ordinary requests need some of them, so the run instructions keep the product's tabs in any one browser to four or fewer. NFR-006's five diners ordering at once are five separate browsers in any case — one cookie each (ADR-0009) — and whether each then has its own allowance of six is not verified: it is confirmed the first time the load check is run, and if they share one, Option C is the fallback.
2. **One kind of message: the tick**, once a second, carrying the engine's clock and the tab's change stamp. For a dashboard the stamp differs whenever an order has been created or has changed status; for a diner tab, whenever its cart or one of its orders has changed; for both, whenever the menu or the restaurant's settings have. It is read through the engine from committed data on every tick, and every ordinary read returns the stamp that goes with what it returned. What the stamp is made of is `docs/data-model.md`'s — ADR-0008's cart change count is an obvious ingredient. The tick is a real message, not the comment line servers use as a keep-alive, because a comment "is ignored" and wakes no page code.
3. **The page asks again with the ordinary reads of ADR-0011** — whenever a tick's stamp differs from the one its last read returned, every time the connection opens or reopens, and every time the tab becomes visible. A new order therefore reaches a connected dashboard within about a second of being saved, whoever saved it, and a price changed from the founder's terminal reaches an open menu or cart as quickly — well inside REQ-005.1's 60 seconds, with no separate timer.
4. **Timing is worked out from facts, never counted by timers.** At every wake-up — a tick, a message, a timer, the tab coming forward — the dashboard takes each `Submitted` order's submission time and the engine's clock and does whatever is due: sound if a 30-second point has passed since it last sounded for that order, mark overdue from 60 seconds (BR-045). A late wake-up therefore delays a reminder but never loses one, and reminders that fall together are one sound (REQ-063.4). Because the tick carries the engine's clock, a clock set by the founder governs the timings too (NFR-031.2). REQ-066.2 — an order 20 seconds old at reconnection alerts at once and is overdue at 60 — is the same calculation, and so is the diner's five-minute notice on the tracking page (REQ-034).
5. **Nothing is announced from inside a transaction.** The stamp is read from what has been committed (ADR-0008, rule 8), so a screen can never be told of a change that then fails to save, and any number of changes between two ticks cost one re-read.
6. **Connection state.** The dashboard shows "Not connected" (REQ-065.1) when no tick has arrived for five seconds, and until ticks return. That is evaluated in three places, because a timer alone is not enough: on the connection's own error event, which the browser raises when the connection drops; on a one-second timer; and at once whenever the tab becomes visible. Said plainly: in a tab hidden long enough for Chrome to check timers once a minute, and where no error event was raised, the indicator can change up to a minute late — while nobody can see it — and is correct the moment the tab is looked at. If the browser stops retrying, which the standard allows after an error reply, the page opens a new connection itself.

The intervals in rules 2 and 6 are illustrative; `docs/api.md` fixes them.

**The simpler and the fuller variants of the tick.** As proposed, the tick is the whole mechanism. A fuller variant adds a nudge from inside the application the instant a change commits, so that the same process's changes arrive without waiting for the next tick; it saves at most a second, adds a path that works only within one process, and is not proposed. It would be added — ESTIMATE: under one task — only if REQ-016.1's two seconds were measured and missed. The nudge *without* the stamp was this record's first draft and is rejected: a change made by another process, or a failure between saving and announcing, would leave a connected dashboard silent about a new order until something else changed — the missed alert the brief asks to be counted (V-3).

### The hidden tab (AS-7) — what is verified, what is designed, what must be proven

| What Chrome does to a hidden tab (verified 2026-12-13) | Effect | The design's answer |
|---|---|---|
| Checks timers "once per second" | A timer-driven step is up to a second late | Within every tolerance |
| After 5 minutes hidden and 30 seconds silent: checks timers "once per minute" | A poll, or a timer-driven reminder, up to a minute late | Rules 2 and 4: ticks arrive as messages; nothing depends on a timer firing on time |
| *Freezes* the page when Energy Saver is active, the page has "been hidden and silent for more than five minutes" and it is "CPU-intensive": "JavaScript timers and fetch callbacks don't run" | No alert until the tab is shown | Unlikely for this page — Energy Saver works only when the computer is unplugged or its battery is low, and Chrome freezes only pages it judges CPU-intensive, a threshold it does not publish — but the page cannot be sure of it. Checklist: the dashboard's computer on mains power |
| *Discards* the page under Memory Saver: "Chrome deactivates tabs that you aren't currently using" | The page is gone until clicked; then it reloads and REQ-066.4 applies | Chrome's help lists things that keep a tab active, playing audio among them; whether this page's intermittent alerts qualify is not verified. Checklist: the dashboard's address on Chrome's "Always keep these sites active" list, which is the documented way |

**Not verified, and therefore to be proven, not assumed:** that a message's handler runs promptly in a tab hidden for more than five minutes (implied by Chrome's advice, stated nowhere in so many words); that sound started from a hidden tab plays at once; whether a reminder every 30 seconds itself keeps the page out of the once-a-minute state.

**The named check — the *hidden-tab alert check*.** Current Chrome, laptop on mains power, sound enabled; the dashboard hidden behind another tab — and, in a second run, minimised — for at least ten minutes with nothing pending. An order is then confirmed from another browser. Pass: the alert within 5 seconds (NFR-001); over the next three minutes every reminder within 5 seconds of its 30-second point (REQ-063.1) and the overdue mark by 65 seconds (REQ-072.1), read from times the page logs; the queue correct the moment the tab is brought forward. The first half is due with the first alert at A2, the whole at A4, as a documented manual check; the calculation of rule 4 is unit-tested with a controllable clock, including late and missing wake-ups.

**If the check fails:** first, schedule each pending order's next reminders ahead on the browser's audio clock, which takes a start time for a sound; only if that also fails is AS-7's option (b) — a change to "Operational" — put to the owner, with the evidence.

One combination is knowingly weaker: a tab that is hidden *and* has lost its connection is woken only by its own timers, so a reminder for an order it already knows of may be up to a minute late — and no design can tell it of a new order in that state. A computer that is asleep runs nothing at all; the dashboard is then simply not connected, and REQ-066 applies when it wakes.

### What one process means — and when the design stops being enough

Stage A runs one application process (ADR-0006), but this mechanism does not depend on it. Nothing passes from the code that saves a change to the code that holds a connection: each connection asks the database, through the engine, once a second. So no message broker is needed, and three cases that an in-memory announcement would miss are covered by construction:

- **Founder commands**, which run from a terminal in their own short-lived process (ADR-0006): a price, availability, tax, hours or clock change moves the stamp or the clock, and open screens follow at the next tick.
- **An evaluation run**, whichever process it creates its orders from.
- **A second application process**, should one ever be added.

What stops being enough is the cost, not the correctness: one small read per connection per second is nothing at Stage A's handful of connections (NFR-006) and wasteful at some hundreds. The step then is PostgreSQL's own `NOTIFY`, whose messages "are not delivered until and unless the transaction is committed" and reach every listening process, used to prompt the tick while the stamp stays as the safety net — still no new component. ESTIMATE: one task. A separate broker is a step beyond that, with its own decision record.

## Estimated costs

- **Stage A:** $0. Founder time, ESTIMATE: 2–4 hours more than Option B — one more endpoint to read about, and running the hidden-tab alert check twice.
- **Indicative, later:** none in itself. A constraint for the hosting decision (Group 5): the host must allow long-lived responses and keep the application running while a dashboard is open.

## Learning value

How real-time web applications actually behave: what a browser does to a tab nobody is looking at, why a heartbeat is how a lost connection is noticed, and why re-reading the truth beats replaying missed messages — a reliability habit as much as a web one. Learning value did not influence the recommendation.

## Vendor lock-in and reversibility

No vendor; SSE is a web standard, in every browser Stage A supports. Because messages carry no data, the transport can be replaced — by a WebSocket, or by polling — inside one page-side helper and one endpoint.

## Consequences

- **Gains:** one mechanism for the dashboard, tracking and the shared cart; recovery after a dropped connection or a restart is the same code as normal operation (REQ-066, NFR-012.3); the dashboard's timing logic is a pure calculation that can be unit-tested.
- **Costs:** a small database read per connection per second; changes seen up to a second late; a ceiling on tabs per browser until the product is served over HTTPS with HTTP/2, where the limit "defaults to 100"; a manual check that must be repeated when Chrome changes its background behaviour.
- **Future voice and messaging channels:** none of them has an open screen, so none uses this mechanism; an order placed by telephone would reach the dashboard through the same tick, because the stamp follows what the engine has saved and not the interface that asked. Telling a diner by text that an order was accepted would be a different thing — an outbound message, with its own requirements (NFR-021). Nothing is built for them now (NFR-032).
- **Staff sign-in later:** the dashboard's connection is one of the entry points on which the check would be placed (architecture §10); because it carries no order data, the data itself stays behind the ordinary reads.
- **Follow-up:** `docs/api.md` defines the stream, its tick and the intervals; `docs/data-model.md` defines what the change stamp is read from, cheaply; the A2 dashboard task carries the hidden-tab alert check and a set-up checklist (mains power; the "keep active" list; sound enabled); the A4 task says how the founder produces NFR-031's "a dashboard disconnection" — for example a stored switch that the stream consults at each tick, so that the terminal command needs no channel into the running process.

## Revisit when

- The hidden-tab alert check fails, or a Chrome release changes background behaviour.
- Open connections number in the hundreds, or the per-second reads show in database load: take the `NOTIFY` step.
- REQ-016.1's two seconds is measured and missed: add the in-process nudge.
- The tab ceiling is met in real use before HTTPS exists.
- Staff need alerting when no dashboard is open at all — escalation by text or telephone (M-6): that is a new requirement, not a tuning of this mechanism.

## Background for the owner

**What problem it solves.** At 6:00:00 pm order 1042 is confirmed. The dashboard, already open on the counter laptop, must show it and sound within five seconds — and nobody pressed anything on that laptop. The web normally works the other way round: a page speaks first and the server answers.

**How it works.**

```mermaid
sequenceDiagram
    participant E as Ordering engine
    participant L as Live updates
    participant B as Dashboard tab
    Note over L,B: one connection, held open since the page loaded
    L->>E: every second: the clock and the queue's change stamp?
    L--)B: tick — 5:59:59 pm, stamp 57
    E->>E: order 1042 saved (committed) — by any process
    L->>E: the clock and the stamp?
    L--)B: tick — 6:00:00 pm, stamp 58
    B->>E: 58 is not 57: the ordinary read of the queue (through the staff adapter)
    E-->>B: order 1042, submitted 6:00:00 pm — stamp 58
    B->>B: show it and sound the alert
    L--)B: tick — 6:00:30 pm, stamp 58
    B->>B: 1042 is 30 seconds old and still Submitted: sound the reminder
    L--)B: tick — 6:01:00 pm, stamp 58
    B->>B: 60 seconds old: mark it Overdue and sound again
```

The tick is a metronome the server keeps, so that the page is woken regularly even when the browser has slowed the page's own timers — and each beat says "the queue is at 58". It is not the news itself: a page that hears a number it has not seen turns round and looks. A page that misses a beat hears the same number on the next.

**Why it is appropriate here.** The brief singles out the missed alert as the failure to count (V-3), and a laptop behind a till is exactly where a tab ends up hidden. A design that works only while someone is looking at the tab would pass a demonstration and fail a Friday evening.

**What would happen without it.** With polling alone, the dashboard is prompt for the first five minutes after staff switch to another tab, then silently up to a minute late — the kind of fault that appears only in real use.

**When we would outgrow the simpler solution.** Polling is outgrown at the first hidden tab. This design is outgrown when there are too many open connections to ask the database for each every second, or when alerts must reach staff with no dashboard open.

**Sources** (all checked 2026-12-13). Chrome for Developers, timer throttling in Chrome 88 (the three throttling states; "Rather than poll a server, consider" web sockets and server-sent events) — <https://developer.chrome.com/blog/timer-throttling-in-chrome-88>; Page Lifecycle API (frozen and discarded states; last updated 2026-10-16) — <https://developer.chrome.com/docs/web-platform/page-lifecycle-api>; freezing on Energy Saver, from Chrome 133 — <https://developer.chrome.com/blog/freezing-on-energy-saver>; autoplay policy — <https://developer.chrome.com/blog/autoplay>. Google Chrome Help, Memory Saver and Energy Saver, and the "Always keep these sites active" list — <https://support.google.com/chrome/answer/12929150>. MDN, "Using server-sent events" (the limit of six; comment lines; last modified 2026-09-03) — <https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events>; Page Visibility API — <https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API>; `AudioScheduledSourceNode.start()` — <https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/start>. WHATWG HTML Standard, "Server-sent events" (reconnection; failing on a reply that is not 200) — <https://html.spec.whatwg.org/multipage/server-sent-events.html>. FastAPI, "Server-Sent Events" — <https://fastapi.tiangolo.com/tutorial/server-sent-events/>. PostgreSQL 18, `NOTIFY` — <https://www.postgresql.org/docs/18/sql-notify.html>; asyncpg, `add_listener` — <https://magicstack.github.io/asyncpg/current/api/index.html>. Not verified: the points listed under "Not verified" above; Safari's treatment of a held-open connection when an iPhone's browser goes to the background (the tracking page re-reads on becoming visible in any case); whether separate browser profiles have separate connection ceilings; WebSocket connection limits.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)":

> ADR-0010:
> Accept Server-Sent Events as the preferred implementation.
> Validate background-tab behavior, reconnection, missed updates and audible alerts during implementation.
> Do not assume the five-second target is proven.

| Owner's direction | Where it will be met |
|---|---|
| "Validate background-tab behavior, reconnection, missed updates and audible alerts during implementation" | Test obligations in the tasks that build the dashboard: the hidden-tab alert check named in this record, plus reconnection, a missed update repaired by the next tick, and the alert sound |
| "Do not assume the five-second target is proven" | NFR-001, NFR-003, REQ-063 and REQ-072 stay unproven for a hidden tab until those checks pass; architecture AS-7 stays open |

The owner also accepted the main session's remaining interpretations as stated (open-questions Q-024 and Q-025).
