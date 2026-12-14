# ADR-0011: API style and how clients integrate — JSON over HTTP: things to read, engine commands to change, outcomes as typed answers

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-003, REQ-013, REQ-021, REQ-023, REQ-024, REQ-036, REQ-041, REQ-046, REQ-054, REQ-067; BR-055; NFR-032; architecture §8.2; workflow (ADR trigger: the style of the public API or how clients integrate) |
| **Review group** | 3 — data ownership, identity and integrity. Builds on ADR-0002, ADR-0003 and ADR-0006 (accepted); decided together with ADR-0010; carries ADR-0008's outcomes and ADR-0009's cookie. `docs/api.md` waits for it |

## Context — the decision and the problem it solves

**Decision needed:** the style of the interface between the browser application and the backend — how requests are shaped, how outcomes and errors come back, how the TypeScript side learns the shapes, and whether the interface carries a version.

An *API* (application programming interface) is here the set of web addresses the screens call, and the exact shape of what goes in and comes out. Much is already settled by accepted records: the backend is FastAPI, which publishes an *OpenAPI* document — a machine-readable description of every address and shape (ADR-0003); the screens are a TypeScript application built from the same repository and served by the same process (ADR-0006); "The engine's list of commands is the only abstraction" (ADR-0002); and one rule goes with every screen: "the browser never computes money and never decides validity" (ADR-0006). The architecture adds that three outcomes must stay distinct for the browser: refused by the ordering rules, no longer what you were shown, and a fault (§8.2).

What is not settled is the *style*, and it is worth a decision because two AI systems and their reviewers work from `docs/api.md`: a consistent style is what makes that document short, checkable and hard to drift from. The endpoint list itself is `docs/api.md`'s, not this record's.

## Options considered

### Option A — Things to read, engine commands to change, outcomes as typed answers; described by the generated OpenAPI document (recommended)

- A **read** is a `GET` of a thing — the menu, my cart, a review, my orders, the queue. It changes nothing and can be repeated freely.
- A **change** is a `POST` to an address naming one engine command on one target — add a line, build a review, confirm this review, accept this order. Nothing sets the fields of a stored record directly.
- The reply to a command is a **typed outcome**: a result that says which of a small fixed set of kinds it is — applied; refused by the ordering rules, with a reason; no longer what you were shown, with the new review. HTTP error statuses are kept for things that should not happen.
- TypeScript types are **generated** from the OpenAPI document.

- **For:** the interface mirrors the engine's command list one to one, so `docs/api.md`, `docs/ai-design.md` and the tests all speak of the same commands. A refusal reaches the cart view in the same vocabulary in which it reaches the assistant (REQ-054.2). The TypeScript compiler can insist that a screen handles every kind of outcome. Reads being plain `GET`s is what ADR-0010's "ask again" relies on.
- **Against:** it is not the textbook style of either camp, so it must be written down and kept to. A refusal arrives with status 200, which surprises people who expect every "no" to be an error status. A code generator is one more tool in the checks.

### Option B — Endpoints shaped screen by screen, with hand-written TypeScript types (the simpler alternative)

No stated style: each screen gets whatever endpoint is convenient, and the TypeScript side declares the shapes by hand.

- **For:** nothing to design and no generator. Perfectly workable for three screens.
- **Against:** the same refusal comes back in a different shape from each endpoint; a renamed field on the Python side is not noticed by the TypeScript type check — the silent disagreement ADR-0006 set out to prevent; reviewers have no pattern to hold an endpoint against.
- **Cost to migrate later:** every endpoint and every screen's data handling is revisited; the engine is untouched. ESTIMATE: 1–2 tasks, about 4–16 founder hours (requirements §10.4), growing with each screen built first.

### Option C — Pure resource style: create, replace and update representations

Everything is a noun, changed with `PUT`, `PATCH` and `DELETE`; accepting an order is "update the order's status to accepted".

- **For:** the most widely recognised style. **Against:** it has the browser state the *result* instead of asking for the *action* — a small version of the browser deciding validity. Actions with conditions — a preparation time, an allergy review, a reason — fit "update a field" badly, and a general update endpoint is a standing invitation to bypass a rule.

### Option D — GraphQL

One address; the client writes a query naming the fields it wants.

- **For:** excellent when many different clients each need different slices of a large graph of data. **Against:** there is one client, built with the server. FastAPI's own documentation cautions that "GraphQL solves some very specific use cases" and says to check that the benefits "compensate the drawbacks". It needs an added server library and a client library, replaces the generated OpenAPI document, and reports errors in its own way.

### Option E — Everything as a command, including reads

- **For:** one pattern only. **Against:** reads stop being plainly safe to repeat, which "ask again" and ordinary browser behaviour lean on; nothing is gained in exchange.

### Comparison

| | A — reads, commands, typed outcomes | B — ad hoc, hand-written types | C — pure resources | D — GraphQL |
|---|---|---|---|---|
| Development complexity | Low; one generator | Lowest at first | Low; awkward for actions | Highest: two libraries, a query language |
| Operational complexity (one person) | None | None | None | None |
| Order integrity (I-1…I-4) | No request can carry a price or an order's contents | Depends on each endpoint | A status can be "set" | As A if designed as commands |
| Cost to move away later | To versioned or public: add a prefix | To A: 4–16 founder hours (ESTIMATE) | To A: reshape every change | To A: rewrite the interface |

## Decision — recommendation and justification

We propose **Option A**, as nine rules. It is recommended over the simpler Option B because the contract is the working surface between two AI systems and their reviewers; a stated style and generated types cost little and turn "the two sides agree" from a hope into a check.

1. **JSON over HTTP under one prefix**, in three groups that match the adapters — diner, chat, staff — plus the stream of ADR-0010. The grouping is also where a sign-in check would later be placed on everything staff can reach (NFR-032).
2. **Reads are `GET`s; they change nothing.** One stated exception, proposed in ADR-0009 with its alternative: a browser's first read of its cart starts an empty cart for it; repeating the read changes nothing further.
3. **A change is a `POST` naming one engine command and its target.** The target is in the address — this cart, this review, this order — and the cookie only proves the browser may act on it (ADR-0009). Where an address names an order by its number, the adapter resolves it as that number in the configured restaurant (ADR-0007); the restaurant itself never appears in an address.
4. **An expected outcome is an answer, not an error.** "A spice level is required", "ordering opens at 11:00 am" and "Garlic Naan's price changed" are the ordering rules working. They return normally, as a typed outcome carrying a stable code, the facts, and a plain sentence — the same outcome the conversation adapter receives from the same command (BR-055).
5. **Errors are for what should not happen:** a malformed request (a defect in the page), a target that does not exist or is not this browser's (one indistinguishable "not found"), the service unavailable, a fault. All use one body shape — the standard "problem details" format (RFC 9457) with a stable code and the request's identifier, so that a message on screen can be matched to a log line.
6. **The contract itself carries "the browser never computes money and never decides validity":**
   - *No request contains an amount.* Confirmation sends a review's identifier and nothing about the order (ADR-0008).
   - *Every amount shown arrives already calculated*, as exact whole cents — each line, the subtotal, the tax, the total. `ASSUMPTION`: whole cents on the wire, consistent with ADR-0003's "money is never a floating-point number"; storage is `docs/data-model.md`'s.
   - *A selection is priced and checked by asking.* Before an item is added, the page asks the engine to price the chosen options; the reply is the price or the refusal (REQ-003.2). It is sent as a `POST` because a selection is structured input, and it stores nothing.
   - *Choices come as lists.* The selectable pickup times, the preparation times, the reasons, and the actions an order's status currently permits are supplied by the server; the page offers what it was given.
   - *A review says whether it can be confirmed*, and if not, why (REQ-023.2, REQ-036.2).
   - *Every time comes with the restaurant's local rendering* (REQ-021.5), so a phone set to another time zone cannot show a wrong one.

   A page may *anticipate* a refusal for immediacy — counting characters against a limit the server supplied — but only the server's answer counts.
7. **Types are generated, and staleness fails the checks.** FastAPI produces the OpenAPI document from the Python models; a generator produces the TypeScript types from it; a quality check regenerates and fails on any difference. `docs/api.md` remains the approved contract; the generated document is the evidence reviewers compare with it. The choice of generator is a library choice for the foundations task.
8. **No version number in Stage A, deliberately.** The only client is built from the same commit and served by the same process, so the two cannot be out of step except in a tab left open across a restart — which `docs/api.md` may handle by having the page compare a build identifier and reload. A version is added when the first client arrives that is not shipped with the server.
9. **Same site only.** No access from other web origins is enabled, and a change is accepted only when it declares a JSON body — an empty JSON object where the command needs no arguments. Together with the cookie's `SameSite` setting, this is what stops another website's page from making calls through the founder's browser. And every request — page, API or stream — is served only if its `Host` header is the product's configured address (ADR-0009, rule 8), which matters most for the staff group, since it has no cookie and no sign-in to fall back on.

**Three illustrative calls from RO-1** — the names and fields are `docs/api.md`'s to settle:

```
price a selection     POST …/diner/quotes        Butter Chicken · Medium · Large · Extra sauce · quantity 1
                      → outcome "priced":   2145 cents
                      (no spice level) → outcome "refused": code required_choice_missing, group "Spice level"

confirm a review      POST …/diner/reviews/{review}/confirm        { }  — nothing about the order is sent
                      → outcome "created":  order 1042 · Submitted · total 3118 cents
                      → outcome "changed":  the new review, total 3183 cents · Garlic Naan 395 → 425 cents

accept an order       POST …/staff/orders/1042/accept              preparation 20 minutes
                      → outcome "applied":      Accepted · pickup confirmed 6:25 pm
                      → outcome "not applied":  the order as it stands — another tab accepted it first
```

## Estimated costs

- **Stage A:** $0 — the OpenAPI document is produced by FastAPI and the generators its documentation names are open source. Founder time, ESTIMATE: 1–2 hours more than Option B in A0, for the generator and its check — judgement.
- **Indicative, later:** none.

## Learning value

API design as a discipline: commands against resources, expected outcomes against errors, and a contract that is generated and checked instead of remembered. Learning value did not influence the recommendation.

## Vendor lock-in and reversibility

No vendor: HTTP, JSON and OpenAPI are open standards with many tools. The cheap direction of change is the one most likely to be wanted — adding a version prefix or publishing part of the interface. Changing style after many screens exist is the expensive direction, which is why it is fixed before the first.

## Consequences

- **Gains:** `docs/api.md` can be written as a table of reads and commands, each with its outcomes; reviewers compare it with a generated document; the TypeScript compiler finds every screen affected by a changed contract.
- **Costs:** the style must be policed in review, since frameworks' examples lean toward Option C; outcome codes become a list to keep current; one more generated artefact in the checks.
- **Future voice and messaging channels:** these would not be clients of this interface. An SMS, WhatsApp or voice adapter runs inside the application and calls the engine's commands directly, receiving the same typed outcomes and reason codes — which is how "All ordering channels must use the same authoritative business rules" (owner, 2026-12-13) is kept. A messaging or telephony supplier's incoming calls would have that supplier's shape and their own endpoints. Nothing is built for them now (NFR-032).
- **Follow-up:** `docs/api.md` for the first slice — its reads, its commands, the outcome codes, the error body, the cookie and the stream; the foundations task sets up the generator and its check and confirms that the generator turns an outcome into a TypeScript type the compiler checks exhaustively; architecture §8.2 is completed from rules 4 and 5.

## Revisit when

- A client appears that is not shipped with the server — a native application, a point-of-sale or partner integration (F-6): add a version and decide what is public.
- Screens begin to need many differently shaped reads of the same data (reporting, M-14): consider purpose-made reads first, GraphQL only if those multiply.
- The generated types prove awkward for outcomes: fall back to distinct HTTP statuses for refusals, keeping the codes.

## Background for the owner

**What problem it solves.** The page and the server are two programs in two languages that must agree, exactly, on every message — and the page must never be in a position to get the money or the rules wrong. A diner picks Butter Chicken, Medium, Large, Extra sauce. If the page added $15.95, $4.00 and $1.50 itself, there would be two places that know how to price a dish; one day they would differ.

**How it works.** The page asks; the engine answers $21.45; the page shows it. If no spice level is chosen, the answer is not a failure — it is the engine saying "a spice level is required", in a form the page can show beside the right control and the assistant can say in a sentence. Two layers keep the sides in step:

```
Python models ──(FastAPI)──▶ OpenAPI document ──(generator)──▶ TypeScript types ──▶ screens
                                   │
                    compared in review with docs/api.md — the approved contract
```

A *typed outcome* is like a form with a box ticked — "created", "changed" or "refused" — where each box has its own fields. The compiler will not build a screen that forgets one of the boxes.

**Why it is appropriate here.** The engine already thinks in commands and answers "applied" or "refused, because…" (architecture §3). Giving the web the same shapes means nothing is translated twice, and the rule that the browser decides nothing shows up in the contract as plain facts: no request has a field for a price.

**What would happen without it.** With endpoints grown screen by screen, the dashboard and the cart would each invent their own way to say "no", and a renamed field would break a screen at run time instead of at build time. With "update the status" endpoints, the first shortcut would let a page set an order to `Ready` without passing through `Accepted`.

**When we would outgrow the simpler solution.** The hand-written approach is outgrown at the second screen that shows the same refusal — inside Stage A. This style is outgrown when the interface becomes public, or when one data set must be read in many shapes.

**Sources** (all checked 2026-12-13). FastAPI: generating clients from OpenAPI 3.1 — <https://fastapi.tiangolo.com/advanced/generate-clients/>; handling errors and overriding the default handlers — <https://fastapi.tiangolo.com/tutorial/handling-errors/>; GraphQL — <https://fastapi.tiangolo.com/how-to/graphql/>. RFC 9457, "Problem Details for HTTP APIs", July 2023 — <https://www.rfc-editor.org/rfc/rfc9457.html>. FastAPI security advisory GHSA-8h2j-cgx8-6xv7: since 0.65.2 a body is read as JSON only when the request declares a JSON content type — <https://github.com/fastapi/fastapi/security/advisories/GHSA-8h2j-cgx8-6xv7>. MDN, "Set-Cookie" (`SameSite`) — <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie>. Not verified: that the chosen generator renders an outcome as a TypeScript union the compiler checks exhaustively; the exact reply FastAPI gives to a body sent with a non-JSON content type — both to be confirmed in the foundations task.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)":

> ADR-0011:
> Accept typed business outcomes while preserving meaningful HTTP status codes and structured error responses.

| Owner's direction | Where it will be met |
|---|---|
| "preserving meaningful HTTP status codes and structured error responses" | A direction on how the rules of this record are applied, settled in `docs/api.md`: each typed outcome is returned with an HTTP status that fits it, not one status for all, and faults keep the one structured problem-details body. Where a rule above reads otherwise, this direction governs |

The owner also accepted the main session's remaining interpretations as stated (open-questions Q-024 and Q-025).
