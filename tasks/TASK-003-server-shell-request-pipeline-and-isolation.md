# TASK-003: Start an empty product that fails closed, answers every error in one shape, and shows the demonstration notice

| Field | Value | Set by |
|---|---|---|
| **Status** | Ready | Claude: Draft, Ready, Changes Requested, Reviewed · Codex: In Progress, In Review, Done |
| **Slice** | A0 — Foundations | Claude |
| **Requirements** | No `REQ` — foundations work implements no functional requirement (`tasks/PLAN-A0-foundations.md` section 4). NFR-033 (isolation: .1), NFR-020 (.1, the notice), NFR-015 (.4, the automated accessibility check), NFR-010 (.1 in part: 360 pixels wide). Every other criterion traces to ADR-0002, ADR-0006, ADR-0009 rule 8, ADR-0011 rules 5 and 9, an approved document section, the workflow's automated quality checks, or the owner's decision F-1 of 2026-12-14 | Claude |
| **Architecture documents** | docs/architecture.md §2 ("One request pipeline"), §8.2, §8.3 ("Two run modes", the listener table), §8.4 (security tests), §8.5, §8.6; docs/api.md §3; docs/security.md §2 (SD-2), §8 (items 3, 5, 6), §10 (A-1 to A-5, L-1, L-2), §12, §18 (ST-1, ST-2, ST-11, ST-15); docs/data-model.md §10.4; docs/ui-design.md §1 (the notice), §8, §9; ADR-0006, ADR-0009 rule 8, ADR-0011 | Claude |
| **Depends on** | TASK-002 | Claude |
| **Review level** | Standard | Claude |
| **Focused review** | Authentication (authorisation — every entry point) | Claude |
| **Created** | 2026-12-14 | Claude |
| **Ready on** | 2026-12-18 — TASK-002 is `Done` (merged in pull request 4; recorded in pull request 5), the condition the approved slice plan set; confirmed by the owner in chat | Claude |
| **Branch** | `task/TASK-003-server-shell-request-pipeline-and-isolation` | Codex |
| **Reviewed commit** | — (full SHA, when set to Reviewed) | Claude |
| **Merge commit** | — (full SHA, when set to Done) | Codex |

_The header is shared: each system updates the fields in its "Set by" column. Below it,
the specification belongs to Claude and the implementation notes belong to Codex._

**Recommended reasoning effort for Codex:** High — the product has no sign-in, so what this task builds *is* its access control: where it listens, which requests it answers, and what an error may reveal. Each rule must hold for every address the server can be asked for, including the ones nobody thought of.

## Objective

One command starts an empty product that the owner can open in Chrome and see the demonstration notice — and that refuses to start, or to answer, outside its isolation rules, and never reveals more in an error than a code and a reference.

## Context

Stage A has no accounts. NFR-033 allows that only because the product "shall not be reachable by anyone else": it listens on the Mac's own loopback address and nowhere else. That makes three things security controls rather than conveniences, and all three are built here before any route exists, so that every later route inherits them:

1. **The start command owns the listening socket** and serves only after checking what it is listening on (`docs/security.md` SD-2).
2. **One request pipeline** stands in front of everything the server process serves — pages, static files, API routes, the documentation addresses and unknown addresses (architecture §2).
3. **One exception boundary** is the outermost layer, so no error reaches the framework's or the server's default handler, which would write a traceback containing the database driver's text (architecture §8.2).

TASK-002 delivered the engine's database layer and its fault type. This task adds the server process around the engine and the first page. No `/api` route exists yet: the pipeline and the boundary are proven with handlers that live in the test package. TASK-004 adds the phone-check mode to the same start command and pipeline.

## Implementation scope

- The one start command, in its ordinary mode, and the server's address and port settings.
- The request pipeline: request identifier, `Host` check, size limit, declared-JSON rule.
- The exception boundary; the mapping from engine fault to HTTP problem; the framework's own error replies replaced.
- The application log.
- The front end's one page with the demonstration notice, built by Vite and served by the server process; the Vite development server's configuration.
- The first browser test, with the automated accessibility check.
- The additions to the GitHub Actions workflow named in AC-19.

## Out of scope

- The cookie and the holder key, every `/api/diner`, `/api/staff` and `/api/stream` route, both streams — first slice. No address under `/api` exists after this task.
- The menu, cart, review, order and dashboard screens and their addresses — first slice.
- The phone-check mode, the phone-link rules, the one-client rule — TASK-004. This task must leave the pipeline one place where they go: after the `Host` check and before the size limit.
- Type generation from the OpenAPI document (ADR-0011 rule 7) — with the first `/api` route.
- Rate limits, a content security policy, response security headers — tier T2 (`docs/security.md` §8).
- Any deployment, container image for the application, or hosting configuration.

## Specification

### Behaviour

**1. The start command** (architecture §8.3, "Two run modes"; `docs/security.md` SD-2). It is the only way the server process is started, and is recorded in `AGENTS.md` as "Run the app locally". It accepts no listening address and no port as an argument: both come from settings. The order is fixed:

1. Load the server settings (TASK-002). A missing variable stops here, naming the variable.
2. Read the listening address and port. The address may default to `127.0.0.1`. Refuse — before binding anything, with a non-zero exit and a message saying why — any value that is not exactly `127.0.0.1`: a wildcard (`0.0.0.0`, `::`), a name (`localhost`), IPv6 loopback (`::1`), another loopback address, or any other address.
3. Bind `127.0.0.1` and the port. The process itself creates and binds the socket and hands it to the server; the server is never left to bind from its own options.
4. List the process's own listening sockets and print them.
5. Serve only if that list is exactly the one expected socket. If the list differs, or cannot be made, exit non-zero without answering any request.

The listing step is one function that a test can substitute, so that "differs" and "cannot be made" can be provoked (architecture §8.4). The real one must work on macOS and on Linux, because ST-1 also runs in CI. The application is built by a function that takes its engine as an argument. No start-up step queries the database: no approved document asks for one, and the page is served whether or not the database is reachable.

**2. The request pipeline** (architecture §2; `docs/api.md` §3 and §10; ADR-0009 rule 8; ADR-0011 rule 9). One piece of web-adapter code, applied before routing to every request the process receives. In this order:

1. **Request identifier.** The server generates a short opaque identifier for the request. It is returned in the header `X-Request-Id` on every reply — success or error, page, asset or problem — and is the `request_id` of any problem. An identifier sent by the client is ignored.
2. **`Host` check.** The request is served only if its `Host` header, compared without regard to letter case, is exactly `127.0.0.1:<the configured port>`. A missing, empty or repeated header, `localhost`, `[::1]`, another port, no port, or any other name is refused: 400 `host_not_allowed`.
3. *(TASK-004 adds the phone-link rules here.)*
4. **Size limit.** A body larger than 16 KB — 16,384 bytes — is refused: 413 `request_too_large`. With a `Content-Length` above the limit it is refused before any of the body is read. Without one, it is refused as soon as more than 16,384 bytes have arrived, and no more is read or kept.
5. **Declared JSON.** Every `POST`, whatever its address, must declare `Content-Type: application/json` (a `charset` parameter is allowed); otherwise 415 `unsupported_media_type`.

Then routing. An address that does not exist: 404 `not_found`. An address that exists but not with that method: 405 `method_not_allowed`. A body that fails its model: 400 `malformed_request`, whose `detail` names the field and never repeats what was sent.

**3. The exception boundary and the one error shape** (architecture §8.2; `docs/security.md` L-1, L-2, §8 item 5; `docs/api.md` §3). The boundary is the outermost layer of the HTTP application. Anything raised beneath it — in a handler, in the pipeline, in the framework — is caught there, logged once, and answered:

| Raised | Status | `code` |
|---|---|---|
| An engine fault of kind *unavailable* | 503 | `unavailable` |
| An engine fault of kind *defect*; any other exception | 500 | `fault` |

Every error reply, from the pipeline, from routing or from the boundary, is a problem in the exact shape of `docs/api.md` §3 — `application/problem+json` with `type`, `title`, `status`, `code`, `request_id`, and for `malformed_request` a `detail` — and nothing else: no stack trace, SQL, constraint detail, exception text or file path. The framework's own replies for an unknown address, a wrong method and an invalid body are replaced. No reply is 401 or 403. Debug mode is off in every run mode and cannot be switched on by a setting.

**4. The documentation addresses** (`docs/security.md` §8 item 6). FastAPI's interactive documentation pages and its OpenAPI document address are **switched off**: each answers 404 `not_found` like any unknown address. `docs/security.md` permits the page to stay on; it is off here because nothing uses it yet and the stock page loads its script from a public content network (from general knowledge — confirm, VO-5). Turning it on later is a one-line change that passes through the same pipeline.

**5. The application log** (architecture §8.6; `docs/data-model.md` §10.4, A-1 to A-5; `docs/security.md` L-1, L-2). One named log, by default the file `logs/app.log`, its place read from settings so that a test can read it. Rules, for every logger in the process — the server's own access and error loggers included:

- A request line may hold the time, the request identifier, the method, the path **without its query string**, the status and the duration. Never a header value, a cookie, a body or a query string.
- A fault line holds the request identifier, the exception's type, where it was raised, and — for an engine fault — its kind, SQLSTATE, constraint name and table. Never an exception's message text, for any exception; never a traceback that includes one; never the local variables of a traceback's frames. After a database error, the driver's original exception — with the refused row in its detail — is still held as a local variable in a frame of the fault's traceback (`reviews/TASK-002-qa-review-r1.md`, QA-4), so any formatter or error reporter that records frame locals would write that row.
- Start-up lines hold the listening address and port and the outcome of each check. Never a credential or a connection setting.
- Paths outside a request — the start-up checks — log through the same function under the same rules.

**6. The page** (ADR-0006; `docs/ui-design.md` §1, §8, §9; NFR-020.1). One page at `/`, built by Vite into files the server process serves through the pipeline. It shows, as a band fixed at the top, exactly:

> Demonstration — not a real restaurant. No food will be prepared.

and nothing else of substance. It is laid out for a 360-pixel width with no sideways scrolling, uses no feature a browser offers only over HTTPS, and inserts no markup from data.

**7. The Vite development server** (architecture §8.3 listener table, §8.5). Configured to bind `127.0.0.1` explicitly, and to pass `/api` to the backend so that the first slice has it. What `Host` the backend then receives is VO-4.

### Database changes

None.

### API contracts

No operation is added. This task implements the error half of `docs/api.md` §3 for every address the server can be asked for:

| Condition | Status | `code` |
|---|---|---|
| `Host` is not the product's address | 400 | `host_not_allowed` |
| A body fails its model | 400 | `malformed_request` |
| No such address | 404 | `not_found` |
| The address exists but not with that method | 405 | `method_not_allowed` |
| The body is larger than 16,384 bytes | 413 | `request_too_large` |
| A `POST` not declared as JSON | 415 | `unsupported_media_type` |
| A defect, or anything unexpected | 500 | `fault` |
| The database cannot be reached; a database timeout | 503 | `unavailable` |

Body, for every row (`docs/api.md` §3):

```json
{ "type": "about:blank", "title": "Not found", "status": 404, "code": "not_found", "request_id": "f3b1c2d4" }
```

`GET /` with the correct `Host` answers 200 with the built page.

### Business rules

None. No ordering rule is implemented by this task.

### Error handling

| Condition | Response | State afterwards |
|---|---|---|
| The configured address is not exactly `127.0.0.1` | The start command exits non-zero, saying why | No socket was bound |
| The port is in use | The start command exits non-zero, naming the port | Nothing served |
| The listener list differs from the expected one, or cannot be made | The start command exits non-zero, printing what it found | No request was answered |
| A required setting is missing | The start command exits non-zero, naming the variable and no value | Nothing bound |
| Any condition of the API contracts table | The problem of that row, with `X-Request-Id` | Nothing changed; one log line for 500 and 503 |
| An exception inside the boundary's own handling | Still a 500 `fault` problem, or the connection closed — never a framework or server default page | One log line without message text |

## Acceptance criteria

"ST-n" are the tests of `docs/security.md` §18; "F-1" is the owner's decision of 2026-12-14 recorded in `tasks/PLAN-A0-foundations.md`. Because no route exists yet, criteria that need a handler use one registered **by the test, on the application object the test built** — never a route in application code.

- [ ] **AC-1** (ST-1; NFR-033.1; `docs/security.md` SD-2; architecture §8.3): Given the address setting `0.0.0.0`, `::`, `localhost`, `::1`, `127.0.0.2` or `192.0.2.1`, the start command exits non-zero with a message naming the reason, and no socket was bound. Given a listening address or port passed as a command-line argument, the command rejects the argument.
- [ ] **AC-2** (ST-1; `docs/security.md` SD-2): Given the address `127.0.0.1`, the command binds that address and the configured port, prints the listener, and serves. Given the listing step substituted to return (a) an additional listener, (b) a different address, (c) nothing, or (d) to raise an error, the command exits non-zero and a client that connects meanwhile receives no HTTP reply.
- [ ] **AC-3** (ST-1; NFR-033.1): With the real listing step, on macOS and on Linux: a normal start reports exactly `127.0.0.1:<port>`; and when the process holds a second listening socket of its own, the start is refused.
- [ ] **AC-4** (architecture §8.3, phone-check table, "To be confirmed in the foundations task"; ASGI `server` and `client`): Given the server run with two pre-bound listening sockets, each request reaches the pipeline with the local address and port of the socket that accepted it and the peer's address — shown over real sockets, for both.
- [ ] **AC-5** (ST-2; ADR-0009 rule 8; ADR-0011 rule 9; `docs/api.md` §3): With `Host` set to each of `evil.example`, `localhost:<port>`, `[::1]:<port>`, `127.0.0.1` (no port), `127.0.0.1:<another port>`, an empty value, and with the header absent, the reply is 400 `host_not_allowed` — for the page `/`, a built asset, an unknown address, an address under `/api`, and a test-registered handler, which is never called. With `127.0.0.1:<port>`, in any letter case, the request proceeds.
- [ ] **AC-6** (`docs/api.md` §3; `docs/security.md` L-1): Every reply — 200, 400, 404, 405, 413, 415, 500, 503, page and asset — carries `X-Request-Id`; two requests get different values; a problem's `request_id` equals that header; a value sent by the client in `X-Request-Id` is not echoed.
- [ ] **AC-7** (`docs/api.md` §3): `GET /nothing-here` answers 404 `not_found`; `PUT /` answers 405 `method_not_allowed`; each of FastAPI's documentation and OpenAPI addresses (recorded under VO-5) answers 404 `not_found`. Each body has exactly the members `type`, `title`, `status`, `code`, `request_id` and the media type `application/problem+json`.
- [ ] **AC-8** (`docs/api.md` §3, "Limits"; ST-10 in part): A `POST` declared as JSON with a body of 16,384 bytes passes the size limit; with 16,385 bytes and a `Content-Length` it answers 413 `request_too_large` and the body is not read; sent without a `Content-Length`, in chunks totalling 16,385 bytes or 1 MB, it answers 413 and no more than the limit is held in memory. A test-registered handler at that address is not called in the three refused cases.
- [ ] **AC-9** (ADR-0011 rule 9; `docs/api.md` §3; `docs/security.md` §8 item 3): A `POST` with no `Content-Type`, with `text/plain`, or with `application/x-www-form-urlencoded` answers 415 `unsupported_media_type` — to a test-registered handler, which is not called, and to an unknown address. With `application/json` and with `application/json; charset=utf-8` it proceeds. No reply carries an `Access-Control-Allow-Origin` header, including the reply to an `OPTIONS` request with an `Origin` header.
- [ ] **AC-10** (`docs/api.md` §3 and AP-2; `docs/data-model.md` §10.4 A-3): A test-registered handler with a body model, sent `{"quantity": "MARKER-7f3a"}` where a whole number is required, answers 400 `malformed_request` — not 422 — whose `detail` names `quantity`; the string `MARKER-7f3a` appears neither in the reply nor in the log.
- [ ] **AC-11** (ST-11; `docs/security.md` §8 item 5, L-1, L-2; architecture §8.2): A test-registered handler raises, in turn: an engine fault of kind *defect* with SQLSTATE `23514`, a constraint name and a table, produced by the engine's translation of a driver error whose message, detail and hint contain `MARKER-9c1e`; an engine fault of kind *unavailable*; and a plain exception whose message is `MARKER-9c1e`. The replies are 500 `fault`, 503 `unavailable` and 500 `fault`, each with only the five members. Exactly one log line is written per fault, holding the request identifier, the exception type, where it was raised and — for the engine faults — kind, SQLSTATE, constraint and table. `MARKER-9c1e`, the word `Traceback` and any SQL text appear in no reply and in nothing the process wrote: the application log, standard output or standard error.
- [ ] **AC-12** (architecture §8.2 item 3; `docs/security.md` §8 item 5): The application is constructed with debug off, and no setting or environment variable read by the product turns it on; a fault provoked through the real start command (a test-built application served by it) still produces the problem of AC-11 and no traceback from the server's own error logger.
- [ ] **AC-13** (architecture §8.6; `docs/data-model.md` §10.4 A-1, A-3, A-4): A request to `/?note=MARKER-2b8d` with a `Cookie` header and a JSON body, each containing a marker, leaves a request line in the application log holding the method, the path `/`, the status and the request identifier — and no marker anywhere the process wrote. The log's place is read from settings.
- [ ] **AC-14** (ST-15; ADR-0013 rule 5; `docs/security.md` §12): Started with the runtime connection variable missing, the command exits non-zero with a message that names the variable and contains no value; no line the process writes at start-up contains a credential or a connection setting; the import contract still holds — nothing the server process loads imports the tools or tests-only settings.
- [ ] **AC-15** (NFR-020.1; ADR-0006; `docs/ui-design.md` §1): `GET /` with the correct `Host` answers 200 with the built page, and the page's built assets are served by the same process; both pass through the pipeline (AC-5, AC-6). In Chromium the page shows the visible text "Demonstration — not a real restaurant. No food will be prepared." exactly.
- [ ] **AC-16** (NFR-015.4; NFR-010.1 in part; `docs/ui-design.md` §8, §9): A browser test that starts the product with the real start command and opens `/` at a viewport 360 pixels wide finds the notice visible, no sideways scrolling, and an automated accessibility check reporting no issue of impact critical or serious.
- [ ] **AC-17** (architecture §8.3 listener table, §8.5; `docs/security.md` §2): The Vite configuration names `127.0.0.1` as the development server's host; a test fails if it is changed to `0.0.0.0`, `true` or removed.
- [ ] **AC-18** (ADR-0002 rules 1–3; architecture §2, §8.4): The lint command's import contract passes: the pipeline and the boundary are web-adapter code, the engine imports nothing of them, and the adapter reaches the engine's fault type only through the engine's command interface. A search of the application code finds no route, flag or branch that exists for a test.
- [ ] **AC-19** (F-1 "Frontend TypeScript checks, linting and builds", "pytest unit and integration tests", "Security checks", "Keep local and CI quality commands consistent"; workflow, automated quality checks): The `checks` job gains: the browser needed by the browser test, installed at the pinned version and cached; and — through the existing lint, type-check, unit, integration and build steps, each still the `AGENTS.md` command unchanged — the tests of AC-1 to AC-18, ST-1, ST-2 and ST-11 among them, and the browser test with its accessibility check. No other job, trigger, permission, secret or tool is added; the workflow structure test still passes.
- [ ] **AC-20** (architecture §8.3 listener table; `docs/security.md` §2): The Mac-only checks under "Manual checks excluded from CI" have been run and recorded, and each is entered in the "Checks not run in CI" table of `AGENTS.md`.

## Required tests

Automated; integration set unless marked; all run in CI on Linux as well as locally:

- AC-1, AC-2: the start sequence with each refused address, and with the listing step substituted four ways.
- AC-3, AC-4: real sockets, real listing.
- AC-5 to AC-10: one test per listed value and address kind; the boundary values 16,384 and 16,385 bytes; a chunked body.
- AC-11, AC-12, AC-13: marker tests that search the reply, the application log, and the captured standard output and standard error of the process.
- AC-14: start-up with the variable missing.
- AC-15, AC-16: one browser test through the real start command, with the accessibility check; a Vitest unit test of the notice's text.
- AC-17: a test of the Vite configuration.

**Manual checks excluded from CI:**

| Check | Expected | Performed by |
|---|---|---|
| With the Vite development server running on the Mac, list what listens on its port | Loopback only; no `*` | Codex, on the owner's Mac; recorded |
| With the product started on the Mac, list what listens on its port, and try to connect at each of the Mac's non-loopback addresses | `127.0.0.1` only; every other attempt refused | Codex, on the owner's Mac; recorded |
| Open `http://127.0.0.1:<port>/` in Chrome on the Mac | The notice is shown | The owner, at slice acceptance — not a condition of review |

## Verification obligations

For each: test it, record the finding in the implementation notes, and — if the finding contradicts the approved design — raise it under "Questions / spec issues" and stop that part. Do not work around an approved decision.

| # | Obligation | Source |
|---|---|---|
| VO-1 | **Uvicorn and a pre-bound socket:** that the pinned Uvicorn serves on sockets handed to it and binds nothing itself; that its start-up code runs before it would bind — the reason the check lives in the start command | Architecture §8.3, "Why the start command and not a start-up hook" |
| VO-2 | **The accepting address per request:** whether Uvicorn fills the ASGI `server` value with the address of the socket that accepted the connection (the ASGI specification makes it optional) — AC-4. If it does not, the address must come from the connection itself; it is never taken from `Host`. If it cannot be had reliably at all, stop: TASK-004 depends on it | Architecture §8.3, phone-check table |
| VO-3 | **Uvicorn's error logger:** the exact way it is kept from writing a traceback with the driver's text when an exception reaches it, and that nothing reaches it — AC-11, AC-12 | Architecture §8.2, "Not verified" |
| VO-4 | **`Host` through Vite's proxy:** what `Host` the backend receives for a request proxied from the development server, with and without the proxy's origin-rewriting option; and that the development server binds loopback only. If the proxy can only be made to work by weakening the `Host` check, raise it — do not weaken the check | Architecture §8.5 |
| VO-5 | **FastAPI's documentation addresses:** every address it serves by default for its documentation pages and OpenAPI document, each shown switched off (AC-7); and whether the stock page loads script from a public network | `docs/security.md` §8 item 6; plan |
| VO-6 | That the framework's default validation reply can be replaced as `docs/api.md` §3 needs — AC-10 | `docs/api.md` §11, "Not verified" |
| VO-7 | The accessibility-check package used with Playwright, at its pinned version ("not verified" in the architecture) | Architecture §8.5, sources |

## Definition of done

The [definition of done](../docs/workflow.md#definition-of-done) applies in full. In addition, for this task:

- The focused review passes: authentication and authorisation, every entry point — the reviewer is given this one area and checks that no address the process can serve escapes the pipeline or the boundary.
- Every verification obligation and every manual check has a recorded finding.
- The acceptance-criteria table in the implementation notes names the test for each of ST-1, ST-2 and ST-11, for the slice's security test record (`docs/security.md` SD-4).
- The "Run the app locally" row of `AGENTS.md` holds the start command, and no document or script launches the server any other way.

**Production and real-world actions.** This task must not: deploy anything, or make the product reachable from any address but `127.0.0.1`; open a tunnel or use any hosting or tunnelling service; start or upgrade a paid service; push a branch, open a pull request or change a repository setting without the owner's explicit authorisation for that action; push to `main` directly; install Docker Desktop or change its settings. Fictional data only.

## Constraints and notes for the implementer

- **Fail closed.** Where a check cannot be made, the answer is "do not serve" — never "assume it passed".
- **Nothing skips the pipeline.** Static files, the page, any mounted sub-application and unknown addresses are all behind it. If a framework feature serves something outside it, that feature is not used.
- **The `Host` check is a comparison with one configured value**, not a pattern and not a list of trusted suffixes.
- The size limit must hold for a streamed body; reading the whole body and then measuring it is not the limit.
- Never log `str(exception)`, for any exception. The fault type already has no message field; do not reintroduce one at the boundary.
- Never record the local variables of traceback frames, for any exception (QA-4 of the TASK-002 QA review). AC-11's marker is in the driver error's detail, so a log that captured frame locals fails it.
- A development convenience such as automatic reload is offered only if it goes through the same start command and the same checks; otherwise it is left out.
- The page must not depend on anything a browser withholds over plain HTTP: the iPhone will reach it that way in TASK-004 (architecture §8.3).
- No cross-origin access is enabled; add no CORS middleware.
- Do not add a health, status or version route. Nothing approved asks for one.

## Why it is designed this way

**The start command owns the socket.** The usual way to run this kind of server is its own command line, with the address as an option — and `--host 0.0.0.0`, the most copied line in every tutorial, would put a dashboard with no sign-in on the network. A start-up hook cannot guard against that, because the server runs the application's start-up code before it binds. So the project's own command binds the socket, looks at what is actually listening, and only then serves. *The simpler alternative* — the stock launch with the address in a script — costs nothing to build and leaves NFR-033 resting on nobody ever editing that line. *What it costs:* a small amount of start-up code that must work on two operating systems.

**The boundary is outermost.** A framework's error handler is not the last layer: an exception it handles is also passed up to the server, whose logger writes the traceback — and a database error's text can repeat the row it refused. Putting one boundary outside everything means there is exactly one place where an error becomes a reply and a log line, and that place has no access to the message text.

**The `Host` check, with no sign-in.** A web page the founder visits can point its own name at `127.0.0.1` and have the founder's browser call the local product as if it were that site (DNS rebinding). The browser sends the page's name in `Host`; refusing every name but the product's own closes that door. It matters most for the dashboard, which has no cookie to fall back on.

**Proving it with handlers in the tests.** No route exists yet, and adding one to application code just to exercise the pipeline would be a test hook in the product. Building the application from a function that takes its engine lets a test register its own handler on its own copy.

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
