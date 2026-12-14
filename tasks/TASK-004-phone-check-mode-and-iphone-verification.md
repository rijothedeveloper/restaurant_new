# TASK-004: Add the phone-check mode and prove it on the owner's iPhone

| Field | Value | Set by |
|---|---|---|
| **Status** | Draft | Claude: Draft, Ready, Changes Requested, Reviewed · Codex: In Progress, In Review, Done |
| **Slice** | A0 — Foundations | Claude |
| **Requirements** | No `REQ` — foundations work implements no functional requirement (`tasks/PLAN-A0-foundations.md` section 4). NFR-033 (.1, .3, .5), NFR-010 (.1 in part: the diner site opens in Safari on an iPhone), NFR-020 (.1). Every other criterion traces to ADR-0004, ADR-0009 rule 8, an approved document section, the workflow's automated quality checks, or the owner's decision F-1 of 2026-12-14 | Claude |
| **Architecture documents** | docs/architecture.md §8.3 in full ("Two run modes", "The phone check", the controls table, the comparison of links, the checklist, "What is still assumed"), §8.4 (on-device checks), §13 (AS-2, approved 2026-12-14); docs/security.md §2 (SD-2), §8 item 6, §15, §16, §18 (ST-2, ST-16; SD-4); docs/api.md §3; docs/ui-design.md §1, §8; ADR-0004 (NFR-033 table); ADR-0009 rule 8 | Claude |
| **Depends on** | TASK-003. **Also: the owner, with the iPhone**, for the manual check ST-16 — the task cannot reach `In Review` without it | Claude |
| **Review level** | Standard | Claude |
| **Focused review** | Authentication (authorisation — every entry point and the phone-link boundary) | Claude |
| **Created** | 2026-12-14 | Claude |
| **Ready on** | — | Claude |
| **Branch** | `task/TASK-004-phone-check-mode-and-iphone-verification` | Codex |
| **Reviewed commit** | — (full SHA, when set to Reviewed) | Claude |
| **Merge commit** | — (full SHA, when set to Done) | Codex |

_The header is shared: each system updates the fields in its "Set by" column. Below it,
the specification belongs to Claude and the implementation notes belong to Codex._

**Recommended reasoning effort for Codex:** High — this is the one place where the product deliberately listens beyond the Mac itself. The mode must admit exactly one phone to exactly the diner site, and every way of getting it wrong makes a dashboard with no sign-in reachable by someone else.

## Objective

The owner can open the product's page in Safari on their own iPhone, through a mode that admits that one phone to the diner site only and refuses to run in any other condition — with a recorded check showing that it did.

## Context

NFR-010.1 requires the diner site to work in Safari on an iPhone, and the owner decided the check is made on a real one. An iPhone cannot reach the Mac's loopback address, so for that check — and later for trial participants using the founder's phone — the application, and never the database, is made reachable by that one phone. The owner's direction of 2026-12-13: "Do not assume that an iPhone hotspot alone guarantees network isolation." So isolation rests on what the Mac is configured to do, and the hotspot is treated as untrusted.

The design is approved in `docs/architecture.md` §8.3 (assumption AS-2, approved 2026-12-14) and is implemented here exactly as written there. Read that section in full before starting: its controls table, its seven-step checklist and its list of what is still assumed are the specification, and this task adds only the precision an implementation needs.

TASK-003 delivered the start command, the request pipeline and the one page. This task adds a second mode to the same start command and one more rule to the same pipeline. It is the last foundations task.

## Implementation scope

- The phone-check mode of the start command: its two addresses, its start-up checks, its two listeners.
- The phone-link rules in the request pipeline: the one-client rule and the diner allow-list, decided by the address the connection was accepted on.
- The mode's own check log.
- The checklist and its record form, as files the owner can follow and fill in; the first completed record.
- The on-device findings the approved documents leave to this task.

## Out of scope

- Any trial participant, any device but the owner's own iPhone, any public address, tunnel or hosting.
- Reaching the database from the phone link in any form.
- The cookie's persistence in Safari (`docs/api.md` §2) and the four on-device checks of `docs/ui-design.md` §8 — carried to the first slice, because they need the cookie and the screens. The record form has a place for them.
- The dashboard, the diner screens beyond the one page, every `/api` route — first slice.
- HTTPS, certificates, the `Secure` cookie attribute — tier T2.
- Changing the Mac's network settings, the iPhone's hotspot settings, or Docker Desktop — the owner's own actions during the checklist.

## Specification

### Behaviour

**1. Switching the mode on** (architecture §8.3, "Two run modes" and the controls table). The mode is selected, and its two addresses given, through settings read by the one start command for that run — the **phone-link address** (the Mac's own address on its link to the iPhone) and the **client address** (the iPhone's). The start command still accepts no listening address as an argument. With the mode off, the product behaves exactly as TASK-003 left it. The order is fixed, and any step that fails, or cannot be made, exits non-zero before any request is served:

1. Read and validate. Both addresses are required and each is one IPv4 address written as numbers. Refused: a wildcard, a loopback address, an IPv6 address, a name, a range, the two being equal, and a phone-link address that no interface of this Mac holds.
2. **The interface rule** — the exact rule the architecture leaves to this task. List the machine's network interfaces that have an IPv4 address. The only ones permitted are loopback and the one interface that holds the phone-link address, which must hold no other IPv4 address. Any other interface with any IPv4 address — a self-assigned one included — refuses the start, naming the interface. Print the list.
3. Bind `127.0.0.1` and the phone-link address, IPv4 only, on the configured port — two sockets created by the process itself.
4. List the process's own listeners and print them. Serve only if they are exactly those two.
5. Print the one client address that will be answered, write the record of item 4 to the check log, and serve in the foreground until stopped.

The interface listing, like the listener listing, is one function a test can substitute.

**2. The phone-link rules** (architecture §8.3, controls table, rows 3 and 5; NFR-033.3). One step of the pipeline, after the `Host` check and before the size limit. It decides by **the local address the connection was accepted on** and by **the peer's address** — never by `Host`:

| Accepted on | Rule |
|---|---|
| `127.0.0.1` | Served as in the ordinary mode |
| The phone-link address | Served only if the peer's address is the client address **and** the path is on the diner allow-list. Otherwise refused |
| Anything else, or not known | Refused |

**The diner allow-list** in this task, matched against the same path routing uses: the page `/`; the built assets of that page; any path under `/api/diner/`; the path `/api/stream/diner`. Everything else is off the list — `/staff`, `/api/staff/…`, `/api/stream/staff`, the documentation addresses, and every unknown address. It is a list of what is allowed, not of what is forbidden. A later task that adds a diner page adds its address here, under the same focused review.

**The `Host` check in the mode** accepts exactly two values: `127.0.0.1:<port>` and `<phone-link address>:<port>`. It is additional, and substitutes for neither rule above: a connection accepted on the phone link with a loopback `Host` still gets only the diner site.

`ASSUMPTION TA-2` — **for the owner to confirm when this task is made Ready.** No approved document states how a phone-link refusal is answered. `docs/api.md` §3 says no Stage A reply is 401 or 403 and makes "not yours" indistinguishable from "does not exist". Specified here on that principle: a request refused by the allow-list or by the one-client rule is answered **404 `not_found`**, the same problem as for an unknown address, and no handler is called.

`ASSUMPTION TA-3` — **likewise.** The architecture says the mode "answers one client address only". It is read here as a rule of the phone-link listener: connections accepted on `127.0.0.1` can only come from the Mac itself and are served as in the ordinary mode, so that the founder can use the dashboard on the Mac while a phone uses the diner site.

**3. Logging.** The rules of TASK-003 item 5 apply. A refused phone-link request is logged with its request identifier, the accepting address, the peer address, the path without its query string and which rule refused it.

**4. The check log** (architecture §8.3, after the checklist). The mode's own log, by default `logs/phone-check.log`, its place read from settings. Each time the mode is switched on it appends: the time; the phone-link and client addresses; the interfaces found, with their addresses; the listeners found; the result of each start-up check; and, when the mode stops, the time. A refused start is recorded too, with the check that failed. No credential, and nothing typed by a person.

**5. The checklist and its record form** (architecture §8.3, "The checklist, run each time the mode is switched on"). Two files outside `docs/`, `tasks/` and `reviews/`, their path recorded in the Commands section of `AGENTS.md`:

- **The checklist** — the seven steps of architecture §8.3, each with its expected result and the exact command for the steps made on the Mac (what listens on 5432, 5433 and the product's port; a connection to 5432 and 5433 at the phone-link address; what listens after the mode is switched off).
- **The record form** — the date; the link used (USB cable or Wi-Fi hotspot); the iPhone's model and iOS version; the two addresses; the Docker Desktop version and whether the database checks were re-run (step 3); the result of each of the seven steps; the findings of AC-15; and a section, empty for now, for the on-device checks carried to the first slice. A completed record never contains the hotspot password.

A failed step means the mode stays off and the phone check is not made until the cause is found.

### Database changes

None. The mode does not touch the database or its ports.

### API contracts

No operation is added. In the phone-check mode, on a connection accepted on the phone-link address:

| Condition | Status | `code` |
|---|---|---|
| `Host` is neither `127.0.0.1:<port>` nor `<phone-link address>:<port>` | 400 | `host_not_allowed` |
| The peer is not the client address (TA-2) | 404 | `not_found` |
| The path is not on the diner allow-list (TA-2) | 404 | `not_found` |

Each is the problem of `docs/api.md` §3, with `X-Request-Id`.

### Business rules

None. No ordering rule is implemented by this task.

### Error handling

| Condition | Response | State afterwards |
|---|---|---|
| An address setting is missing or invalid, or the Mac does not hold the phone-link address | The start command exits non-zero, saying which | Nothing bound; the refusal is in the check log |
| Another interface has an IPv4 address | Exits non-zero, naming the interface | Nothing bound; recorded |
| The interface list or the listener list cannot be made, or the listeners are not exactly the two expected | Exits non-zero, printing what was found | No request answered; recorded |
| A phone-link request from another address, or for a path off the allow-list | 404 `not_found`; one log line | No handler called; nothing changed |
| The accepting address of a request is not known | Refused, 404 `not_found` | No handler called |
| The iPhone cannot reach the Mac over either link | The task is set `Blocked` with a `Q-###` for the owner's ruling (architecture AS-2). The home network is not used | The mode stays off |

## Acceptance criteria

"ST-n" are the tests of `docs/security.md` §18; "F-1" is the owner's decision of 2026-12-14 recorded in `tasks/PLAN-A0-foundations.md`. *P* is the phone-link address and *C* the client address; the automated tests use documentation or private addresses for them and substitute the interface and listener listings, or drive the application with the accepting and peer addresses set directly. As in TASK-003, handlers that do not exist yet are registered by the test on the application it built — here at `/staff`, `/api/staff/orders`, `/api/stream/staff`, `/api/diner/menu` and `/api/stream/diner`.

- [ ] **AC-1** (architecture §8.3 controls table, row 1; `docs/security.md` SD-2; NFR-033.1): With the mode on, the start command exits non-zero, saying why and binding nothing, when: either address is missing; *P* is `0.0.0.0`, `127.0.0.1`, `::1`, a name, or an address no interface holds; *C* is a loopback address, a name or a range; or *P* equals *C*.
- [ ] **AC-2** (architecture §8.3 controls table, row 2; NFR-033.1): With the interface listing substituted: loopback plus one interface holding only *P* — the start proceeds and prints both; an additional interface with `192.168.1.20`, or with a self-assigned `169.254.x.x` address — refused, naming that interface; the phone-link interface holding a second IPv4 address — refused; the listing raising an error — refused.
- [ ] **AC-3** (architecture §8.3, listener table and controls table rows 1 and 6; ST-1 as it applies to the mode): The mode binds exactly `127.0.0.1:<port>` and *P*`:<port>`, both IPv4, and prints them with *C*. With the listener listing substituted to return a third listener, only one, an IPv6 listener, or an error, it exits non-zero and answers no request.
- [ ] **AC-4** (architecture §8.3 controls table, row 5; NFR-033.3; `docs/security.md` §15, §16 item 2): On a connection accepted on *P* from peer *C*: `/`, a built asset, `/api/diner/menu` and `/api/stream/diner` are served; `/staff`, `/api/staff/orders`, `/api/stream/staff`, each documentation address of TASK-003 VO-5 and `/nothing-here` answer 404 `not_found`, and the staff handlers are not called. On a connection accepted on `127.0.0.1`, all five test handlers are called.
- [ ] **AC-5** (architecture §8.3 controls table, row 5 — "decided by the local address … the `Host` check is additional and never substitutes"; ST-2): A request accepted on *P* with `Host: 127.0.0.1:<port>` for `/staff` answers 404 and for `/` is served; a request accepted on `127.0.0.1` with `Host:` *P*`:<port>` for `/staff` is served; a request accepted on either address with `Host: evil.example` answers 400 `host_not_allowed`. With the mode off, `Host:` *P*`:<port>` answers 400.
- [ ] **AC-6** (architecture §8.3 controls table, row 3): A request accepted on *P* from any peer other than *C* — another address on the same network, and a loopback address — answers 404 `not_found` for `/` and for `/api/diner/menu`, and no handler is called; the same requests from *C* are served.
- [ ] **AC-7** (NFR-033.3; architecture §8.3 controls table, row 5): None of these, sent on a connection accepted on *P* from *C*, reaches a staff handler or returns anything but a 404 `not_found` problem: `/staff/`, `//staff`, `/STAFF`, `/api/diner/../staff/orders`, `/api/diner/%2e%2e/staff/orders`, `/api/dinerx`, `/api/staff`, `/api/stream/diner/../staff`.
- [ ] **AC-8** (`docs/security.md` SD-2, "fails closed"): A request whose accepting address is absent from what the server provides, or is neither `127.0.0.1` nor *P*, is refused in the mode with 404 `not_found`, and no handler is called.
- [ ] **AC-9** (architecture §8.3, after the checklist; §8.6): After one successful start and one refused start, the check log holds for each: the time, both addresses, the interfaces and listeners found and the result of each check; the refused one names the failed check. A phone-link refusal writes one line to the application log with the accepting address, the peer, the path without its query string and the rule. No log holds a credential or a query string.
- [ ] **AC-10** (architecture §8.3 listener table, "Ordinary mode"): With the mode off, every acceptance test of TASK-003 still passes unchanged, the process binds `127.0.0.1` only, and the phone-link rules refuse nothing.
- [ ] **AC-11** (architecture §8.3 controls table, row 4; ADR-0004, NFR-033 table): Nothing in the mode's code opens, publishes, proxies or connects to the database ports on the phone-link address; the Compose file and its static check are unchanged by this task.
- [ ] **AC-12** (architecture §8.3, the checklist; NFR-033.5): The checklist and the record form exist as Specification item 5 describes, with all seven steps, each expected result and the exact Mac-side commands; their path is in the Commands section of `AGENTS.md`.
- [ ] **AC-13** (ST-16; NFR-033.1, .3; NFR-010.1 in part; NFR-020.1) — **manual, performed by the owner with the iPhone**: one full run of the checklist passes and its completed record is committed. In particular: step 4 — the mode prints the one address and port it listens on and the one client it answers; step 5 — on the Mac, a connection to ports 5432 and 5433 at the phone-link address is refused; on the iPhone, in Safari, the page opens and shows "Demonstration — not a real restaurant. No food will be prepared." with no sideways scrolling, and the dashboard's address `/staff`, the staff API address `/api/staff/orders` and the API documentation address do not open; step 7 — after the mode is switched off, nothing of the product listens except, if restarted in the ordinary mode, `127.0.0.1`.
- [ ] **AC-14** (architecture §8.3 controls table, row 3 — "Once, in the foundations task") — **manual, performed by the owner**: with the mode on for the iPhone, a second device of the owner's joined to the same hotspot cannot open the site at the phone-link address. The result is in the record.
- [ ] **AC-15** (architecture §8.3, comparison of links, "To be confirmed in the foundations task"; AS-2) — **findings recorded, not assumed**: (a) whether the iPhone opens the site over the USB link, and whether over the Wi-Fi hotspot; (b) for USB, the address the Mac gets and whether it works with "Allow Others to Join" off; (c) whether devices on the hotspot can reach one another, and whether another hotspot device can reach the Mac; (d) how to see which devices have joined; (e) the iPhone's model and the width Safari reports for the page.
- [ ] **AC-16** (F-1 "Introduce checks incrementally", "Keep local and CI quality commands consistent", "Document checks that require physical Mac or iPhone verification separately"; workflow, automated quality checks): The tests of AC-1 to AC-11 run in the `checks` job through the existing `AGENTS.md` commands, on a Linux runner, with no real phone link; the workflow file gains no job, trigger, permission, secret or tool, and its structure test still passes. ST-16 and the checks of AC-13 to AC-15 are entered in the "Checks not run in CI" table of `AGENTS.md`, each with who performs it and where its record is kept.

## Required tests

Automated; integration set unless marked; all run in CI on Linux as well as locally:

- AC-1 to AC-3: the mode's start sequence with each refused setting and each substituted listing.
- AC-4 to AC-8: the pipeline driven with the accepting address and the peer address set for each case — one test per path and per address combination listed.
- AC-9: the check log and the application log after a successful and a refused start.
- AC-10: TASK-003's tests, unchanged, with the mode off.
- AC-11: a search of the mode's code and an unchanged Compose check.

**Manual checks excluded from CI** — each needs the physical Mac, the iPhone and the owner:

| Check | Expected | Performed by |
|---|---|---|
| **ST-16** — the seven-step checklist (AC-13) | Every step as expected; the record completed | **The owner**, at the iPhone and the Mac. Codex prepares the commands and the form, and may run the Mac-side commands of steps 3, 5 and 7 while the owner is present |
| Checklist steps 1 and 2 — other networks off, Internet Sharing off, the development server stopped; hotspot password changed, family sharing off | Done | **The owner only.** Codex changes no network, hotspot or sharing setting |
| The second device on the hotspot (AC-14) | Cannot open the site | The owner |
| The link findings (AC-15) | Recorded, whatever they are | The owner, with Codex recording |

The 360-pixel width itself is covered by the automated browser test of TASK-003: no current iPhone is understood to be 360 pixels wide (from general knowledge), so the record states the width actually seen.

## Verification obligations

For each: test it, record the finding in the implementation notes and in the completed record, and — if the finding contradicts the approved design — raise it under "Questions / spec issues" and stop that part. Do not work around an approved decision.

| # | Obligation | Source |
|---|---|---|
| VO-1 | **iPhone reachability:** that the iPhone can open a site served by the Mac over the USB link, or over its hotspot — AC-15 (a), (b). If neither works, the task is `Blocked` for the owner's ruling; the home network is not a fallback | Architecture §8.3, comparison of links; AS-2 |
| VO-2 | **Hotspot client isolation:** whether devices on the hotspot can reach one another and the Mac; how to see which have joined — AC-14, AC-15 (c), (d) | Architecture §8.3, comparison of links |
| VO-3 | That the mode's decision uses the accepting address TASK-003 VO-2 established, on the real phone link — shown by step 5 of the checklist: `/staff` does not open on the iPhone and does open on the Mac | Architecture §8.3 controls table, row 5 |
| VO-4 | How the Mac's interfaces appear during each link — their names, and whether Docker Desktop or any system service keeps an interface with an IPv4 address that the interface rule would refuse. If the rule as specified cannot be passed on the owner's Mac with other networks off, raise it; do not add an exception list | This task, Behaviour item 1 |
| VO-5 | The outbound side (`docs/security.md` §16 item 3): what can be confirmed now — that in the mode the application process opens no connection other than to the database on loopback. The AI-provider part is carried to A3 | `docs/security.md` §16 |
| VO-6 | That Safari reaches the page over plain HTTP at an address written as numbers, with no feature withheld that the page needs | Architecture §8.3; `docs/ui-design.md` §8 |

## Definition of done

The [definition of done](../docs/workflow.md#definition-of-done) applies in full. In addition, for this task:

- The focused review passes: authentication and authorisation — the reviewer is given this one area and checks every entry point on the phone link and the boundary between the two listeners.
- AC-13, AC-14 and AC-15 are met by the documented manual checks above, performed by the owner; the completed record is committed and is the evidence.
- Every verification obligation has a recorded finding.
- The acceptance-criteria table in the implementation notes names the tests and the record for ST-16 and for ST-2 in the mode, so that the slice's security test record (`docs/security.md` SD-4) can be filled in with ST-3 and ST-16 as its only manual entries.

**Production and real-world actions.** Switching the mode on makes the product reachable from one other device. That is permitted only as the approved procedure describes: the owner's own iPhone, the owner present, fictional data, the checklist followed. This task must not: switch the mode on except for that check; use the home network, any other network, a tunnel or a public address; involve any other person or device than the owner's; change the Mac's network, sharing or firewall settings, the iPhone's settings, or Docker Desktop (the owner does those steps); deploy anything; start or upgrade a paid service; push a branch, open a pull request or change a repository setting without the owner's explicit authorisation for that action; push to `main` directly.

## Constraints and notes for the implementer

- **The accepting address decides, never `Host`.** `Host` is text the client chooses. A rule that trusted it would hand the dashboard to anyone who typed a loopback name into a header.
- **An allow-list, not a block-list.** A new address is refused on the phone link until someone adds it deliberately.
- **Fail closed everywhere.** An unknown accepting address, an interface list that cannot be read, a listener that should not be there: each means "do not serve".
- **No exception list for interfaces.** If the owner's Mac shows an interface the rule refuses, that is a finding for the owner (VO-4), not a name to skip.
- The mode is not a deployment mode and gains no option that would make it one: no wildcard, no second client, no range, no "trust the local network" switch.
- Plain HTTP crosses the link. Nothing real is ever typed on the phone (`docs/security.md` §16 item 1) — in this task nothing can be typed at all.
- Keep the two listeners in one process with one pipeline. A second application or a proxy in front would be a new moving part and a second place for the rules to differ.
- The checklist is followed every time the mode is switched on, not only in this task.

## Why it is designed this way

**A mode, not a looser start.** The simpler alternative is no mode at all: start the ordinary server on the phone-link address and follow a checklist by hand. It costs nothing to build. But then nothing refuses a wildcard address, a second device on the hotspot, or the dashboard on the phone — NFR-033 would rest on the hotspot's password and on care, which the owner said not to assume. The mode is one option and a few fixed rules, and the `Host` check was wanted in either case. *What it costs:* a second listener and one more pipeline rule to keep correct, reviewed as an entry-point change every time it is touched.

**Why the accepting address.** Three things could tell the server that a request came over the phone link: the `Host` header, the peer's address, and the local address of the socket that accepted the connection. The first is chosen by the client. The second says who is calling but not which door they used. Only the third is a fact about the server itself — so the allow-list hangs on it, the one-client rule on the peer address, and `Host` is kept as an additional check that stops a foreign web page from calling the site under another name.

**Why the Mac's other networks must be off, and checked.** The mode listens only on the phone link, so another network cannot reach it directly. Refusing to start while one is up removes the cases nobody listed — a bridge, a shared connection, a VPN — instead of reasoning about each.

**What is still assumed after every check** (architecture §8.3): that no unknown device on the hotspot is forging the iPhone's address; that the iPhone relays nothing; that the checklist is followed; and that reading plain-HTTP traffic of fictional data does no harm. The check reduces the risk; it does not remove these.

---

## Implementation notes (Codex)

_Everything below this line is written by Codex. Do not edit the specification above;
raise problems with it under "Questions / spec issues"._

### Summary

What was built.

### Files changed

- …

### Implementation decisions and reasoning

The notable choices made where the specification left room, the alternative considered,
and why this one — written for the product owner to learn from.

### How to run and verify

Exact commands, and what to look for.

### Check results

| Check | Command | Result |
|---|---|---|
| Unit tests | | |
| Integration tests | | |
| Lint | | |
| Type check | | |
| Migration validation | | n/a if no migrations |

Commit the results refer to: `<full SHA>`

### Acceptance criteria → tests

| Criterion | Test(s) |
|---|---|
| AC-1 | `path/to/test_file::test_name` |

### Deviations from spec

Each deviation and the reason, or "None".

### Questions / spec issues

Ambiguities, contradictions, or problems found in the specification, or "None".

### Follow-ups suggested

Things noticed but deliberately not done, or "None".

### Review responses

_Added after each review round._

| Finding | Evaluation | Action taken |
|---|---|---|
| CR-1 | Agreed \| Disputed — reason | … |
