# Open questions, conflicts, and assumptions

Anything that cannot be settled without the product owner is logged here before work
continues on the affected area. See [workflow.md](workflow.md#conflicts-and-open-questions).

Kinds:

- **Conflict** — two statements that cannot both be satisfied.
- **Question** — missing information that blocks a requirement, design, or task.
- **Assumption** — something assumed in order to proceed, awaiting confirmation.

Only the product owner resolves an entry. Resolved entries stay in the log.

## Open

| ID | Date | Kind | Summary | Blocks | Raised by |
|---|---|---|---|---|---|
| Q-002 | 2026-12-12 | Question | Legal: is consent needed before an automated text is sent to a caller who was not answered, and does a caller's key-press or a customer writing first change the answer? | Switching on missed-call text-back, or any other automated outbound text, with real callers. Does not block prototype development or simulated calls. | product-manager |
| Q-003 | 2026-12-12 | Question | Legal: call recording, interception and AI-disclosure obligations for voice, and disclosure and transcript handling for text and website chat. | Switching on AI voice with real callers; any decision to keep or reuse real customers' audio or transcripts. Does not block prototype development with test conversations. | product-manager |
| Q-004 | 2026-12-12 | Question | Legal and carrier rules: who must register for business texting, as what, and what proof of customer opt-in is required. | Sending any SMS to real customers on a restaurant's behalf, on any channel that uses SMS. Does not block prototype development. | product-manager |
| Q-005 | 2026-12-12 | Question | Legal and platform rules: what WhatsApp's business-messaging and AI-provider terms permit for an ordering assistant, and who must hold the account. | Switching on the WhatsApp channel with real customers. Nothing else. | product-manager |
| Q-006 | 2026-12-12 | Question | Legal: card-payment compliance scope, who is the merchant, and who is responsible for refunds, disputes and sales tax. | Taking any live payment (switching a payment integration out of test mode). Does not block prototype development in test mode. | product-manager |
| Q-007 | 2026-12-12 | Question | Legal: liability for allergen and order errors, the terms of a pilot agreement, and handling a restaurant's customer data. | Letting the assistant answer allergen or dietary questions for real customers; signing a pilot with any restaurant; receiving call or order records that identify customers. Does not block prototype development or interviews. | product-manager |
| Q-013 | 2026-12-12 | Assumption | The Stage A business rules the brief does not settle. **Updated 2026-12-12:** the owner has since decided browsing and cart preparation while closed, the default preparation duration, estimated versus staff-confirmed pickup times, cancellation of accepted orders, and the allergy-statement rule. Still assumed: the example values (hours, 20 minutes, tax rate), the ordering window ending 20 minutes before closing, no tips or fees, contact details, statuses with no undo, the rejection and cancellation reason lists and a required rejection reason, whether a `Ready` order can be cancelled, the modifier and availability simplifications, and the assistant's confirmation and handover rules. | Approval of the business rules in requirements section 5. Adopted as written if the requirements are approved unchanged. | business-analyst |
| Q-014 | 2026-12-12 | Assumption | Stage A operating assumptions: no sign-in for the dashboard, no diner account, one dashboard device and a short browser list, and the founder changing the menu and producing test conditions without a screen. **Updated 2026-12-12:** unchanged by the owner's decisions; three of them are expensive to reverse (requirements section 11.1). | NFR-010, NFR-031, REQ-005; the authentication and tenancy decisions at the architecture stage. | business-analyst |
| Q-016 | 2026-12-12 | Question | The reach of the owner's "Defer scheduled ordering": only ordering while closed for a later time (narrow), or every later-time pickup, leaving Stage A "as soon as possible" only (broad). "Pickup scheduling" is one of the sixteen Stage A capabilities. | Every item marked ‡ in the requirements: REQ-021.2–.4, REQ-049.2, REQ-067.3, parts of REQ-024.3 and REQ-031.3, BR-024…BR-026 in part. Approval of the requirements baseline. | business-analyst |
| Q-017 | 2026-12-12 | Question | How the allergy-statement rule (P-26) works: staff review before acceptance without a separate status (D-15); "verbatim" against the 140-character note limit; how a statement is recognised; and keeping a statement while referring allergy questions to the restaurant (D-6b). | REQ-033, REQ-055, REQ-073, REQ-074, BR-007, BR-047, BR-048, EVAL-034. | business-analyst |
| Q-018 | 2026-12-12 | Question | P-26: "Define the workflow when staff are unavailable." A proposal is drafted — nothing automatic; the diner is told after 5 minutes — and needs the owner's decision. | REQ-034, BR-044, BR-049; what tracking tells a diner whose order nobody answers. | business-analyst |
| Q-019 | 2026-12-12 | Question | Milestones: the boundary changes proposed in requirements section 10.3 (A0 made visible; the first alert, the integrity rules and the allergy review at A2; evaluation and cost at A3; an optional early check of the assistant after A1), and what "blocks the relevant acceptance milestone" means when integrity testing completes only at A5. | The milestone tags in the requirements and the traceability matrix; EVAL-030; the acceptance conditions of requirements section 10.1. | business-analyst |
| Q-020 | 2026-12-12 | Conflict | The approved brief still carries wording that the owner's decisions of 2026-12-12 replaced: section 13 items 4 and 5, E-1's "after every change", and four smaller places. | Nothing in the requirements, which follow the decisions. The brief's own consistency, and so the "no open conflicts" gate. | business-analyst |

## Resolved

| ID | Resolved | Decision | Documents updated |
|---|---|---|---|
| Q-001 | 2026-12-12 | Option 1. The implementation roadmap is deferred until the relevant product requirements and technical architecture are approved. The approved workflow is unchanged. | None required |
| Q-008 | 2026-12-12 | Recommendation accepted, with the owner's clarification: "Identical validated carts must produce identical order contents, modifiers, quantities, pricing, taxes and totals under the same business conditions, regardless of channel. AI interpretation accuracy must be measured separately from deterministic order integrity." | Brief G-2 (by the main session); requirements REQ-054, EVAL-040 |
| Q-009 | 2026-12-12 | Recommendation accepted, with the owner's clarification: "Apply the five-second alert target when the dashboard is connected, operational and sound is enabled. Upon reconnection, the dashboard must retrieve all outstanding orders, preserve their original timestamps and resume the appropriate alert behavior. Dashboard disconnection must never cause an order to be silently lost or duplicated." | Brief G-3, OR-2 (by the main session); requirements NFR-001, REQ-066, NFR-012 |
| Q-010 | 2026-12-12 | "Pay at pickup only for Stage A. Keep simulated online payment documented as deferred optional scope. Do not implement it during Stage A." | Brief D-2, section 6a, OR-8…OR-10 (by the main session); requirements REQ-030, section 2.3, and Appendix A (REQ-100…REQ-107, BR-060…BR-062, priority Later) |
| Q-011 | 2026-12-12 | "Allow staff to reject pending orders and cancel accepted orders with a mandatory cancellation reason. Cancellation of accepted orders is a SHOULD requirement for Stage A. Preserve the original order and its status history. Defer editing confirmed order contents." | Brief P-25, D-14, OR-11 (by the main session); requirements REQ-068, REQ-071, BR-042, BR-046, section 2.2. Whether a `Ready` order can be cancelled was not stated: assumption A-30, under Q-013 |
| Q-012 | 2026-12-12 | Modified by the owner: "I want basic escalation demonstrated in Stage A. Immediately alert staff when a new order arrives. Repeat the audible alert after 30 seconds. After 60 seconds, prominently mark the order overdue. Continue audible reminders every 30 seconds until accepted or rejected. Resume the appropriate behavior after reconnection. These timings are provisional. Defer configurable timing, external SMS escalation, telephone escalation and multi-device escalation until before live deployment." | Brief P-19, D-15, M-6, OR-17 (by the main session); requirements REQ-062, REQ-063, REQ-066, REQ-072, BR-045. What happens to an order nobody ever accepts is carried forward as Q-018 |
| Q-015 | 2026-12-12 | The lighter schedule was accepted, in the owner's words: "Accept the lighter evaluation schedule. 40 initial evaluation cases, growing to 100. 12 unscripted trial orders. At least 50 integrity tests. Treat these as initial engineering and demonstration criteria. They do not establish production readiness. Every critical order integrity rule must be tested. Any observed integrity violation blocks the relevant acceptance milestone." The provisional thresholds stay provisional. The method assumptions that were not put to the owner (requirements A-24, A-26, A-27, A-28) stay open until the requirements are approved. | Brief G-1, E-1, E-3, E-4, section 13 (by the main session); requirements section 6. The reading of "the relevant acceptance milestone" is carried forward in Q-019 |

## Entry template

Copy this under a `### Q-###` heading in a "Details" section below when the summary row
is not enough.

```markdown
### Q-000: <short title>

- **Kind:** Conflict | Question | Assumption
- **Raised:** YYYY-MM-DD by <agent>
- **Blocks:** <requirements, specs, or tasks that cannot proceed>

**Statement A** — <document and section or ID>
> quoted text

**Statement B** — <document and section or ID>
> quoted text

**Why they conflict / what is unknown:**

**Impact if left unresolved:**

**Options:**
1. …
2. …

**Recommendation:** … and why.

**Resolution** (YYYY-MM-DD, product owner): …
```

## Details

### Q-001: Implementation roadmap requested before requirements are approved

- **Kind:** Conflict
- **Raised:** 2026-12-12 by the main session
- **Blocks:** the dependency-ordered implementation roadmap and all task files

**Statement A** — product owner's request, 2026-12-12
> Create a dependency-ordered implementation roadmap for Codex. Break development into
> small, independently testable engineering tasks. … Read all approved documentation.

**Statement B** — `docs/workflow.md`, Stages (Approved 2026-12-12)
> technical design and implementation for a capability do not begin until its product
> requirements are approved, and nothing is implemented without a `Ready` task.

**Why they conflict:** the only approved documents are `docs/workflow.md` and ADR-0001,
which describe the process, not the product. There is no product brief, no
requirements, no architecture, data model, API, or AI design, and no technology stack.
Every field a task must carry — referenced requirements, database changes, API
contracts, business rules, acceptance criteria — would have to be invented.

**Impact if tasks were written anyway:** Codex would build a product nobody specified,
on business decisions the owner never made, and the tasks would trace to nothing.

**Options:**
1. Continue the discovery interview, then requirements, then design, then the roadmap.
2. The owner supplies an existing brief or requirements; they are brought into `docs/`,
   checked for conflicts, and approved, which shortens stages 1 and 2.
3. The owner changes the workflow to allow tasks without approved requirements.

**Recommendation:** option 1, or option 2 if such material exists. Not option 3: it
removes the traceability the workflow exists to provide.

**Resolution** (2026-12-12, product owner): Option 1. The implementation roadmap
request is deferred until the relevant product requirements and technical architecture
are approved. The approved development workflow is not changed. Product discovery
continues.

### Legal and compliance questions (Q-002 to Q-007)

The product owner asked on 2026-12-12 for the outstanding legal questions to be
documented, and decided that legal consultation comes later and must not block unrelated
development. These entries record the questions. **They are not answered here, and
nothing in them is legal advice.** Background, with sources, is in
[discovery-notes.md](discovery-notes.md), section 7. Each entry says exactly what it
blocks: in every case that is an activity involving real customers or real money, not
prototype development with simulated calls, test conversations, and test payments.

Added 2026-12-12 at the owner's request: for each entry, the options, a recommendation,
whether it blocks the current stage, and the latest decision point. A legal question has
no options of its own, so **the options are about when and how to obtain the answer, and
what to do meanwhile**. Each recommendation is a RECOMMENDATION by `product-manager`,
not a decision. "The current stage" means approval of the product brief and the writing
of Stage A requirements. Stage letters, capability IDs and D-numbers refer to
[product-brief.md](product-brief.md).

### Q-002: Consent for an automated text to a caller who was not answered

- **Kind:** Question
- **Raised:** 2026-12-12 by product-manager
- **Blocks:** switching on missed-call text-back (strategy A in the discovery notes), or
  any other automated outbound text, with real callers. It does not block prototype
  development, simulated calls, the design of consent and opt-out handling, interviews,
  or the call-data request.

**What is unknown:**

1. Whether one automated text sent to a person because they called a restaurant and were
   not answered requires that person's prior consent under federal law and under the law
   of the state concerned (California first).
2. Whether such a text counts as marketing if it contains a link to order.
3. Whether the answer changes if the caller asks for the text — for example by pressing
   a key in a telephone menu — and what record of that request must be kept.
4. Whether the answer changes if the customer writes first and the product replies.
5. What such a text must contain and when it may be sent: naming the restaurant, opt-out
   wording, hours of sending, how opt-outs are honoured and for how long.
6. Who is legally the sender — the restaurant or the provider — and how responsibility is
   divided between them.

**Impact if left unresolved:** the feature stays switched off. The owner has decided
that no automated outbound customer message is activated until this is resolved, and
that the platform's viability must not depend on unsolicited missed-call texting.

**Options:**
1. Consult a lawyer now.
2. Defer until the first capability that sends a text to a customer is scheduled for
   live use: order-status texts in Stage C if the owner chooses them (D-3), or
   conversational SMS (F-1) or missed-call recovery (F-4) in Stage D.
3. Send no text messages at all in the first pilot — order status is shown on screen and
   a phone order is confirmed in speech — so that the question does not arise yet.

**Recommendation:** option 3 for the first pilot, then option 2, asked together with
Q-004 in one consultation. One consultation costs less than two, and no text channel is
on the path to a first live order. The price of option 3 is real: a phone order gets no
written confirmation and no payment link (product brief, section 14, risk 12).

**Blocks the current stage:** no.

**Latest decision point:** before a text message is promised to any restaurant or
written into Stage C requirements (D-3); otherwise when Stage D is planned.

**Next step:** to be put to a lawyer by the owner; timing not set.

**Resolution:** —

### Q-003: Call recording, interception and AI disclosure

- **Kind:** Question
- **Raised:** 2026-12-12 by product-manager
- **Blocks:** switching on AI voice ordering with real callers; any decision to keep,
  analyse or reuse real customers' call audio or conversation transcripts on any
  channel. It does not block prototype development with test conversations.

**What is unknown:**

1. What a caller must be told, and when, before an automated assistant operated by a
   third party listens to, transcribes or records a call to a restaurant; and whether
   notice is enough or agreement is required, state by state.
2. Whether the same rules reach text and website-chat conversations handled by a third
   party on a restaurant's behalf.
3. What the product must tell customers about dealing with an automated assistant on
   each channel, and in what words.
4. Whether call audio, transcripts and messages may be kept at all, for how long, and
   for which purposes — in particular, whether using them to measure or improve the
   product changes the provider's legal position.
5. What must be true of the AI and telephony suppliers' own handling of that data, and
   what the contracts with them must say.
6. Whether a caller who declines must be offered a route to a person.

**Impact if left unresolved:** voice cannot be offered to real callers. Vendors of AI
phone ordering are currently being sued on these grounds (discovery notes, 7c).

**Options:**
1. Consult before Stage B, so that even the controlled demonstration uses final wording.
2. Consult after Stage B's results are known and before any pilot containing voice or
   live website chat is offered to a restaurant.
3. Avoid the question by offering neither voice nor chat to real customers. This
   abandons the confirmed positioning, which leads with AI telephone ordering.

**Recommendation:** option 2. Stage B uses only the founder or a consenting participant,
so nothing in it depends on the answer; paying for advice before knowing whether voice
meets its reliability and cost gates (G-4) risks paying for nothing. Meanwhile, in every
stage, the assistant says at the outset that it is automated, and no real customer's
audio or conversation is kept. If Pilot A is chosen (D-17), items 2 to 4 are still
needed before website chat goes live.

**Blocks the current stage:** no.

**Latest decision point:** before a pilot containing voice or live website chat is
offered to a restaurant, because the pilot outline's wording on disclosure and data
depends on the answer.

**Next step:** to be put to a lawyer by the owner; timing not set.

**Resolution:** —

### Q-004: Registration for business texting

- **Kind:** Question
- **Raised:** 2026-12-12 by product-manager
- **Blocks:** sending any SMS to real customers on a restaurant's behalf — order
  confirmations, payment links, conversational ordering, or missed-call texts. It does
  not block prototype development or simulated messaging.

**What is unknown:**

1. Whether each restaurant must be registered with the carriers as its own brand, or
   whether the provider may register once on behalf of all of them.
2. How the use is to be described at registration, and what evidence of customer opt-in
   the carriers expect for each kind of message — in particular for a conversation the
   customer started, and for a text the caller requested.
3. Who is responsible, as between restaurant and provider, for a registration and for
   penalties if the carriers find a violation.
4. How long registration takes in practice, since that becomes a waiting period in
   setting up every restaurant.
5. Whether a restaurant's existing main number can be used for texting, or a separate
   number is needed.

**Impact if left unresolved:** no SMS channel can be opened to real customers, and the
time to set up a restaurant cannot be estimated.

**Options:**
1. Consult a lawyer now.
2. Defer, and ask together with Q-002 when a text channel is first wanted.
3. Put items 4 and 5 to a messaging supplier when one is being considered at the
   architecture stage, and the rest to a lawyer with Q-002. Accepting any supplier's
   terms is a commitment that needs the owner's explicit authorisation.

**Recommendation:** option 3. The legal part travels with Q-002; the practical part
(how long registration takes, which number can be used) is a supplier's to answer and
costs nothing to ask.

**Blocks the current stage:** no.

**Latest decision point:** with Q-002 — before any SMS to a real customer is scheduled,
and before a setup time is promised to a restaurant on a text channel.

**Next step:** to be put to a lawyer by the owner; timing not set. Items 4 and 5 may be
answerable by a messaging supplier once one is being considered.

**Resolution:** —

### Q-005: WhatsApp business messaging

- **Kind:** Question
- **Raised:** 2026-12-12 by product-manager
- **Blocks:** switching on the WhatsApp channel with real customers. Nothing else.

**What is unknown:**

1. What the platform's business-messaging terms and its separate policy for AI providers
   permit for an automated ordering assistant acting for a restaurant.
2. Who must hold the business account and pass verification — each restaurant, or the
   provider — and what that verification requires.
3. What opt-in is required before the product may reply, and before it may send anything
   the customer did not ask for, such as an order-ready message some hours later.
4. Whether the points in Q-003 about disclosure and keeping transcripts apply in the
   same way to this channel.

**Impact if left unresolved:** the channel stays off. The platform changed its charges
for business replies in October 2026, so its terms should be re-read when the channel is
seriously considered, not before.

**Options:**
1. Defer until the WhatsApp channel (F-3) is planned in Stage D, and re-read the
   platform's terms then.
2. Consult now.
3. Drop the channel from the vision. The owner has confirmed it stays in the vision.

**Recommendation:** option 1. Nothing before Stage D depends on it, the platform's terms
change, and no evidence of US demand for ordering on this channel was found.

**Blocks the current stage:** no.

**Latest decision point:** when F-3 is planned.

**Next step:** to be put to a lawyer by the owner; timing not set.

**Resolution:** —

### Q-006: Card payments, merchant of record and tax

- **Kind:** Question
- **Raised:** 2026-12-12 by product-manager
- **Blocks:** taking any live payment, that is, switching any payment integration out of
  test mode. It does not block prototype development in test mode. The business choice
  of who takes the money is the owner's and is in the question backlog (discovery notes,
  section 17, group 4); this entry is the legal side of it.

**What is unknown:**

1. Which card-industry compliance obligations fall on the provider under each
   arrangement: payments taken by the restaurant's own payment account, or by the
   provider.
2. What must be true of the checkout for the lightest compliance tier to apply, and what
   the provider must never do — for example, whether a card number may ever be spoken to
   or typed to the assistant.
3. Who is responsible for refunds, disputes and chargebacks under each arrangement.
4. Who is responsible for calculating, collecting and remitting sales tax on an order
   placed through the product, and whether the provider acquires any tax obligation of
   its own.
5. Whether any fee the provider adds to a customer's order changes the answers.

**Impact if left unresolved:** online payment cannot be offered to real customers.
Pay-at-pickup remains possible, with the no-show risk noted in the discovery notes.

**Options:**
1. Consult before Stage C checkout requirements are written, so that the business choice
   of who takes the money (D-1) is made with the answer in hand.
2. Run the first pilot on pay at pickup only, and consult before online payment is added.
3. Consult now.

**Recommendation:** option 2, which matches the recommendation on D-1. Stage A uses pay
at pickup or a simulated payment (D-2), and neither needs the answer. Option 1 becomes
necessary if the owner decides the first pilot must take payment in advance.

**Blocks the current stage:** no.

**Latest decision point:** before online payment is promised in any pilot outline, and
in any case before a payment integration leaves test mode.

**Next step:** to be put to a lawyer by the owner; timing not set.

**Resolution:** —

### Q-007: Liability for allergen and order errors, pilot terms, and restaurants' customer data

- **Kind:** Question
- **Raised:** 2026-12-12 by product-manager
- **Blocks:** letting the assistant answer allergen or dietary questions for real
  customers on any channel; signing a pilot or any other agreement with a restaurant;
  receiving call records or order history that identify a restaurant's customers. It
  does not block prototype development, interviews, or showing a demonstration.

**What is unknown:**

1. Who is liable, as between restaurant and provider, if the assistant gives wrong
   allergen or dietary information, or passes on an allergy note that the kitchen does
   not honour; and whether always referring such questions to staff removes or merely
   reduces the provider's exposure.
2. Who is liable for an order taken wrongly — wrong item, price or time — and what the
   agreement with the restaurant should say about it.
3. What the pilot outline in [customer-discovery-kit.md](customer-discovery-kit.md),
   section 4, must contain before it is shown to a restaurant as terms or signed:
   limits of liability, ownership and use of data, what is promised about availability,
   and how a free or discounted pilot converts to a paid subscription.
4. What the provider must do before receiving a restaurant's call records or order
   history containing customers' phone numbers, and whether replacing the numbers with
   codes at the restaurant is sufficient.
5. What obligations the provider takes on, under state privacy law, by handling a
   restaurant's customers' data on its behalf.
6. What insurance the provider should carry before the first real order.

**Impact if left unresolved:** no pilot can be signed, the assistant must refuse
allergen questions, and the data request in the discovery kit should be limited to data
the restaurant has already made anonymous, or to hand tallies. This applies to every
pilot, including one that offers only website ordering paid at pickup.

**Options:**
1. Consult now.
2. Consult before demonstrations to restaurants begin, so that a willing restaurant can
   be handed terms without a wait.
3. Consult only when a restaurant has shared data and shown interest in a pilot,
   accepting that the restaurant then waits for the answer.

**Recommendation:** option 2, and give this consultation a date and a budget before any
other. It is the one legal answer that every route to a real order needs, and the only
one on the path of the commercial workstream that is already running. Until it is
answered: interviews and demonstrations go ahead; the data request is limited to data
made anonymous at the restaurant, or to hand tallies; the pilot outline is not handed
over as terms; and no dietary or allergen information is given to real customers.

**Blocks the current stage:** no. It is the first legal question that will block the
commercial workstream.

**Latest decision point:** before the owner asks any restaurant to take part in a pilot
(the third commitment ask in the discovery kit, section 2c).

**Owner's direction (2026-12-12):** keep Q-007 open and establish a proposed resolution
timeline; distinguish customer discovery interviews from formal pilot recruitment.

**What is and is not gated.** *Customer discovery* — interviews, demonstrations of the
prototype, and requests for data made anonymous at the restaurant or tallied by hand —
is not gated by this question and continues now. *Formal pilot recruitment* — asking a
restaurant to take part in a pilot, handing over the pilot outline as terms, or
receiving records that identify customers — waits for this question and for the owner's
explicit authorisation, because it is an external commitment.

**Proposed resolution timeline (RECOMMENDATION — the owner sets the dates).** The
consultation is a paid commitment and is not authorised by the approval of the product
brief; each step below that spends money needs the owner's authorisation.

| Step | What happens | Proposed latest point | Proposed date |
|---|---|---|---|
| 1 | The owner sets a budget ceiling for the consultation and decides whether to ask Q-003 (and Q-006, if online payment is wanted in the first pilot) in the same sitting | When the Stage A requirements are approved | By 2027-01-15 |
| 2 | The question pack is prepared from this entry and the pilot outline in the discovery kit; a lawyer is chosen | Before the first demonstration of the prototype to a restaurant | By 2027-01-31 |
| 3 | The consultation is held; the answer is recorded here | Before any restaurant is asked to take part in a pilot | By 2027-02-28, or sooner if an interviewed restaurant offers data and asks about a pilot |
| 4 | The pilot outline is revised to the answer; this question is resolved | Before pilot recruitment begins | Within two weeks of step 3 |

If a step slips, discovery interviews and prototype development continue; only pilot
recruitment waits.

**Next step:** the owner confirms or changes the dates above.

**Resolution:** —

### Stage A requirements questions (Q-008 to Q-015)

Raised on 2026-12-12 by `business-analyst` while drafting
[requirements.md](requirements.md) (Draft). Q-008 and Q-009 are conflicts inside the
approved brief; Q-010 to Q-012 are decisions the owner left for requirements; Q-013 to
Q-015 are assumptions made so that the draft could be written. The draft is written on
the reading or assumption named in each entry, and marks every place that depends on it.

**Status at 2026-12-12:** the owner resolved Q-008, Q-009, Q-010, Q-011, Q-012 and Q-015
on 2026-12-12; each entry below carries the resolution in the owner's words. Q-013 and
Q-014 remain open and have been brought up to date. The questions those decisions raised
are Q-016 to Q-020, at the end of this file.

### Q-008: G-2's "identical order, 100%" against E-1's 90% accuracy

- **Kind:** Conflict
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** approval of REQ-054 and EVAL-040; the Stage A requirements baseline

**Statement A** — `docs/product-brief.md` section 5, goal G-2, measure; repeated in section 13, Stage A item 4 (Approved 2026-12-12)
> The same test order placed by cart, chat and — from Stage B — voice yields an identical
> order and total: 100%.
>
> G-2: the same test orders placed by cart and by chat give identical orders and totals, 100%.

**Statement B** — `docs/product-brief.md` section 5, goal G-1, measure; and section 7, E-1
> Complete-order accuracy (E-1) ≥ 90% for the Stage A demonstration…
>
> …the share in which the order the assistant offers for confirmation is exactly what the
> test asked for: items, options, quantities, notes and pickup time. No partial credit.

**Why they conflict:** B accepts that the assistant gets up to one test order in ten
wrong. A requires the same test orders, placed by chat, to equal the cart's every time.
A product that passes E-1 at 92% necessarily fails G-2 as worded.

**Impact if left unresolved:** a reviewer cannot tell whether a misunderstood test order
is a G-2 failure (a rule broken, a Blocker) or an E-1 miss (tolerated up to 10%).

**Options:**
1. Read G-2 as a property of the ordering rules: for the same cart contents, pickup
   choice and time, the order and total are identical whichever interface was used. A
   chat cart that differs from the reference counts against E-1 only. (The draft's
   reading: REQ-054, EVAL-040.)
2. Keep G-2 literal on a small set of easy reference orders chosen so that 100% is
   attainable. A 100% rule would then rest on interpretation, which the brief says is a
   rate; one unlucky run fails it.
3. Lower G-2's figure to E-1's. This empties G-2 of meaning.

**Recommendation:** option 1. It is what the brief's own principle says — interpretation
is a rate, the rules are exact — and it is cheap to test without the AI. It needs G-2's
measure reworded in the brief, which is a change to an approved document for the owner
to approve and `product-manager` to make.

**Resolution** (2026-12-12, product owner): recommendation accepted, with this
clarification — "Identical validated carts must produce identical order contents,
modifiers, quantities, pricing, taxes and totals under the same business conditions,
regardless of channel. AI interpretation accuracy must be measured separately from
deterministic order integrity." Applied in the brief (G-2) and in requirements REQ-054
and EVAL-040.

### Q-009: G-3's "within 5 seconds, 100%" against the disconnection scenarios

- **Kind:** Conflict
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** approval of NFR-001; the Stage A requirements baseline

**Statement A** — `docs/product-brief.md` section 5, goal G-3, measure; repeated in section 13, Stage A item 5
> Stage A: 100% of submitted orders appear in the queue with an audible alert within 5 seconds.

**Statement B** — `docs/product-brief.md` section 9, OR-2 and OR-3 (both allocated to Stage A)
> Staff can see at a glance that the dashboard is not live, so silence is not mistaken for
> "no orders". On return it shows everything that arrived meanwhile.
>
> The alert repeats until the order is acted on, and staff can tell when sound is not working.

**Why they conflict:** B requires the product to cope with a dashboard that is
disconnected or cannot play sound. An order submitted at such a time cannot appear with
an audible alert within 5 seconds, so "100%" with no condition cannot be met, and any
test of OR-2 would be a G-3 failure.

**Impact if left unresolved:** NFR-001 cannot be verified as written.

**Options:**
1. Condition the Stage A measure: it applies while the dashboard is open, connected and
   has sound enabled; after a disconnection, within 5 seconds of reconnecting. (The
   draft's reading: NFR-001, REQ-066.)
2. Keep it literal. That needs a second way to reach staff that does not depend on the
   dashboard — which is escalation (M-6, Stage C) and runs into the outbound rule.
3. Measure to the moment the order is available to the dashboard, not to the moment
   staff can see and hear it. Easier to meet, and says nothing about what staff experience.

**Recommendation:** option 1, with G-3's Stage A wording amended in the brief to match.

**Resolution** (2026-12-12, product owner): recommendation accepted, with this
clarification — "Apply the five-second alert target when the dashboard is connected,
operational and sound is enabled. Upon reconnection, the dashboard must retrieve all
outstanding orders, preserve their original timestamps and resume the appropriate alert
behavior. Dashboard disconnection must never cause an order to be silently lost or
duplicated." Applied in the brief (G-3, OR-2) and in requirements NFR-001, REQ-066 and
NFR-012.

### Q-010: D-2 — does Stage A include simulated online payment?

- **Kind:** Question
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** REQ-100…REQ-107, BR-060…BR-062, the payment lifecycle (requirements 2.3)
  and scenarios OR-8, OR-9, OR-10. It does not block the pay-at-pickup baseline.

**The owner's instruction** — discovery notes section 2, refinement item 3
> Evaluate simulated online payment and pay-at-pickup workflows during requirements discovery.

**The brief's recommendation (not a decision)** — `docs/product-brief.md` section 16, D-2
> 3: pay at pickup in the first slice, simulated payment in a later Stage A slice. The
> simpler alternative is 1, which leaves OR-8…OR-11 to be met first with real money.

**What was found in evaluating it:**

| | Pay at pickup only | Plus simulated online payment |
|---|---|---|
| Size | The baseline: one payment state, no payment step | Eight more requirements, a second lifecycle, three failure scenarios, and a payment branch in every checkout and chat test |
| Demonstration | Shows one of the two ways a restaurant is paid | Shows both |
| Risk carried | Payment failures (OR-8…OR-10) are first met in Stage C | Delays the first demonstration unless sequenced last. A stand-in does not behave like a real payment supplier, so part of the work is redone in Stage C |
| On the path to a first live order? | Yes — the brief's advice for the first pilot is pay at pickup (D-1) | No, unless the owner decides the first pilot must take payment in advance |

Three things the brief does not settle, which arise only if the block is included:

1. **What "simulated" means.** A stand-in inside the product needs no supplier. A payment
   supplier's test mode is more realistic, but choosing the supplier needs an ADR and
   accepting its terms needs the owner's authorisation. The draft assumes the stand-in.
2. **How a chat order is paid.** The brief excludes card numbers typed to the assistant
   (section 10), and E-2 counts orders "submitted… within the conversation". The draft
   assumes the diner confirms in the chat, pays in the payment step, and the order
   counts as submitted in conversation (REQ-107).
3. **Payment status on the dashboard** is M-3, Stage C. A minimal form comes into
   Stage A with the block (REQ-106), because staff must know whether to take money.

**Options:**
1. Pay at pickup only in Stage A. The block stays drafted and unapproved; decide again
   before Stage C checkout requirements, with D-1.
2. Include the block in Stage A as Should, sequenced after everything else, with a
   stand-in inside the product (the brief's recommendation).
3. Include it against a payment supplier's test mode (an ADR and an authorisation first).

**Recommendation:** option 1. Stage A has grown (brief section 14, risk 5), and online
payment is not on the path to a first live order. The baseline keeps a payment state on
every order, so adding payment later does not reshape the order. If the owner values the
payment lifecycle for learning (O-2), option 2, sequenced last — and labelled as in scope
mainly because it is instructive (L-4).

**Resolution** (2026-12-12, product owner): "Pay at pickup only for Stage A. Keep
simulated online payment documented as deferred optional scope. Do not implement it
during Stage A." Applied in the brief (D-2) and in the requirements: REQ-100…REQ-107,
BR-060…BR-062 and the payment lifecycle are in Appendix A at priority Later, outside
every Stage A count, journey, coverage table and milestone.

### Q-011: D-14 — what staff can do after confirmation in Stage A

- **Kind:** Question
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** BR-042, REQ-068, REQ-071; whether the order lifecycle has a `Cancelled` status

**Statement A** — `docs/product-brief.md` section 16, D-14 (decided 2026-12-12)
> Allow customers to modify their orders before confirmation. After confirmation,
> modifications and cancellations require staff intervention.

**Statement B** — `docs/product-brief.md` section 16, D-14 row, option 1, "the reading used in this brief"; and section 9, OR-11
> …after submission only staff act, by rejecting.
>
> In Stage A, after confirmation, modifications and cancellations require staff
> intervention (D-14, decided); what staff can do is defined at requirements.

**Also** — discovery notes section 2, classification of the approval
> Reading: the customer is told to contact the restaurant, and staff act through the
> order statuses already in Stage A (reject, or cancel).

**What is unknown:** the decision says staff intervene; the brief's reading gives them
only rejection, which is possible only before accepting; the notes mention "cancel",
which is not among the five dashboard capabilities confirmed for Stage A. With rejection
alone, an accepted order the kitchen cannot make has no exit except "collected".

**Options:**
1. Reject before accepting only; the diner is told to phone. (The draft baseline.)
2. Also: staff can cancel an accepted or ready order, with a reason the diner sees
   (REQ-071). Small — one status, one action, one tracking message; with the payment
   block, also a refund.
3. Also: staff can change an order's contents with the diner's agreement. Large —
   re-pricing, re-confirmation and, with payment, part refunds.

**Recommendation:** option 2, as Should, after the first demonstration. It is cheap and
it is what makes D-14 demonstrable. Not option 3 in Stage A.

**Resolution** (2026-12-12, product owner): "Allow staff to reject pending orders and
cancel accepted orders with a mandatory cancellation reason. Cancellation of accepted
orders is a SHOULD requirement for Stage A. Preserve the original order and its status
history. Defer editing confirmed order contents." Applied in the brief (P-25, D-14,
OR-11) and in requirements REQ-068, REQ-071, BR-042, BR-046 and the order lifecycle
(a `Cancelled` status). Not stated, and so assumed in the requirements: only an
`Accepted` order can be cancelled, not a `Ready` one (A-30), and a rejection reason is
also required (A-31) — both under Q-013.

### Q-012: D-15 — "configurable alerts and escalation" in Stage A, and the order nobody accepts

- **Kind:** Question
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** BR-044, BR-045, REQ-063; what tracking shows a diner whose order is ignored

**Statement A** — `docs/product-brief.md` section 16, D-15 (decided 2026-12-12)
> Accepting or rejecting an order constitutes acknowledgement. Unacknowledged orders must
> have configurable alerts and escalation.

**Statement B** — discovery notes section 2, owner's response to Round 4; and `docs/product-brief.md` section 16, D-4
> For the first demonstration, include a real-time order queue, audible alerts,
> accept/reject functionality, preparation-time selection and order status management.
> Implement the remaining dashboard capabilities incrementally before live deployment.
>
> No — Stage A's form is a repeating alert and a "waiting" status (OR-17)

**What is unknown:** A names no stage. B places escalation before live deployment (M-6,
Stage C). The two are consistent only if A's second sentence is a Stage C matter. Also
unsettled for Stage A: what becomes of an order nobody ever accepts.

**Options:**
1. Stage A: the alert repeats every 30 seconds, fixed; nothing is configurable; nothing
   escalates; an unaccepted order waits indefinitely. (The draft.)
2. As 1, but the interval is a restaurant setting the founder can change (say 15 to 120
   seconds). Small; lets a demonstration show "configurable".
3. As 1 or 2, and after a set time in "waiting" the diner's tracking adds "still waiting
   — you can call the restaurant". Small. No automatic rejection.
4. Bring escalation (M-6) into Stage A. Large; needs D-4 decided, and any alert outside
   the dashboard meets the outbound-messaging rule.

**Recommendation:** option 1 for the baseline; option 2 if the owner wants configurability
shown, since it costs little. Option 3 is a cheap kindness to the diner. Not option 4.

**Resolution** (2026-12-12, product owner): the recommendation was modified — "I want
basic escalation demonstrated in Stage A. Immediately alert staff when a new order
arrives. Repeat the audible alert after 30 seconds. After 60 seconds, prominently mark
the order overdue. Continue audible reminders every 30 seconds until accepted or
rejected. Resume the appropriate behavior after reconnection. These timings are
provisional. Defer configurable timing, external SMS escalation, telephone escalation
and multi-device escalation until before live deployment." Applied in the brief (P-19,
D-15, M-6, OR-17) and in requirements REQ-062, REQ-063, REQ-066, REQ-072 and BR-045.
The second half of this question — what happens to an order nobody ever accepts — was
not decided and is carried forward as Q-018.

### Q-013: Stage A default business rules

- **Kind:** Assumption
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** approval of the business rules in requirements section 5

**What is assumed.** The brief leaves these to requirements. Each is the simplest rule
that keeps Stage A demonstrable; each is marked A in requirements section 5 and listed,
with its rationale, risk and cost to reverse, in requirements section 11.

**Updated 2026-12-12 — what the owner has since decided, and so is no longer assumed
here:** the menu can be browsed and a cart prepared outside opening hours, and no order
is submitted for immediate preparation while closed; the estimated pickup time comes from
a restaurant-defined default preparation duration, and estimated and staff-confirmed
pickup times are distinguished; staff may cancel an accepted order with a mandatory
reason (a sixth status, `Cancelled`); allergy-related statements are preserved verbatim,
flagged and reviewed before acceptance. The questions those decisions raise are Q-016
(scheduled pickup), Q-017 (allergy statements) and Q-018 (staff unavailable), not this
entry.

**What is still assumed:**

| Area | Assumed | A fuller alternative | Requirements §11 |
|---|---|---|---|
| Restaurant | Placeholder name; Pacific time; open daily 11:00 am–9:30 pm; one period a day | Split lunch and dinner; a closed day | A-08 |
| Ordering window | The default preparation duration is 20 minutes, and ordering closes that long before closing time — so orders are refused from 9:11 pm although the restaurant is open until 9:30 pm | Orders accepted up to closing time | A-09 |
| Confirmed pickup time | Staff choose 10–60 minutes on accepting; the confirmed time is acceptance plus that, or a scheduled time if later; not checked against closing; the diner is shown it and not asked to agree | The diner agrees to a later time, or may cancel | A-10, A-38 |
| Money | One tax rate (8.25%, fictional) on the subtotal; no tips, fees or minimum order | Tips; per-item tax rules (Q-006 for anything real) | A-11 |
| Diner | Name and US phone number only; made-up in Stage A | Email; an account (F-9) | A-12 |
| Order | Statuses go forward only, no undo; a short unique order number; six rejection reasons, one required; five cancellation reasons | A separate "preparing" status; undo; optional rejection reason | A-13, A-14, A-31, A-39 |
| Cancellation | Only an `Accepted` order can be cancelled; a `Ready` one cannot | Cancelling a ready order (a no-show) | A-30 |
| Overdue | A mark, not a status; overdue orders shown first; reminders cannot be silenced except by acting | A way to quieten reminders | A-42 |
| Menu | Modifier groups one level deep; each option once; no defaults; quantity 1–20; availability per item | Nested options; defaults; per-option availability | A-15, A-16 |
| Dietary labels | Vegetarian, Vegan, Contains dairy, Contains nuts, on the example menu | Any list the owner approves | A-18 |
| Assistant | A fixed greeting sentence; defined lists of what is and is not a confirmation; handover after two messages it cannot act on, on request, on out-of-scope requests, at 40 messages; messages up to 500 characters | Other limits | A-19 |
| Cart | Belongs to one browser; kept at least 24 hours | An expiry; carts tied to an account | A-20 |

**Impact if wrong:** each fuller alternative adds work. Two are expensive to reverse once
built on, because the whole Stage A test set rests on them (requirements section 11.1):
the menu structure (A-15) and the price calculation (A-11). One contradicts a plain
reading of the owner's words and deserves a look: ordering closing 20 minutes before the
restaurant does (A-09).

**Options:**
1. Accept the set for Stage A; revisit each with a real restaurant's rules (M-1).
2. Change individual rows before approval.

**Recommendation:** option 1, after checking A-15 and A-11 against two real menus and
bills of the kind of restaurant the product is meant for, and reading the A-09 row.

**Resolution:** —

### Q-014: Stage A operating assumptions — no sign-in, one device, founder-maintained menu

- **Kind:** Assumption
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** NFR-010, NFR-031, REQ-005; bears on the authentication decision at the
  architecture stage

**What is assumed:**

1. The dashboard has no sign-in in Stage A, and a diner has no account.
2. The dashboard runs in one browser on one device; diners use Chrome on a laptop or
   Safari on an iPhone.
3. The founder changes the menu and restaurant settings, and produces test conditions
   (a chosen clock time, a disconnection, an unavailable AI service), by maintenance
   means with no screen required. This is what lets OR-12, OR-13 and OR-14 be shown
   without the Stage C capabilities M-8 and M-11.

**Impact:** point 1 removes authentication from Stage A, and with it the focused review
every task touching authentication would need. The price: once the prototype holds
anything real, or sits at a public address, an open dashboard is not acceptable. The
brief's D-8 (one restaurant or many) is still undecided and falls due before the Stage A
architecture is approved; this assumption does not settle it.

**Options:**
1. As assumed, for a prototype holding only made-up data; revisit before Stage C.
2. A single shared passcode on the dashboard. Small to medium; it is authentication, so
   it brings the focused review.
3. Staff sign-in now. Large, and ahead of any need.

**Recommendation:** option 1; option 2 only if the prototype will be left reachable at a
public address between demonstrations.

**Updated 2026-12-12.** None of the owner's decisions of 2026-12-12 changes these
assumptions. Two of them now matter more. The owner deferred multi-device escalation
until before live deployment, which fits the one-device assumption for Stage A — but
basic escalation (P-19) is built on that one screen, so adding devices later reworks
alerts, reminders and acknowledgement. And the allergy review (P-26) records that staff
read a statement: with no sign-in, the record cannot say which member of staff. Points 1
and 2 are among the assumptions that are expensive to reverse (requirements section
11.1: A-21, A-20, A-23).

**Resolution:** —

### Q-015: AI evaluation method

- **Kind:** Assumption
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** approval of requirements section 6; the size of the evaluation work and its
  AI cost

**What is assumed, and why it needs the owner:**

1. **The scripted diner never confirms a wrong order, and E-1 is scored on the first
   read-back** (EVAL-002, EVAL-010). The brief sets E-1 ≥ 90% and E-2 ≥ 95%. Both can be
   true only if a diner can put a wrong read-back right; so the scripted diner corrects
   once, and confirms only a correct order. The alternatives: a diner that confirms
   whatever is read back (simpler, but the test itself then "confirms" wrong orders and
   E-2 says nothing about correctness); or an AI-played diner (more lifelike, costs more,
   varies from run to run).
2. **"At least 50 further tests written to break each rule"** (brief section 7, E-4) is
   read as 50 in all, at least 10 for each of I-1, I-2, I-3, I-4 and I-7 — not 50 for
   each rule, which would be 250.
3. **E-4 is defined as "the share of submitted orders for which I-1 to I-4 and I-7 all
   hold".** I-7 is a property of what the assistant says, not of an order. The draft
   checks I-1 to I-4 on every order and I-7 on every dietary or allergy reply, judged by
   a person.
4. **Provisional thresholds the brief left open:** E-5 ≥ 98%, E-6 ≥ 99%, E-7 ≥ 97%,
   E-8 ≥ 90%, unrequested additions ≤ 2 per 100 cases. The derivation is in
   requirements section 6.2.
5. **A full run is required** before a demonstration that quotes a figure, at Stage A
   acceptance, and after a change that can alter the assistant's behaviour — the draft's
   reading of the brief's "after every change".
6. **The unscripted trial (E-3)** uses consenting volunteers who enter made-up details
   and are told that their conversations are kept for evaluation. All Stage A test
   conversations are kept until the founder removes them — the brief's recommendation
   for D-6(c), which is not decided. Volunteers are real people, so what they are told
   and what is kept is a data-protection point for the owner to confirm.

**A dependency, not an assumption:** every run and the trial use a paid AI service. The
brief's approval authorises no spending. Nothing here requests it; the first evaluation
run cannot happen until the owner authorises it.

**Options:**
1. Accept the method as drafted.
2. Accept it with the lighter schedule proposed in requirements section 10: a test set
   built in two steps (40, then 100), a trial of 12 orders instead of 30, and full runs
   at milestones with a 20-case smoke set between.
3. Change individual points.

**Recommendation:** option 2. The numbers at this size are demonstration bars, not
statistics — 100 cases cannot tell 83% from 95% — so the lighter schedule loses little.
Order integrity is not lightened in any option.

**Resolution** (2026-12-12, product owner): recommendation accepted — the method as
drafted, on the lighter schedule — with this clarification: "Accept the lighter
evaluation schedule. 40 initial evaluation cases, growing to 100. 12 unscripted trial
orders. At least 50 integrity tests. Treat these as initial engineering and
demonstration criteria. They do not establish production readiness. Every critical order
integrity rule must be tested. Any observed integrity violation blocks the relevant
acceptance milestone." The provisional thresholds stay provisional. Applied in the brief
(G-1, E-1, E-3, E-4, section 13) and in requirements section 6. Two things follow that
the owner has not yet seen: the reading of "the relevant acceptance milestone" (Q-019),
and what volunteers in the trial are told — the wording remains for the owner to confirm
(requirements NFR-020.4).

### Questions raised by the owner's decisions of 2026-12-12 (Q-016 to Q-020)

Raised on 2026-12-12 by `business-analyst` while revising
[requirements.md](requirements.md) (still Draft) for the owner's decisions. The owner's
words are quoted from [discovery-notes.md](discovery-notes.md) section 2, "Owner's
decisions on the Stage A requirements draft (2026-12-12)". The draft is written on the
reading named in each entry and marks every place that depends on it. Nothing below is
decided. The full list of contradictions and tensions examined, including those that
needed no question, is in requirements section 12.

### Q-016: The reach of "Defer scheduled ordering"

- **Kind:** Question — an ambiguity in a decision, touching an approved capability
- **Raised:** 2026-12-12 by business-analyst (first identified by the main session)
- **Blocks:** every item marked ‡ in the requirements — REQ-021.2–.4, REQ-049.2,
  REQ-067.3, parts of REQ-024.3 and REQ-031.3, BR-024…BR-026 in part; approval of the
  requirements baseline

**Statement A** — the owner's decision, 2026-12-12
> "Allow menu browsing and cart preparation outside opening hours. Prevent immediate
> order submission while closed. Defer scheduled ordering."

**Statement B** — product-brief.md section 6a, the owner's sixteen Stage A capabilities,
number 8; and P-4
> "Pickup scheduling"

> "A diner checks out: gives contact details, chooses a pickup time the restaurant can
> meet, reviews, confirms…"

**What is unknown:** which of two things is deferred.

- **Narrow reading.** Only ordering *while closed*, for a later time, is deferred. A
  diner ordering while the restaurant is open may still choose a later pickup time the
  same day.
- **Broad reading.** Every later-time pickup is deferred. Stage A offers "as soon as
  possible" only; capability 8 is then met by the estimated and staff-confirmed pickup
  times alone.

**Impact:** on the narrow reading Stage A keeps time-slot rules and their boundary tests
in both interfaces, the assistant's handling of requested times ("at 7:30", "in half an
hour"), the confirmed-time rule for scheduled orders, and test cases that carry a pickup
time. On the broad reading all of that leaves Stage A. The effort difference is medium —
days of founder time, not weeks, falling mostly in A2 and A3; the main session's
estimate does not separate it. If the question is left open, either the work is done
and later removed, or a capability on the owner's list is silently missing.

**Options:**
1. Narrow: scheduled same-day pickup stays in Stage A.
2. Broad: Stage A is "as soon as possible" only; the ‡ items move to priority Later, and
   the brief's capability 8 is annotated.
3. Narrow, sequenced: "as soon as possible" only in the minimum demonstration; scheduled
   times added before Stage A is complete.

**Recommendation:** option 3. Pickup scheduling is on the owner's own list of sixteen and
the decision did not say it was being removed; sequencing it keeps the first
demonstration small. This is how the draft is written (requirements section 10.5). If the
owner meant the broad reading, option 2 is a clean and cheap change to make now.

**Resolution:** —

### Q-017: How the allergy-statement rule works

- **Kind:** Question — four points where a new decision meets an earlier one
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** REQ-033, REQ-055, REQ-073, REQ-074, BR-007, BR-047, BR-048, EVAL-034

**Statement A** — product-brief.md section 6a, P-26 (the owner's decision, 2026-12-12)
> "An allergy-related statement from a customer is preserved verbatim, prominently
> flagged for staff review, and reviewed by staff before the order is accepted. The
> assistant gives no safety assurance."

**Statement B** — product-brief.md section 16, D-15
> "Accepting or rejecting an order constitutes acknowledgement."

**Statement C** — requirements.md, BR-007 (first draft, an assumption under Q-013)
> "A line may carry one free-text note of up to 140 characters."

**The four points, and how the draft stands on each:**

| # | Point | Drafted as | Alternatives |
|---|---|---|---|
| a | Review before acceptance, with acknowledgement in one step and no separate status | The **allergy review** is a recorded condition of the accept action: staff must confirm they have read every statement before an acceptance completes. It is not a status and not an acknowledgement, so reminders continue. Rejecting needs no review (REQ-074, BR-048) | A separate "reviewed" status — visible to the diner, but it reopens D-15 and the question of when reminders stop. Or no enforced step: the flag alone, and "review" left to staff |
| b | "Verbatim" against the 140-character limit | Nothing is ever cut: a note cannot be typed past 140 characters, and a statement made in conversation is kept as the whole message, up to 500 (BR-007, BR-047) | Raise or remove the limit for notes; a separate, longer allergy field |
| c | How a statement is recognised | Always, when the text contains a term from a fixed list (allergy, allergic, intolerance, coeliac and others, with listed misspellings) — in the cart view and in conversation alike; and in conversation also when the assistant recognises one without a listed term, which is measured, threshold ≥ 90% provisional (BR-047, EVAL-034) | The diner declares it (a tick or a separate field) — no recognition at all, nothing missed that the diner marked. Or the assistant alone — nothing works in the cart view |
| d | Keeping a statement while referring allergy questions to the restaurant (D-6b) | Both: the assistant gives the referral and no assurance, the words are kept for staff, and the diner is told that keeping them is not a guarantee. The diner may still order. After acceptance, tracking says the restaurant has read the statement — never that the order is safe (REQ-048, REQ-055, REQ-074.5) | Refuse to take an order that carries an allergy statement and refer the diner to the phone — safest, and it turns away the customers most in need of care |

**Impact if left unresolved:** A2 cannot be designed: the accept action, the order record
and what the diner is shown all depend on (a) and (c). With real customers every point
also bears on liability (Q-007), which needs legal advice; nothing here is legal advice.

**Options:**
1. Accept all four as drafted.
2. Accept (a), (b) and (d) as drafted; for (c), have the diner declare the statement
   instead of relying on recognition.
3. Change individual points.

**Recommendation:** option 1 for Stage A. On (c), the fixed list gives a floor that does
not depend on the assistant and can be tested exactly; a declared field is worth adding
before real customers, when the wording will need legal review in any case.

**Resolution:** —

### Q-018: The workflow when staff are unavailable

- **Kind:** Question — the owner asked for a definition; a proposal is offered
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** REQ-034, BR-044, BR-049; closes the half of Q-012 that was not decided

**Statement A** — the owner's decision, 2026-12-12 (with business rule 3)
> "Define the workflow when staff are unavailable."

**Statement B** — the owner's decision on Q-012, 2026-12-12
> "Defer configurable timing, external SMS escalation, telephone escalation and
> multi-device escalation until before live deployment."

**What is unknown:** in Stage A escalation is confined to one screen. If nobody is at
that screen, the reminders sound to an empty room. What the diner is told, and whether
the product ever acts by itself, is not decided; D-4 (what escalation means with real
customers) is a Stage C decision.

**Proposal, as drafted:**

| Moment | What happens |
|---|---|
| At confirmation | The diner is told the order is sent and is "waiting for the restaurant to accept", with an estimated pickup time — never that it is accepted (REQ-027) |
| While waiting | The dashboard alerts, repeats at 30 seconds, marks the order overdue at 60 and reminds every 30 (P-19). The diner's status does not change |
| After 5 minutes (provisional) | The diner's tracking adds: the restaurant has not yet responded; the order is not accepted and will not be prepared until it is; the phone number. If the order carries an allergy statement: the restaurant has not yet read it (REQ-034) |
| At any later time | Nothing automatic. The product never accepts, rejects, cancels or expires an order. An order with an allergy statement is never accepted without the allergy review (BR-049) |

**Options:**
1. As proposed.
2. As proposed, plus automatic expiry: an order unanswered for a set time (say 15
   minutes) is closed by the product and the diner told. Small to medium; it is the
   first status change made by the product, and needs a new final status.
3. Nothing beyond "waiting" in Stage A; decide everything with D-4 before the pilot.
   Smallest; the owner's "define the workflow" is then answered by "nothing happens".

**Recommendation:** option 1. It tells the diner the truth at small cost, keeps every
status change in human hands, and leaves D-4 free to be decided with restaurants. An
order being accepted hours late (the risk option 2 removes) does not arise in a
demonstration.

**Resolution:** —

### Q-019: Milestone boundaries, and what an integrity violation blocks

- **Kind:** Question — the owner invited a challenge; and an ambiguity in a decision
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** the milestone tags in the requirements and the traceability matrix;
  EVAL-030; the acceptance conditions in requirements section 10.1

**Statement A** — the owner's decision, 2026-12-12
> "Critical integrity requirements must apply from the first relevant milestone, even if
> comprehensive recovery testing occurs later. Challenge these milestone boundaries if
> technical or business dependencies justify a different sequence."

**Statement B** — the owner's decision on Q-015, 2026-12-12
> "Every critical order integrity rule must be tested. Any observed integrity violation
> blocks the relevant acceptance milestone."

**Part 1 — the boundaries.** The owner's milestone names put alerts and integrity in A4
and evaluation in A5. The draft tags each requirement with the first milestone at which
it must hold, which moves some of them earlier. The full table, with the dependency
behind each change and what happens if it is declined, is requirements section 10.3. In
short:

1. **A0** — design approval and the automated checks — is made a visible step before A1.
2. **A2** holds the first audible alert and its sound-off warning, the integrity rules
   for creating an order (confirm what was shown; one order per confirmation; no order
   without confirmation; the per-order check), and the allergy flag and review.
3. **A3** holds the first 40-case evaluation, cost measurement, the spending ceiling,
   the allergy questions and the assistant-unavailable behaviour.
4. **A4** keeps reminders, the overdue mark, reconnection, simultaneous changes,
   cancellation and the exhaustive recovery tests; **A5** keeps the growth to 100 cases,
   the complete 50 integrity tests, the trial and readiness.
5. **Optional:** a small early check of the assistant's interpretation straight after A1,
   before A2's hours are spent. It needs paid AI use, which is not authorised.

**Part 2 — "the relevant acceptance milestone".** Integrity rules bind from A2, but the
50 tests are complete only at A5. A test written at A5 can therefore expose a fault in
behaviour the owner accepted at A2. The draft reads the decision as: a violation blocks
the milestone being presented *and every later one* until it is fixed and the tests are
re-run; an earlier acceptance is not withdrawn. The draft also treats two more rules as
critical in the same way — no order silently lost or duplicated, and allergy statements
kept verbatim and reviewed before acceptance.

**Options:**
1. Accept the boundaries as tagged and the reading of Part 2; decide the optional early
   check separately.
2. Keep the owner's names literally (alerts and integrity first appear at A4, evaluation
   at A5). The consequences are in requirements section 10.3; the costliest is orders
   created for two milestones without the rules that protect them.
3. Accept the boundaries, with a stricter Part 2: a violation re-opens the milestone in
   which the faulty behaviour was accepted.

**Recommendation:** option 1. On the early check: worth doing if the owner is willing to
authorise a small amount of AI use after A1, because it measures the product's largest
uncertainty before roughly half of the founder hours are spent; nothing breaks without
it.

**Resolution:** —

### Q-020: Wording in the approved brief left behind by the decisions

- **Kind:** Conflict — inside the approved brief
- **Raised:** 2026-12-12 by business-analyst
- **Blocks:** nothing in the requirements, which follow the decisions; the brief's own
  consistency, and so the requirements gate ("no open conflicts")

**Statement A** — product-brief.md section 5, G-2 and G-3 as reworded on 2026-12-12
(identical validated carts under the same business conditions; the five-second target
when the dashboard is connected, operational and sound is enabled)

**Statement B** — product-brief.md section 13, Stage A, items 4 and 5
> "G-2: the same test orders placed by cart and by chat give identical orders and
> totals, 100%."

> "G-3: every submitted order is in the queue with an audible alert within 5 seconds."

**Why they conflict:** items 4 and 5 still state the two measures in the form the owner
replaced when resolving Q-008 and Q-009. Read literally they bring both conflicts back.

**Other places found, smaller:**

| Where | Text | What is now wrong |
|---|---|---|
| Section 7, E-1 | "run the same way after every change" | The owner accepted the lighter schedule: full runs at milestones, a smoke set between |
| Section 16, D-4 | "Stage A's form is a repeating alert and a "waiting" status" | Stage A now has basic escalation (P-19): repeat, overdue mark, reminders |
| Section 8 | "…is kept exactly as decided" | The following text describes how the split was modified (escalation and cancellation brought into Stage A) |
| Section 7, P-16 row | "the five dashboard capabilities confirmed for the first demonstration" | The Stage A dashboard now also has escalation, cancellation and the allergy flag and review |
| Section 7, E-4 | "The share of submitted orders for which I-1 to I-4 and I-7 all hold" | I-7 is a property of what the assistant says, not of an order (raised in Q-015, point 3; the requirements check it on replies) |

**Options:**
1. The main session corrects the wording to match the decisions already made, and
   records the edit in the brief's change log for the owner to see.
2. Leave the brief; treat the requirements as governing where the two differ.

**Recommendation:** option 1. These are not new decisions — the owner has made them —
but the brief is approved, so the correction should be shown to the owner, not made
silently. Option 2 leaves two documents disagreeing, which the workflow forbids.

**Progress (2026-12-12):** option 1 applied by the main session for every item that follows
from a decision the owner has made: section 13 items 4 and 5, D-4's row, and the wording
in sections 7 and 8 about five capabilities and the split. Recorded in the brief's
change log. Two items remain, and both are provisional definitions (R) in the brief, not
decisions: E-1's "run the same way after every change" (requirements A-26) and E-4
counting I-7 per order (requirements EVAL-030, EVAL-033). Approving the Stage A
requirements settles both, and the brief's wording is then corrected to match.

**Resolution:** —
