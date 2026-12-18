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
| Q-022 | 2026-12-13 | Question | Recording, consent and data handling for the voice feasibility experiment (D-19, Step 1): twelve questions, R-1 to R-12, in [voice-feasibility-plan.md](voice-feasibility-plan.md) section 11 — volunteers' agreement to be recorded and to processing by a named supplier, recordings on a phone call, storage and deletion, where participants are, whether voice sent to a speech service needs a particular form of consent, and in whose name accounts are opened. | Collecting any volunteer recording; sending any audio to an outside provider. Does not block Stage A design, preparing the experiment's materials, or anything in Stage A. | ai-architect (logged by the main session) |
| Q-023 | 2026-12-13 | Conflict | The voice experiment plan: (1) the owner's named candidates (Telnyx, OpenAI Realtime, Gemini Live) against the approved Step 1 method, which scores transcripts and so does not evaluate a speech-to-speech model — a limit of the method, not of recorded audio (reworded 2026-12-13); (2) the consent gate against the two-week box; (3) the plan's assumptions VA-1 to VA-9 and its provisional criteria K1 to K11. | Approval of the experiment plan, and so the start of Step 1. Nothing in Stage A. | ai-architect (logged by the main session) |
| Q-024 | 2026-12-13 | Assumption | The architecture draft's assumptions AS-1 to AS-7 ([architecture.md](architecture.md) section 13) and the timing of the brief's D-8 (one restaurant or many). AS-4 was settled by the owner on 2026-12-13 (Python is the owner's preferred backend language). Still needing the owner before the documents they affect are written: D-8 (proposed in ADR-0007; needed for the data model) and AS-2 (how NFR-033 is enforced and verified during the iPhone check). | D-8: `data-model.md` and approval of `architecture.md`. AS-2: section 8.3 of the architecture. The others: the documents named in the entry. | software-architect (logged by the main session) |
| Q-025 | 2026-12-13 | Assumption | The Group 3 decision records' questions and assumptions (ADR-0007 to ADR-0011): the standard reviewers use for restaurant-scoping work; whether a dashboard tab that the browser has frozen or discarded is "Operational"; order lookup limited to the browser that placed the order; cookie lifetime and cart expiry; founder commands not announced to open screens; and a wording difference between the requirements and the brief on when one restaurant's data is separated from another's. | Each blocks the record named beside it, and through ADR-0007 the data model. | software-architect (logged by the main session) |
| Q-026 | 2026-12-13 | Assumption | The data model draft's assumptions DM-1 to DM-18 and findings F-1 to F-12 ([data-model.md](data-model.md) sections 13 and 15), and the main session's review findings. | Approval of `data-model.md`. | database-architect (logged by the main session) |
| Q-027 | 2026-12-13 | Conflict | Database roles in Stage A: the owner's three roles (`postgres`, `app_migrator`, `app_runtime`) against ADR-0004 item 5 and the approved data model (DM-15), which keep one superuser. Also the security draft's proposals SD-2 to SD-4. | Approval of `docs/security.md`; the foundations task. | Main session |
| Q-028 | 2026-12-13 | Question | Approval of `docs/api.md` after its focused review: two points that touch accepted or approved text, and the owner's message that arrived cut off. | Approval of `docs/api.md`. | Main session |
| Q-029 | 2026-12-14 | Question | Four points from the cross-document architecture review (architecture AS-9 to AS-12): the test roles' password file; the reading of ADR-0013 rule 4; the clock in the first slice; one wording difference between security.md and api.md. | AS-9, AS-10: the foundations task. AS-11: the first slice's task plan. | Main session |
| Q-030 | 2026-12-14 | Question | How the owner's authorisation for remote actions is given during a task, and who merges a pull request. | The first push of TASK-001 — not its local implementation. | Main session |
| Q-031 | 2026-12-14 | Assumption | Three assumptions and three questions in the foundations task files (TA-1 to TA-3; the meaning of "security checks" in CI; where Playwright first appears; whether Codex runs on the owner's Mac). | TASK-002 (TA-1) and TASK-004 (TA-2, TA-3) becoming `Ready`. TASK-001 is not blocked. | Main session |
| Q-032 | 2026-12-14 | Question | Repository visibility and configuration before any further push: the owner prefers a private repository; planning documents have been public since 2026-12-13. | Every push, pull request and remote CI run. Local implementation of TASK-001 is not blocked. | Main session |

## Resolved

| ID | Resolved | Decision | Documents updated |
|---|---|---|---|
| Q-001 | 2026-12-12 | Option 1. The implementation roadmap is deferred until the relevant product requirements and technical architecture are approved. The approved workflow is unchanged. | None required |
| Q-008 | 2026-12-12 | Recommendation accepted, with the owner's clarification: "Identical validated carts must produce identical order contents, modifiers, quantities, pricing, taxes and totals under the same business conditions, regardless of channel. AI interpretation accuracy must be measured separately from deterministic order integrity." | Brief G-2 (by the main session); requirements REQ-054, EVAL-040 |
| Q-009 | 2026-12-12 | Recommendation accepted, with the owner's clarification: "Apply the five-second alert target when the dashboard is connected, operational and sound is enabled. Upon reconnection, the dashboard must retrieve all outstanding orders, preserve their original timestamps and resume the appropriate alert behavior. Dashboard disconnection must never cause an order to be silently lost or duplicated." | Brief G-3, OR-2 (by the main session); requirements NFR-001, REQ-066, NFR-012 |
| Q-010 | 2026-12-12 | "Pay at pickup only for Stage A. Keep simulated online payment documented as deferred optional scope. Do not implement it during Stage A." | Brief D-2, section 6a, OR-8…OR-10 (by the main session); requirements REQ-030, section 2.3, and Appendix A (REQ-100…REQ-107, BR-060…BR-062, priority Later) |
| Q-011 | 2026-12-12 | "Allow staff to reject pending orders and cancel accepted orders with a mandatory cancellation reason. Cancellation of accepted orders is a SHOULD requirement for Stage A. Preserve the original order and its status history. Defer editing confirmed order contents." | Brief P-25, D-14, OR-11 (by the main session); requirements REQ-068, REQ-071, BR-042, BR-046, section 2.2. Whether a `Ready` order can be cancelled was not stated: assumption A-30, under Q-013 |
| Q-012 | 2026-12-12 | Modified by the owner: "I want basic escalation demonstrated in Stage A. Immediately alert staff when a new order arrives. Repeat the audible alert after 30 seconds. After 60 seconds, prominently mark the order overdue. Continue audible reminders every 30 seconds until accepted or rejected. Resume the appropriate behavior after reconnection. These timings are provisional. Defer configurable timing, external SMS escalation, telephone escalation and multi-device escalation until before live deployment." | Brief P-19, D-15, M-6, OR-17 (by the main session); requirements REQ-062, REQ-063, REQ-066, REQ-072, BR-045. What happens to an order nobody ever accepts is carried forward as Q-018 |
| Q-015 | 2026-12-12 | The lighter schedule was accepted, in the owner's words: "Accept the lighter evaluation schedule. 40 initial evaluation cases, growing to 100. 12 unscripted trial orders. At least 50 integrity tests. Treat these as initial engineering and demonstration criteria. They do not establish production readiness. Every critical order integrity rule must be tested. Any observed integrity violation blocks the relevant acceptance milestone." The provisional thresholds stay provisional. The method assumptions that were not put to the owner then (requirements A-24, A-26, A-27, A-28) were accepted or amended by the owner at the final review of 2026-12-12 (Q-013). | Brief G-1, E-1, E-3, E-4, section 13 (by the main session); requirements section 6. The reading of "the relevant acceptance milestone" is carried forward in Q-019 |
| Q-013 | 2026-12-12 | "Accept the remaining applicable Stage A assumptions with the following amendments." The amendments to the business-rule assumptions, in the owner's words — A-08: "Support configurable operating hours and multiple operating periods per day, including lunch and dinner breaks." A-09: "Allow the ordering cutoff to be configured independently of the default preparation duration." A-10: "Warn staff when the selected pickup time exceeds closing." A-11: "Use a configurable tax rate. Use 8.25% for the Tracy demo. Define deterministic rounding and preserve historical totals. Validate against an actual restaurant receipt before live use." A-15: "Keep one-level modifiers for Stage A, but support: multiple modifier groups per menu item; required and optional selections; minimum and maximum selection counts; single-select and multi-select options; additional modifier pricing. Defer nested modifiers." A-16: "Item-level availability is sufficient for Stage A. Avoid decisions that would prevent future modifier-level availability." A-17: "Separate ordinary instructions from allergy declarations." A-20: "Accept browser-based tracking for Stage A. Preserve the ability to support future SMS, WhatsApp and voice channels." A-38: "Clearly communicate differences between estimated and confirmed pickup times." On the same occasion the owner amended three evaluation assumptions first raised under Q-015 — A-26: "Rerun relevant evaluations following changes to models, prompts, tools, menu interpretation or business rules. Define when partial and complete evaluations are required." A-28: "Define test conversation retention and deletion policies." A-29: "Keep component accuracy targets provisional. Define their denominators, measurement methods and minimum sample sizes. Do not assume component accuracy targets mathematically guarantee complete-order accuracy." Every other assumption under this question is accepted as written. | Requirements section 11.2 (each status), BR-002, BR-007, BR-008, BR-011, BR-012, BR-021, BR-023, BR-026, BR-027, BR-028, BR-029, REQ-003, REQ-013, REQ-022, REQ-024, REQ-031, REQ-067, NFR-022, NFR-032, EVAL-004, section 6.2; brief P-1, P-2, P-4, section 7 (by the main session). The choices the amendments forced are new assumptions A-43 to A-50, A-59 to A-61, A-63 and A-64, under Q-021 |
| Q-014 | 2026-12-12 | "Accept the remaining applicable Stage A assumptions with the following amendments." The amendments to the operating assumptions, in the owner's words — A-21: "No authentication is acceptable only for an isolated demonstration using fictional information. Staff authentication is required before external deployment." A-23: "One Chrome laptop is acceptable for Stage A testing. Design the dashboard to accommodate tablet-sized screens." A-22 (the founder changes the menu and settings without a screen) is accepted as written. Not part of this decision: in the same message, under the separate heading "Effort and delivery", the owner wrote "Do not add new infrastructure or production capabilities merely to accommodate hypothetical future requirements." The requirements read that as the limit on how the "preserve the ability" amendments are met (NFR-032; assumption A-63). | Requirements section 11.2, NFR-010.3, NFR-032, NFR-033; brief section 8 and the go-live gates (by the main session). What "isolated" requires, the tablet size, and whether "one Chrome laptop" covers the dashboard only or all Stage A testing are new assumptions A-57, A-58 and A-68, under Q-021 |
| Q-016 | 2026-12-12 | "Accept same-day scheduled pickup during restaurant operating hours as part of full Stage A, after the minimum demonstration. Defer future-date ordering and submission while closed." | Brief P-4 (by the main session); requirements: every ‡ criterion kept and verified at A4, REQ-021, REQ-022, BR-023, BR-024, BR-029, sections 10.1, 10.5 and 10.6. The milestone chosen (A4) is assumption A-47; behaviour across several opening periods is A-45 and A-46 — all under Q-021 |
| Q-017 | 2026-12-12 | "Accept recorded staff review as a condition of acceptance, without introducing a separate order status. Add the following requirements: Customers must have an explicit way to declare allergies. Keyword detection and AI detection are supplementary. Preserve original allergy statements verbatim. Never silently truncate an allergy statement. If a statement exceeds the supported limit, prevent submission until it is resolved or referred to staff. AI must never remove an existing allergy declaration. Staff must explicitly review the declaration before acceptance. AI must never guarantee that a dish is safe for an allergy." | Brief P-26 (by the main session); requirements REQ-035, REQ-036, REQ-056 (new), REQ-010.4, REQ-033, REQ-048.5, REQ-055, REQ-073.4, REQ-074.7, REQ-081.2, BR-007, BR-034, BR-035, BR-047, BR-048, EVAL-034. The declaration's shape and limit, what a detection does, and what "resolved" and "referred to staff" mean are assumptions A-51, A-52 and A-53, under Q-021 |
| Q-018 | 2026-12-12 | "Accept the five-minute notification as a provisional threshold. The customer must be informed that the restaurant has not accepted the order, preparation is unconfirmed, and the customer should contact the restaurant if necessary. Provide an accessible restaurant contact option. Do not automatically accept or reject orders in Stage A. Before a live pilot, establish a bounded policy for orders that remain unacknowledged and for dashboard outages." | Brief P-19, OR-17, D-4 and the go-live gates (by the main session); requirements REQ-034 (now Must, no longer a proposal), BR-044, BR-049, section 8. The bounded policy is Stage C and has no Stage A requirement. What the contact option is, for a fictional restaurant, is assumption A-54, under Q-021 |
| Q-019 | 2026-12-12 | "Accept the proposed milestone boundaries, including A0, with the following changes: Integrity tests must accompany the functionality they verify. A5 consolidates and expands existing integrity tests. An observed integrity violation blocks milestone acceptance until corrected and regression-tested. Relevant previously accepted milestones must be reassessed when a subsequent test discovers a violation. Fifty integrity tests is a minimum, not a maximum." And: "A3 must be capable of starting with a mock AI provider. Real-model accuracy, latency, cost and conversation evaluation require separate authorization when a paid service is needed." (The decision does not mention the optional early check of the assistant after A1; it is in no milestone.) | Brief section 6a milestone table, E-4, section 13 item 9 (by the main session); requirements section 10 (boundaries read as accepted), EVAL-030, REQ-085 (new), A-25, A-40 (replaced). What "regression-tested", "relevant" and "reassessed" require, and what A3 can be accepted on with the mock provider alone, are assumptions A-55 and A-56, under Q-021 |
| Q-021 | 2026-12-13 | "Accept all five" — the owner's answer to the five recommendations put by the main session: (1) A3 is accepted in two parts, the mechanism on the mock AI provider and then real-model evaluation after authorisation; (2) an isolated demonstration means the founder's own devices, in person — the stricter of the two readings; (3) one allergy declaration per order of up to 500 characters, an over-limit statement blocks online submission, and ingredient questions get the referral; (4) the Chrome laptop is the dashboard's test device and the diner site is still checked on an iPhone; (5) the other new assumptions are accepted as written, including the trial's 15% not being a pass mark and a later-period pickup after a cutoff. | Requirements: NFR-033, glossary, section 11.2 statuses A-43 to A-69, section 12 rows 15 to 24. Brief: P-8, P-26, the A3 milestone row, E-3, section 13 item 3, section 8, the go-live gates (by the main session) |
| Q-020 | 2026-12-13 | Resolved when the owner approved the Stage A requirements ("Approve"), having been told the brief's last stale definition would then be corrected: E-4 now counts I-1 to I-4 on submitted orders and I-7 on the assistant's replies. The other items had been corrected on 2026-12-12 and 2026-12-13 from decisions the owner had already made. | Brief: section 7 (E-4), change log. Requirements: EVAL-030 and section 12 row 14 now say resolved |
| Q-033 | 2026-12-18 | Option 1 — "Yes, go ahead". The native POS is planned now as Stage E, after Stage C, and built only when customer evidence supports it. The brief is not changed yet: the wording is drafted as PC-1 in `pos-plan.md` and awaits the owner's approval. | `pos-plan.md` (Draft, new); brief §10 pointer line; discovery-notes §2 |
| Q-034 | 2026-12-18 | Option 2 — "Yes, go ahead", written by the main session at High effort. One Draft planning document that authorises nothing; detailed requirements, specifications and tasks per sub-phase, in workflow order, when a sub-phase is taken up. | `pos-plan.md` (Draft, new); `docs/README.md` index; `HANDOFF.md` |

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

**Owner's direction (2026-12-13):** "Include Q-003 in the consultation scope" of the
Q-007 consultation, and "bring forward any recording-related questions that affect the
voice feasibility experiment" (D-19, Step 1). Those questions — the consent of volunteers
to be recorded, recordings made over a phone call, and sending recorded speech to outside
providers — are set out in the experiment plan,
[voice-feasibility-plan.md](voice-feasibility-plan.md), and must be resolved before any
recording is collected or any audio is sent to a provider.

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

**Owner's decision (2026-12-13):** "Accept the proposed timeline. January 15, 2027: budget
and consultation scope. January 31, 2027: question pack and lawyer selection. February 28,
2027: consultation completed, or earlier if pilot discussions require it. Within two weeks
after consultation: review the pilot outline and close resolved questions. Include Q-003
in the consultation scope and evaluate including Q-006 if commercially reasonable. Bring
forward any recording-related questions that affect the voice feasibility experiment. No
legal expenditure or external communication is authorized by this decision." The dates
in the table above are therefore the accepted dates. The question itself stays open until
the consultation is held and its answer recorded here.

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

**Status at 2026-12-13:** at the final requirements review of 2026-12-12 the owner also
resolved Q-013 and Q-014 ("Accept the remaining applicable Stage A assumptions with the
following amendments") and Q-016 to Q-019. Each entry carries the resolution in the
owner's words. The choices those resolutions left open are new assumptions in
requirements section 11.2 (A-43 to A-64; A-65 to A-69 were added the same day, from the
independent verification of the requirements), gathered under one question, Q-021. Later on
2026-12-13 the owner resolved Q-021 ("Accept all five"). The owner then approved
the Stage A requirements ("Approve"), which resolved Q-020. Open now: Q-002 to Q-007, the
legal questions, none of which blocks Stage A.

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

**Resolution** (2026-12-12, product owner, at the final requirements review): "Accept
the remaining applicable Stage A assumptions with the following amendments."

- A-08: "Support configurable operating hours and multiple operating periods per day,
  including lunch and dinner breaks."
- A-09: "Allow the ordering cutoff to be configured independently of the default
  preparation duration."
- A-10: "Warn staff when the selected pickup time exceeds closing."
- A-11: "Use a configurable tax rate. Use 8.25% for the Tracy demo. Define deterministic
  rounding and preserve historical totals. Validate against an actual restaurant receipt
  before live use."
- A-15: "Keep one-level modifiers for Stage A, but support: multiple modifier groups per
  menu item; required and optional selections; minimum and maximum selection counts;
  single-select and multi-select options; additional modifier pricing. Defer nested
  modifiers."
- A-16: "Item-level availability is sufficient for Stage A. Avoid decisions that would
  prevent future modifier-level availability."
- A-17: "Separate ordinary instructions from allergy declarations."
- A-20: "Accept browser-based tracking for Stage A. Preserve the ability to support
  future SMS, WhatsApp and voice channels."
- A-38: "Clearly communicate differences between estimated and confirmed pickup times."

On the same occasion the owner amended three evaluation assumptions first raised under
Q-015 — A-26: "Rerun relevant evaluations following changes to models, prompts, tools,
menu interpretation or business rules. Define when partial and complete evaluations are
required." A-28: "Define test conversation retention and deletion policies." A-29: "Keep
component accuracy targets provisional. Define their denominators, measurement methods
and minimum sample sizes. Do not assume component accuracy targets mathematically
guarantee complete-order accuracy." And on the 12-order trial: "Treat the 12-order
unscripted trial as an exploratory usability and failure-discovery exercise. Report
actual counts as well as percentages. Do not use this small sample as definitive
evidence of production readiness."

Every other assumption in the table above is accepted as written (A-12, A-13, A-14,
A-18, A-19, A-30, A-31, A-39, A-42). Applied in requirements section 11.2, where each
row quotes its amendment, and in the rules and requirements named there. Applying the
amendments forced choices the owner did not make — the demonstration hours, how the
cutoff and scheduled pickup behave across opening periods, the rounding method, and
others. Those are new assumptions, A-43 onward, under Q-021; none is decided here.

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

**Resolution** (2026-12-12, product owner, at the final requirements review): "Accept
the remaining applicable Stage A assumptions with the following amendments."

- A-21: "No authentication is acceptable only for an isolated demonstration using
  fictional information. Staff authentication is required before external deployment."
- A-23: "One Chrome laptop is acceptable for Stage A testing. Design the dashboard to
  accommodate tablet-sized screens."

Point 3 (A-22, the founder changing the menu and settings without a screen) is accepted
as written. Applied in requirements NFR-033 (the isolated demonstration), NFR-032 (three
later capabilities not designed out, nothing built for them) and NFR-010.3 (the dashboard
laid out to fit a tablet-sized window, which is Stage A work). Not decided, and so new
assumptions under Q-021: what "isolated" requires when volunteers must reach the product
for the trial (A-57); the size of a tablet-sized window (A-58); and whether "One Chrome
laptop is acceptable for Stage A testing" names the dashboard's test device only — the
reading taken, which keeps the diner site's check on an iPhone — or all Stage A testing
(A-68).

Corrected 2026-12-13: an earlier version of this entry attached the owner's sentence "Do
not add new infrastructure or production capabilities merely to accommodate hypothetical
future requirements" to this decision. The owner wrote it under a separate heading of the
same message, "Effort and delivery", not as part of the decision on these assumptions.
The requirements read it as the limit on how the "preserve the ability" amendments are
met (NFR-032), and that reading is itself an assumption (A-63).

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

**Updated 2026-12-13:** the owner decided Q-016 to Q-019 at the final requirements review
of 2026-12-12; each entry now ends with the resolution in the owner's words, quoted from
[discovery-notes.md](discovery-notes.md) section 2, "Owner's decisions for the final
requirements review (2026-12-12)". Q-020 is the main session's and is unchanged here.
Q-021, at the end, gathers the assumptions those decisions left to be made.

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

**Resolution** (2026-12-12, product owner): "Accept same-day scheduled pickup during
restaurant operating hours as part of full Stage A, after the minimum demonstration.
Defer future-date ordering and submission while closed." This is option 3. Applied in
the brief (P-4) and in the requirements: every ‡ criterion stays and is verified after
the minimum demonstration; ordering for a future date and submitting while closed are
listed as not in Stage A. Not decided, and so new assumptions under Q-021: which
milestone "after the minimum demonstration" is (drafted as A4 — A-47), and, since the
owner also asked for several opening periods a day, whether a pickup may be scheduled in
a later period and what the ordering cutoff allows (A-45, A-46).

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

**Resolution** (2026-12-12, product owner): "Accept recorded staff review as a condition
of acceptance, without introducing a separate order status. Add the following
requirements:

- Customers must have an explicit way to declare allergies.
- Keyword detection and AI detection are supplementary.
- Preserve original allergy statements verbatim.
- Never silently truncate an allergy statement.
- If a statement exceeds the supported limit, prevent submission until it is resolved or
  referred to staff.
- AI must never remove an existing allergy declaration.
- Staff must explicitly review the declaration before acceptance.
- AI must never guarantee that a dish is safe for an allergy."

Point (a) is accepted as drafted. Point (c) is changed: the diner's own declaration is
the route, and recognition is beneath it. Point (b) is changed: nothing is cut, and text
over the limit blocks the order. Applied in the brief (P-26) and in requirements REQ-035,
REQ-036 and REQ-056 (new), REQ-010.4, REQ-033, REQ-048.5, REQ-055, REQ-073.4, REQ-074.7,
BR-007, BR-034, BR-035, BR-047, BR-048 and EVAL-034. Not decided, and so new assumptions
under Q-021: the shape and limit of the declaration (A-51); what a supplementary
detection does (A-52); and what "resolved" and "referred to staff" mean in a stage with
no channel to staff (A-53). Liability with real customers remains Q-007.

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

**Resolution** (2026-12-12, product owner): "Accept the five-minute notification as a
provisional threshold. The customer must be informed that the restaurant has not accepted
the order, preparation is unconfirmed, and the customer should contact the restaurant if
necessary. Provide an accessible restaurant contact option. Do not automatically accept
or reject orders in Stage A. Before a live pilot, establish a bounded policy for orders
that remain unacknowledged and for dashboard outages." This is option 1, with the
message's content fixed and a contact option added. Applied in the brief (P-19, OR-17,
D-4, the go-live gates) and in requirements REQ-034 — no longer a proposal, and Must,
because "the customer must be informed" — BR-044 and BR-049. The bounded policy is a
Stage C matter and has no Stage A requirement. Not decided, and so a new assumption under
Q-021: what the contact option is for a fictional restaurant, and what makes it
accessible (A-54).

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

**Resolution** (2026-12-12, product owner): "Accept the proposed milestone boundaries,
including A0, with the following changes:

- Integrity tests must accompany the functionality they verify.
- A5 consolidates and expands existing integrity tests.
- An observed integrity violation blocks milestone acceptance until corrected and
  regression-tested.
- Relevant previously accepted milestones must be reassessed when a subsequent test
  discovers a violation.
- Fifty integrity tests is a minimum, not a maximum."

And on the assistant: "A3 must be capable of starting with a mock AI provider. Real-model
accuracy, latency, cost and conversation evaluation require separate authorization when a
paid service is needed."

Part 1 is accepted as tagged. Part 2 is answered differently from the draft's reading:
an earlier acceptance is reassessed, where the draft had said it was not reopened. The
decision does not mention the optional early check of the assistant after A1, which is
therefore in no milestone. Applied in the brief (section 6a, E-4, section 13 item 9) and
in requirements section 10, EVAL-030 and REQ-085 (new); assumption A-40 is replaced. Not
decided, and so new assumptions under Q-021: what "regression-tested", "relevant" and
"reassessed" require (A-55), and what A3 can be accepted on while only the mock provider
is available (A-56).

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
change log. Two items remained, both provisional definitions (R) in the brief. The first, E-1's
"run the same way after every change", was corrected on 2026-12-13 from the owner's
amendment to A-26 at the final review ("Rerun relevant evaluations following changes to
models, prompts, tools, menu interpretation or business rules"). **One item remains:**
E-4's definition counts I-7 "on submitted orders", while I-7 is a property of what the
assistant says and the requirements check it on replies (EVAL-030, EVAL-033). It is a
provisional definition, not a decision; approving the Stage A requirements settles it,
and the brief's wording is then corrected to match.

**Resolution:** resolved 2026-12-13. The owner approved the Stage A requirements ("Approve") after being told that on approval the brief's E-4 definition would be corrected to match them. E-4 in the brief now reads as two counts — I-1 to I-4 on submitted orders, I-7 on the assistant's replies — and the brief's change log records it. No stale wording from the decisions remains in the brief.

### Q-021: The assumptions made in applying the final-review decisions

- **Kind:** Assumption
- **Raised:** 2026-12-13 by business-analyst
- **Blocks:** approval of the requirements baseline — approving the document adopts
  every assumption still in it

**What is assumed.** The owner's decisions of 2026-12-12 at the final requirements review
were applied to [requirements.md](requirements.md) as written. In 27 places applying them
forced a choice the owner had not made. Each is drafted as the simplest behaviour that
satisfies the owner's words and is listed in requirements section 11.2 as A-43 to A-69,
with its rationale, impact, risk, cost to reverse and a recommendation, each marked
"Open — new at the final review". They are not repeated here. The tensions behind them
are requirements section 12, rows 15 to 24.

**Updated 2026-12-13:** the independent verification of the requirements added five of
the 27 — A-65 to A-69 — and one of them, A-68, joins the list below as item 6.

**The six that are recommended for an answer before approval** — because each changes
what is built or what a milestone means, and the others are values and wordings that can
be adopted and corrected cheaply:

| # | Assumption | The choice | Options | Recommendation |
|---|---|---|---|---|
| 1 | A-56 | What A3 can be accepted on while only the mock AI provider is available | (a) Two parts: the mechanism on the mock provider, which lets A4 begin; everything about accuracy, allergy replies, latency and cost on a real model, after separate authorisation; A3 accepted in full only then. (b) A3 accepted on the mock provider alone, with real-model evaluation moved to A5. (c) A4 does not begin until the real-model run | (a). It keeps work moving without spending, and keeps every claim about the assistant behind the authorisation. (b) would let the largest uncertainty reach the last milestone unmeasured |
| 2 | A-57 | What "isolated demonstration" requires, given a trial by at least four people who are not the founder | (a) Reachable only by people the founder has personally given access, in sessions the founder arranges; never the dashboard. (b) Only on the founder's own equipment, in the founder's presence. (c) Reduce or drop the trial in Stage A | (a), or (b) if the owner wants no doubt at all: (b) costs the trial some realism and nothing else. If confining access under (a) needs a shared secret or sign-in, that is authentication, and it needs a decision record |
| 3 | A-51, A-53 | The allergy declaration's shape and limit; what "resolved" and "referred to staff" mean when text is over the limit | Shape: one declaration per cart, up to 500 characters — or one per line, or another limit. Over the limit: (a) the diner shortens or withdraws their own text, or is shown the contact option and the order is not submitted online; (b) the order goes through, flagged "allergy details too long — call the customer" | One per cart at 500, and (a). (b) creates a new kind of order and a staff action that Stage A has no other use for, and puts a half-read allergy statement in a kitchen |
| 4 | A-62 | Whether E-3's 15% remains a pass mark for the 12-order trial | (a) Reported beside the 15%, not a pass mark; A5 is not failed by it. (b) Still a pass mark: with 12 orders, at most 1 | (a). The owner called the trial exploratory and "not definitive evidence"; a pass mark that turns on one conversation is the opposite |
| 5 | A-45, A-46 | With several opening periods: what the ordering cutoff stops, and whether a pickup may be scheduled in a later period the same day | (a) After a cutoff nothing can be ordered for that period, but a pickup in a later period the same day still can, while the restaurant is open; the earliest time in a later period is its opening plus the default preparation duration. (b) After a cutoff nothing can be ordered at all until the next period opens. (c) A pickup only within the period in which the order is placed | (a). It is what the brief's P-4 says ("ordering while the restaurant is open may choose a later pickup time on the same day"). (b) is simpler to build and test and would need P-4 reworded |
| 6 | A-68 | What the owner's "One Chrome laptop is acceptable for Stage A testing" covers. It was given against A-23, summarised to the owner as "Dashboard on one laptop in Chrome" | (a) The dashboard's test device only: the diner site is still also checked in Safari on an iPhone (NFR-010.1, Must). (b) All Stage A testing on one Chrome laptop: the iPhone check becomes Should, or leaves Stage A | (a). A diner ordering for pickup is most often on a phone, and a phone layout is cheapest when each page is first made. (b) removes a check now and costs more if phones are added after the pages are built |

**The other nineteen** — A-43, A-44, A-47 to A-50, A-52, A-54, A-55, A-58 to A-61, A-63
to A-67 and A-69 — are recommended for acceptance as written. Most are a value, a wording
or a rule of process, low in cost to change later. A-50 (the rounding rule) is rated
medium–high, with A-11, and is recommended for acceptance because the owner asked for
exactly this definition and made the check against a real receipt a gate before live use.

If only five can be put to the owner, item 4 (A-62) is the one that could be adopted as
written: it follows the owner's own description of the trial most closely.

**Impact if left unresolved:** none of these blocks drafting. But the workflow treats an
assumption that affects scope, cost or architecture as a question, not a fact: if the
requirements are approved with these in them, they become the baseline the architecture
is designed from. Of the six, only the allergy declaration's shape (A-51, rated medium to
high) is costly to change once built on (requirements section 11.1). A-57, A-53 and A-45
are rated medium — days of rework. A-56 and A-62 are rules of process, and A-68 is a check
kept or dropped: all three are cheap to change, and are asked because they decide what a
milestone's acceptance means.

**Options:**
1. Answer the six; accept the other nineteen as written.
2. Accept all 27 as written.
3. Change individual assumptions before approval.

**Recommendation:** option 1.

**Resolution:** resolved by the owner on 2026-12-13: "Accept all five". The main session had put the 27 assumptions to the owner as five questions with a recommendation each; they differ from the six groups above in two ways. A-57 was recommended, and accepted, in its stricter form (option (b): the founder's own devices, in person), because it needs nothing built or hosted. A-62 and A-45/A-46 were put inside the fifth question ("accept the other new assumptions as written, including the trial's 15% not being a pass mark and later-period pickup after a cutoff"), and A-66 was put with the allergy question. All 27 are now decided or accepted in requirements section 11.2.

### Q-022: Recording, consent and data handling for the voice feasibility experiment

- **Kind:** Question
- **Raised:** 2026-12-13 by ai-architect; logged by the main session
- **Blocks:** collecting any volunteer recording, and sending any audio to an outside
  provider (stages 2 and 3 of the plan). It does not block Stage A, the preparation of
  the experiment's materials, or the role-play, which records nothing.

**The owner's direction (2026-12-13):** "Resolve applicable recording, consent and
data-handling questions before collecting volunteer recordings or transmitting audio to
external providers", and, under Q-007, "Bring forward any recording-related questions that
affect the voice feasibility experiment."

**What is unknown:** the twelve questions R-1 to R-12 in
[voice-feasibility-plan.md](voice-feasibility-plan.md), section 11, each with a proposed
practice and the most conservative option. In short: nine look like something the owner
can settle by a simple practice or by the way the experiment is designed (a written
volunteer agreement; volunteers record a voice memo and are never on a recorded call;
audio kept on the founder's computer under speaker codes and deleted after the report; a
volunteer's voice sent only where "not used for training" is confirmed). Two are
recommended for the legal consultation: R-3, recording a phone call, if a volunteer were
ever on one; and R-8, whether any law treats a voice recording sent to a speech service
as biometric data needing a particular form of consent. One is a business decision with
no recommendation: R-10, whether accounts are opened in the founder's name or the
company's. Nothing in the plan is legal advice. R-12 was extended on 2026-12-13: an
optional tick on the volunteer agreement allows a recording to be kept until a stated date
for re-testing with speech-to-text, audio-understanding and speech-to-speech models from
providers named on the form — which is what would let the same recordings serve the
optional native-audio benchmark (plan 9.1). Naming a provider on the form authorises no
service.

**Impact if left unresolved:** Step 1 can produce only a result in the founder's own
voice, which says nothing about accents — the experiment's main question.

**Options** (plan section 11, "Three ways through the gate"):
1. The founder's voice only, on the founder's own computer; no volunteer and nothing sent
   out. The most conservative.
2. Option 1 first; then the founder's voice through each service the owner authorises;
   then volunteers, once the owner has settled R-1, R-2, R-5, R-6 and R-12 by the proposed
   practices and confirmed R-7. R-3 and R-4 are designed out; R-8 goes to the consultation.
3. Volunteers wait for the consultation (by 2027-02-28); the founder-only result is
   reported as an interim.

**Recommendation:** option 2, with R-3 and R-8 added to the Q-003/Q-007 question pack. It
is the only path that fits "Run Step 1 alongside Stage A design where practical". Option 3
is the safer choice if the owner would rather a lawyer saw the volunteer agreement first.

**Resolution:** —

### Q-023: The voice experiment plan — approach coverage, timetable and assumptions

- **Kind:** Conflict, with assumptions
- **Raised:** 2026-12-13 by ai-architect; logged by the main session
- **Blocks:** approval of [voice-feasibility-plan.md](voice-feasibility-plan.md), and so
  the start of Step 1. Nothing in Stage A.

**Statement A** — the owner, 2026-12-13 (discovery-notes.md, section 2)
> Evaluate the relevance of three architectural approaches: Managed voice AI assistants.
> Native speech-to-speech models with function calling. Separate STT, LLM and TTS
> pipelines. Consider Telnyx, OpenAI Realtime and Gemini Live among the candidates.

**Statement B** — product-brief.md, section 16, D-19, Step 1 (the option the owner approved)
> listening and timing tests that need no part of the product

and, in the proposal's design, each recording "is passed through two or three speech
services, using the services' own trial tools".

**Why they conflict** (reworded 2026-12-13, after the owner's direction to "Reconsider the
statement that OpenAI Realtime and Gemini Live cannot be evaluated using prerecorded
audio"): Step 1 as approved scores a transcript made by a speech service's trial tool.
That is a transcription evaluation. It measures the first stage of a separate pipeline
directly, approximates a managed assistant through the speech-to-text engines it rents,
and says little about a speech-to-speech model, whose understanding is not expressed in a
transcript. The tension is between the candidates named and the *method and tools*
approved; it is not a limit of recorded audio, as the first wording of this entry and of
the plan suggested. Recorded files can be sent to OpenAI Realtime and Gemini Live and
their structured answers scored — both providers document it — but only by script, which
is outside the approved Step 1. A poor or a good transcription result could still be
misread as a result about those two candidates (plan sections 3 and 9).

**Options** (plan section 9):
- A. Core Step 1 only, as approved, reported as transcription evidence and nothing else.
  No extra cost.
- B. Add extension E1: a live listening check through the providers' own test screens,
  with no code, in the founder's voice. About 2 founder hours and $5–$15 (ESTIMATE), with
  terms and a payment card accepted at up to three providers. One voice, not repeatable;
  a first look.
- C. The optional native-audio benchmark (plan 9.1): the same consented recordings sent
  by a short throw-away script to the speech-to-speech models, and their structured
  answers scored. Repeatable, on identical audio; single utterances, so it is not a test
  of voice ordering. **Outside Step 1, with its own authorisation:** named services,
  about $10–$18 of use and $15–$20 paid out (ESTIMATE), 4–5 founder hours, and an owner decision on who writes the
  script.

**Recommendation** (changed 2026-12-13): A now, Step 1 unchanged. Keep C open at no cost
by adopting R-12's extended wording and VA-8 and VA-9 before any recording is made. Decide
on C when the Step 1 report is in. B only if the owner wants a look with no script at
all. The first recommendation ("not C in Step 1") rested on a mistaken reason — that C
needed the connection Step 2 builds — and that reason is withdrawn.

**Second tension — the consent gate against the timetable.** "Resolve … before collecting
volunteer recordings", with the consultation due by 2027-02-28, against "Run Step 1
alongside Stage A design where practical" and the proposal's two-week box. They fit only
under Q-022's option 2, or with a founder-only interim result (option 3).

**Assumptions for the owner to accept or change** (plan section 14): VA-1 every
participant is an adult in California when recording; VA-2 three volunteers with the
accents wanted can be found, and "per accent" is read as "per speaker"; VA-3 installing a
free audio editor and free speech-recognition software on the founder's own computer is
not building anything; VA-4 audio deleted within 30 days of the report, and within 7 days
on request; VA-5 the call-shape, pause and repair figures stand until timed; VA-6 the
16-hour box is unchanged because Claude prepares the materials; VA-7 the thresholds K2 to
K6 and K11 are the architect's judgement and have no source. Added 2026-12-13, needed only
to keep option C open: VA-8 the phones record at 24,000 samples a second or more, each
utterance is its own file and the original files are kept; VA-9 under R-12's optional tick
a recording is kept until a date the owner sets — proposed, the end of Stage B and never
more than 12 months from recording.

**Differences from the approved proposal** that approving the plan would accept: the
telephone and noise conditions are made from the same recordings, not recorded separately;
no volunteer is recorded on a phone call; the criteria are restated for what Step 1 can
measure, with spoken complete-order accuracy, order integrity and the reply pause carried
to Step 2; about 264 results are scored, not about 180; ten test dish names and three
off-menu names are added as test vocabulary, not as menu items.

**Resolution:** —

### Q-024: The architecture draft's assumptions, and the timing of D-8

- **Kind:** Assumption
- **Raised:** 2026-12-13 by software-architect; logged by the main session
- **Blocks:** nothing in the first pass. Each assumption blocks the document named beside
  it if it is still open when that document is written.

The assumptions are stated in [architecture.md](architecture.md), section 13. In the order
in which an answer is needed:

| ID | Assumption | Needed before | Options | Recommendation |
|---|---|---|---|---|
| AS-4 | The owner reads Python at least as comfortably as TypeScript. On the approved requirements alone, Python with FastAPI and TypeScript throughout are both sound; the owner's stated preference and learning objectives break the tie | The decision on ADR-0003 | (a) True: ADR-0003 as proposed. (b) Not true: TypeScript for the backend as well, and ADR-0005 and ADR-0006 are redrafted | **Settled by the owner, 2026-12-13:** "Python is my preferred backend language and aligns with my existing experience and AI engineering objectives." ADR-0003 accepted the same day |
| D-8 | One restaurant or many (brief section 16), due "before the Stage A architecture is approved". Not needed for review groups 1 and 2; needed for the data model | Review group 3 | The brief's three options; it recommends 2 — operate one restaurant, build nothing that assumes there will only ever be one | Decide with group 3, as its own decision record. **Owner's direction, 2026-12-13:** present it before the data model is finalised, as three alternatives (strictly one restaurant; one restaurant with restaurant-aware data structures; full multi-tenant) compared on implementation effort, data isolation, later migration cost, operational complexity and commercial scalability. "My current preference is option 2, subject to your independent assessment" — a preference, not yet a decision. Proposed in ADR-0007 |
| AS-1 | Requirements section 10.7, opportunity 1: "No free-text field of any kind reaches an order until the allergy declaration, the flag and the staff review exist". Read literally this includes the diner's name, so first-slice orders carry an order number and no name or phone number; REQ-020 arrives in the next slice with allergy handling | The first slice's task plan | (a) As read: neither. (b) The name and phone number both join the first slice. (c) The phone number only — BR-030 makes it a 10-digit number, not free text — and the name later | (a): it is what the approved text says, it keeps REQ-020 whole, and it costs one slice of realism. Under (a) REQ-023.2 and REQ-060.2 are met only in part until the next slice |
| AS-2 | **Reworded 2026-12-13 after the owner's direction:** "Do not assume that an iPhone hotspot alone guarantees network isolation. Document how NFR-033 will be enforced and verified during testing on my own iPhone." While the diner site is checked on the founder's iPhone (required — NFR-010.1; A-68 decided), how is NFR-033's "not reachable by anyone else" kept, and shown to be kept? Proposed (architecture section 8.3): isolation rests on what the Mac is configured to do, and the hotspot is treated as untrusted — a phone-check mode that listens on one address and answers one client; the Mac's other networks off; the database never published beyond loopback; a seven-step checklist run and recorded each time; the mode stays off if a step fails. Still assumed, to be tested in the foundations task: that the iPhone can open a site served by the Mac over a USB cable or its hotspot; that no unknown device on the hotspot is forging the phone's address; that the founder follows the checklist | Acceptance of section 8.3 of the architecture; the foundations task | (a) As proposed, USB cable first and the hotspot as the fallback. (b) The hotspot with a changed password and no address rule — simpler, but isolation then rests on the hotspot. (c) No iPhone check in Stage A — a change to approved NFR-010.1 | (a): it is the only one that does not rest on the hotspot. The home network is not proposed |
| AS-5, AS-6 | In the chat, a read-back's figures are produced by the ordering engine and not written by the model; and a confirmation also passes a fixed, non-AI test of the diner's reply (BR-051) | `ai-design.md` (group 4) | For `ai-architect` to confirm or replace | Accept both: they make REQ-050.2 and I-4 properties of the design, not rates |
| AS-7 | A browser slows timers in a tab that is not in front, which threatens the five-second tolerances of REQ-063 and REQ-072. The approved criteria have no "tab in front" condition, and the glossary's "operational" is satisfied by a hidden tab — so the design must keep reminders and the overdue mark on time in a hidden tab | Group 3 (how changes reach open screens); milestone A4 | (a) The design keeps reminders on time in a hidden tab. (b) The owner changes the approved requirement so that "operational" means the dashboard is in front | (a) is the obligation as the requirements stand. (b) would be a change to an approved requirement and is put to the owner only if (a) proves costly, with that cost |
| AS-8 | Added 2026-12-13 with the revision of ADR-0004. The business is within Docker Desktop's free terms — fewer than 250 employees and less than $10 million in annual revenue — and the owner is willing to accept Docker's Subscription Service Agreement. Installing Docker Desktop means accepting those terms, which under the workflow is the owner's own action | Acceptance of ADR-0004 as revised | (a) Docker Desktop on its free terms. (b) Colima — open source, no vendor agreement; how it publishes ports is not verified. (c) PostgreSQL installed directly (the record's option B) | (a), if the owner confirms the limits and accepts the terms; each alternative is under an hour away (ESTIMATE) |
| Two readings | Made on 2026-12-13 of the owner's directions on acceptance (architecture section 12). (1) "Concurrent order modifications": concurrent changes to one cart; a confirmation racing a cart change or another confirmation; and concurrent status changes to one order by staff. A diner changing an order after submission is not a Stage A capability (requirements section 2.2). (2) "Mobile-first … laptops and tablets": the 360-pixel phone width of NFR-010.1 and the tablet-sized window of NFR-010.3; no tablet device or touch operation is tested in Stage A (M-7) | ADR-0008; the first slice's task plan | (a) As read. (b) More was meant — which would be a change to an approved requirement | (a) |
| AS-3 | The founder's machine is a Mac | ADR-0004 as revised (which container product, and the commands of its checks); section 8.3 | — | Confirm when convenient; it changes products and commands, not the design |

**Resolution:** partly resolved by the owner, 2026-12-13. Settled: AS-4; D-8 (ADR-0007 accepted, option 2); the two readings ("Accept your remaining interpretations as stated"). AS-1, settled 2026-12-13 with the approval of the data model: option (a), first-slice orders carry neither name nor phone; REQ-020 arrives in the next slice. AS-2 and AS-3 settled 2026-12-14 (Q-029's resolution). **Still open:** AS-5 and AS-6 (for `ai-architect`, group 4); AS-7 (validated during implementation — ADR-0010's Acceptance); AS-8 (installing Docker and accepting its terms are the owner's separate actions).

### Q-025: The Group 3 decision records — questions and assumptions

- **Kind:** Assumption, with one wording difference between approved documents
- **Raised:** 2026-12-13 by software-architect; logged by the main session
- **Blocks:** acceptance of the record named beside each item. ADR-0007 blocks
  `docs/data-model.md`.

| # | Question or assumption | Record | Options | Recommendation |
|---|---|---|---|---|
| 1 | One restaurant or many (brief D-8). The owner's stated preference is option 2, "subject to your independent assessment" | ADR-0007 | (a) Option 2 as the record defines it, on its three conditions: a second fictional restaurant in every integration-test database; nothing on its "does not contain" list is built; and the owner gives it a basis in the approved documents (item 2). (b) Option 1, strictly one restaurant, converting at the start of Stage C (ESTIMATE 12–40 founder hours) | (a), if the owner gives it that basis; otherwise (b). The record says plainly that Option 2 is in part "building for it now", and that the workflow as written points to Option 1 |
| 2 | No requirement asks for restaurant-scoping, and NFR-032 does not cover it. What do reviewers hold that work to? | ADR-0007 | (a) One requirement added through `business-analyst` — a change to the approved baseline, approved by the owner: every restaurant-owned record identifies its restaurant, no Stage A behaviour depends on there being only one, and nothing on the "does not contain" list exists. (b) An owner-granted exception to the traceability rule, recorded in ADR-0007. (c) Neither — which means Option 1 | (a). Changed on 2026-12-13 after the independent check: the workflow requires every acceptance criterion to cite a requirement, so the record alone cannot be the standard |
| 3 | Is a hidden dashboard tab that Chrome has frozen (Energy Saver) or discarded (Memory Saver) "Operational"? The glossary says "open in its supported browser, loaded without error and showing the queue". No page code can prevent either | ADR-0010; AS-7 | (a) A set-up checklist (mains power; the dashboard on Chrome's always-active list; sound enabled), and a glossary clarification that a frozen or discarded tab is not operational — a clarification of an approved document, through `business-analyst`. (b) The product must alert regardless — needs something outside the page; outside Stage A | (a). The hidden-tab alert check (A2 in part, A4 in full) is the proof; if it fails, AS-7's option (b) comes to the owner with the evidence |
| 4 | Under ADR-0009 an order's page opens only in the browser that placed it. The requirements defer "tracking that works on another device or cannot be guessed by someone else" to Stage C | ADR-0009 | (a) Accept it as a by-product of one lookup rule; it is not called security. (b) Any browser may open any order page by number | (a) |
| 5 | Cookie lifetime of 7 days, renewed on each visit (NFR-011 needs at least 24 hours); no server-side cart expiry in Stage A; each trial participant uses a new private window | ADR-0009 | 24 hours, 7 days or 30 days | 7 days |
| 6 | Founder commands (price, availability, tax, clock) run as separate terminal processes and are not announced to open screens; screens pick them up at the next read, within REQ-005.1's 60 seconds | ADR-0010 | **Withdrawn 2026-12-13:** after correction, ADR-0010's once-a-second tick carries a change stamp read from committed data, so changes made from a terminal reach open screens within about a second | — |
| 7 | Two stated exceptions: a browser's first read of its cart starts an empty cart; an order's "as soon as possible" estimate is recalculated at confirmation (BR-025) although the order is otherwise a copy of the stored review | ADR-0009, ADR-0008 | Accept, or ask for another design | Accept |
| 9 | BR-031 says an order number is "unique", with no scope | ADR-0007 | (a) Unique within a restaurant; a lookup by number takes the configured restaurant. (b) Unique across the product, as literally written | (a) if Option 2 is accepted; under Option 1 the question does not arise |
| 8 | Wording difference, not blocking Stage A. Requirements section 7, "Deliberately left for later": "Stage C: … separation of one restaurant's data from another's". Brief section 6c: "One restaurant, one location (OC)", and F-5 "Many restaurants and locations on one system — Later" | — | (a) Leave it, and resolve before Stage C is planned. (b) `business-analyst` aligns the wording now | (a) |

For `database-architect` and `ai-architect`, not for the owner: the needs listed in the
records' follow-up sections (the review record and its constraints; order-number
generation; which data is product-wide; whole cents on the wire; a re-sent chat message
not acted on twice; evaluation orders that would remind indefinitely on an open dashboard).

**Resolution:** partly resolved by the owner, 2026-12-13, on accepting ADR-0007 to ADR-0011. Settled: item 1 (option 2); item 2 (a recorded architectural exception — "Do not create another product requirement"); items 4, 5 and 7 (ADR-0008 and ADR-0009 accepted as proposed); item 6 (withdrawn); item 9 (the per-restaurant reading of BR-031, accepted with the interpretations as stated). **Still open:** item 3 (whether a frozen or discarded dashboard tab is "Operational" — decided with the hidden-tab validation); item 8 (wording, before Stage C is planned).

### Q-026: The data model draft — assumptions, findings and one review finding

- **Kind:** Assumption
- **Raised:** 2026-12-13 by database-architect; logged by the main session
- **Blocks:** approval of [data-model.md](data-model.md). Nothing else.

The twelve assumptions DM-1 to DM-12 and the nine findings F-1 to F-9 are set out, with
options and recommendations, in data-model.md section 13; they are not repeated here.
Those that need the owner rather than another document:

| Item | For the owner | Recommendation |
|---|---|---|
| DM-1, DM-2 | Order numbers do not restart after a reset, and start at 1001 | Accept both |
| DM-5 | Over-limit allergy text is stored whole (REQ-036.2) with no upper bound; a transport ceiling of 10,000 characters is proposed for `docs/api.md` | Accept as a transport limit, not a business rule |
| DM-6 | The database stores a SHA-256 fingerprint of the browser token, never the token | Accept |
| DM-8 | Allergy terms, reason lists, preparation times and escalation timings are constants, not editable data | Accept |
| DM-11 | AS-1 (Q-024, open) works under any answer | Decide AS-1 before the first slice's task plan |
| F-1, F-2, F-3 | Three refinements of ADR-0008's wording, none changing its decision: the menu lock's exact strength; the reset, which the record's command table omits; a revision counter in place of "the time it committed" | Accept as refinements recorded in the data model; no superseding record |

**Review finding (main session, 2026-12-13), for the next revision of the draft.** Section
6.7: the change stamp counts status-history rows, and a founder deletion lowers the count.
A deletion that removes one row and a new order that adds one within the same one-second
tick leave the stamp unchanged, so an open dashboard would not learn of the new order.
Participant deletion should advance `menu_revision`, as the reset already does. Minor:
it needs a founder command and a new order in the same second.

**Second draft (2026-12-13), after the owner's review.** The owner approved the direction,
agreed in principle with the recommendations above and with AS-1 option (a), kept the
document in Draft, and asked for seven refinements (discovery-notes.md section 2). None
of the items above is settled until the owner approves the revised document.

- **The review finding above is answered** by data-model.md section 6.7: a per-restaurant
  counter, `order_revision`, advanced inside every transaction that creates, changes or
  deletes an order. The suggestion made here (advance `menu_revision`) was not taken, for
  the reasons in that section.
- **New items for the owner**, each set out with options in data-model.md section 13:

| Item | For the owner | Recommendation |
|---|---|---|
| DM-16 | The change stamp reads a transactional counter; the two founder deletions advance it by convention and test; the diner's stamp moves on any order change at the restaurant | Accept |
| DM-13 | One refusing database trigger stops an illegal change of order status; needs a note against ADR-0005 (AM-2) | Accept |
| DM-14 | Database refusal of changes to an order's copied columns | Not now; with the restricted role (Group 5) |
| DM-17 | Change history as a whole price list per revision; `tax_rate_versions` and three columns removed | Accept |
| DM-15 | The application's database role in Stage A | Keep the superuser, as ADR-0004 item 5 |
| DM-18 | `log_error_verbosity = terse` on both servers; a lock timeout on application connections | Accept; for architecture section 8 |
| F-11 | How a refinement that changes no decision is recorded against an accepted ADR: (a) a dated note beneath its Acceptance section, or (b) one short new record | (b) — the workflow says accepted records are immutable |

- **For other documents, not the owner:** F-10 (a typed card number against NFR-030.2's
  verbatim messages) for `business-analyst` and `ai-architect` before A3; F-12 (tests
  added to ADR-0008's list) for task planning; data-model.md sections 10.4 and 11 hand
  rules to architecture sections 8.3 and 8.6 and to `docs/ai-design.md`.

**Independent review by the main session (2026-12-13)** of the second draft, against
ADR-0002 to ADR-0011, the approved requirements and the architecture draft. Read in full:
sections 1.1, 4.1 to 4.4, 4.8, 6.7, 6.8, 6.10, 6.11, 7, 8, 9.5, 9.6, 10.2, 10.4, 10.5, 13
and 15; sections 4.5 to 4.7 and 6.1 to 6.6 in the first draft. Not read line by line:
5, 6.12's individual rows, 9.1 to 9.4, 10.3, 10.6, 11, 12, 14. Mechanical checks: no
undefined requirement identifier; 25 tables defined; no leftover of the removed tables or
of the withdrawn deadlock claim; 31 quotations in section 15 found verbatim in the
accepted records.

- **Blocking defects:** none found.
- **Non-blocking, for later documents:**
  1. The document has doubled, to about 1,800 lines. The testing strategy, the security
     design and the tasks should cite its sections (6.12, 10) and not restate them.
  2. About 28 of the 34 concurrency tests arrive with the first slice. Task planning
     spreads them across that slice's tasks.
  3. Every order write at a restaurant now passes one counter row, so one stalled
     transaction holds up that restaurant's order writes. The lock timeout of DM-18 is
     the net; CT-23 and CT-30 measure the ordinary case.
- **Nothing has been run.** Every definition, the trigger and the lock tables are
  specification until the first migration and its tests exist.

**Resolution:** resolved by the owner, 2026-12-13 ("Approve"). `docs/data-model.md` is Approved. Settled as recommended: DM-1 and DM-2; DM-5 as a transport limit; DM-6; DM-8; DM-11 with AS-1 option (a); DM-13; DM-14 (not now); DM-15 (keep the superuser); DM-16; DM-17; DM-18; F-1 to F-3; and F-11 form (b) — the refinements are proposed as ADR-0012, which awaits the owner's acceptance. Still to be carried into other documents: DM-3, DM-5's ceiling and DM-18 into the architecture and `docs/api.md`; F-10 before A3.

### Q-027: Database roles in Stage A — three restricted roles, or the one superuser

- **Kind:** Conflict
- **Raised:** 2026-12-13 by the main session
- **Blocks:** approval of [security.md](security.md); the foundations task's database set-up.

**The two statements.**

- The owner, 2026-12-13 (discovery-notes.md section 2): "Confirm whether the previously
  requested restricted database roles are incorporated into the approved design. —
  postgres: bootstrap and administration — app_migrator: schema ownership and migrations
  — app_runtime: restricted application operations. If this remains unresolved, flag it
  explicitly for the security design and reconcile the relevant ADRs."
- ADR-0004 (accepted), arrangement item 5: "The application connects as the image's one
  built-in user, a superuser. That is accepted in Stage A … a separate role with fewer
  rights is decided with hosting (Group 5)." The data model approved on 2026-12-13 keeps
  this (section 10.5; DM-15, option (a)).

**Finding.** The three roles are not in the approved design, and no earlier request for
them is recorded in the repository. ADR-0012 does not concern roles.

**Options.** (A) Keep the one superuser in Stage A. (B) Adopt the three roles from the
foundations slice: recorded as a new ADR-0013 refining ADR-0004 item 5, with
data-model.md sections 9.5, 9.6 and 10.5 changed to match as a change to an approved
document.

**Recommendation:** (B) — security.md section 4, SD-1, with the comparison and cost.

**Also open with the security draft** (security.md section 20): SD-2, the start-up
listening check in ordinary mode; SD-3, three database timeouts; SD-4, the acceptance
record shown with each milestone.

**Resolution:** resolved by the owner, 2026-12-13: option (B), three roles from the foundations milestone — ADR-0013, accepted; data-model.md sections 9.5, 9.6 and 10.5 changed to match. SD-2, SD-3 and SD-4 approved; `docs/security.md` is Approved.

### Q-028: The API contract after its focused review

- **Kind:** Question
- **Raised:** 2026-12-13 by the main session
- **Blocks:** approval of [api.md](api.md).

The owner approved AP-1 to AP-3 and asked for a focused review before the contract is
marked Approved (discovery-notes.md section 2). The database architect reviewed
confirmation and transactions (3 blocking, 7 non-blocking, 6 notes — all wording in
api.md, all applied); the main session reviewed sessions, the cookie, errors, live
updates and engine independence. No finding changes a table, a lock, a requirement or
the first slice's scope. Three points are the owner's:

1. **The owner's message ended mid-sentence** ("If the review identifies no material
   conflicts or unresolved"). The contract is therefore left in Draft and put back for
   approval, not marked Approved on a guess.
2. **ADR-0010 rule 3** says the page asks again "whenever a tick's stamp differs from the
   one its last read returned". A page that shows two things (the menu and the cart; the
   queue and one order) can miss a change under that wording. api.md section 1 keeps one
   stamp per thing shown. Read as making the rule exact, within the record — not a
   departure. *Recommendation:* accept that reading; no new record.
3. **data-model.md section 6.3**, the row for "Build a review", does not say "refuse if
   the cart is submitted", although section 5.1 states that rule for every cart command.
   api.md relies on section 5.1. *Recommendation:* add the phrase to section 6.3 as a
   clarification of an approved document.

**Known and accepted, not a defect:** adding a line is not idempotent — if an add was
saved and its reply lost, sending it again doubles the quantity. ADR-0008 decided
against an idempotency key for cart changes. The contract's rule is that the page never
resends a change without first reading the cart again; an order still cannot differ from
what the diner confirmed.

**Resolution:** resolved by the owner, 2026-12-13. `docs/api.md` is Approved. One stamp per thing shown is accepted as a clarification of ADR-0010 rule 3, with no new record; data-model.md section 6.3 is clarified; non-idempotent cart additions are accepted for Stage A, consistent with ADR-0008, with the no-automatic-retry rule stated in api.md section 3.

### Q-029: Points from the cross-document architecture review

- **Kind:** Question
- **Raised:** 2026-12-14 by `software-architect`, `database-architect` and
  `security-architect`; logged by the main session
- **Blocks:** AS-9 and AS-10 block the foundations task becoming `Ready`; AS-11 blocks the
  first slice's task plan; AS-12 blocks nothing.

The review found no conflict that reopens an accepted ADR or an approved decision. Its
corrections are in [architecture.md](architecture.md) (still Draft; change log,
2026-12-14). Four points are the owner's, stated in architecture section 13:

| ID | Point | Options | Recommendation |
|---|---|---|---|
| AS-9 | ADR-0013 names two local credential files and does not say which holds the **test** roles' passwords | (a) The second (tools) file, read by a tests-only settings object. (b) A third, tests-only file. (c) Fixed values committed to the repository | (a): no new file, and the server's settings never see a migrator-class password |
| AS-10 | ADR-0013's role table says `app_runtime` is used by "The FastAPI process, and nothing else"; its rule 4 says "Menu and settings commands and the clock run as `app_runtime`", from the terminal. The read-only integrity check is not named | (a) Read the table as "no other program": the founder's menu, settings and clock commands, and the integrity check, connect as `app_runtime` from the application's file. (b) Hold the table literally — a new record | (a), confirmed in the owner's words; no new record |
| AS-11 | The settable clock arrives with the widening after the first slice (data model section 1.1), so first-slice tests cannot fix a literal time such as 6:00 pm | (a) First-slice tests and acceptance criteria state times relative to the engine's clock; RO-1's literal times are shown from the widening. (b) Move the clock setting into the first slice — a change to the approved slice plan | (a) |
| AS-12 | `security.md` section 17 rule 3 and ST-14 say a timeout "is answered as a fault"; `api.md` section 3 answers it 503 `unavailable`. Also `security.md` sections 3 and 12 and ST-15 say `.env` in the singular, against ADR-0013's two files | (a) `security-architect` aligns the wording of `security.md` — clarifications, no change of meaning. (b) Leave it, with the architecture's reading on record | (a) |

**Resolution:** resolved by the owner, 2026-12-14, with the approval of `docs/architecture.md`: option (a) on all four, with clarifications recorded in architecture sections 8.2, 8.3, 8.4 and 13 and in the change log of `docs/security.md`. With the same message the owner approved the phone-check procedure (Q-024 AS-2) and confirmed a Mac running macOS (Q-024 AS-3). Docker's installation and terms remain the owner's own action (AS-8).

### Q-030: Authorising pushes and merges during a task

- **Kind:** Question
- **Raised:** 2026-12-14 by the main session
- **Blocks:** the first push of TASK-001's branch. Local implementation is not blocked.

The owner, 2026-12-14: "Remote pushes and repository setting changes require my explicit
authorization." and "Use feature branches and pull requests." The checks run in GitHub
Actions only once a branch is pushed and a pull request is open, and a task usually
takes several pushes (review rounds). `docs/workflow.md` says a task that is ready to
merge "is merged without a separate approval request".

| # | Point | Options | Recommendation |
|---|---|---|---|
| 1 | How often authorisation is asked | (a) Once per task: "push TASK-001's branch and open its pull request" covers later pushes to that same branch. (b) Every push | (a): the branch is the unit the owner approved work on; nothing reaches `main` by it |
| 2 | Who merges the pull request once the task is `Reviewed` and the checks pass | (a) The owner presses merge on GitHub — the authorisation and the action are one. (b) Codex merges after the owner says so in its session | (a) |
| 3 | The proposed branch protection for `main` (in TASK-001) | Approve, change, or leave unprotected for now | Approve once TASK-001's workflow has reported its check names, since a required check that never reports blocks every merge |

The repository is public (checked 2026-12-14), where standard GitHub-hosted runners are
normally free of charge; the owner verifies the included usage and spending controls
before the first remote run, as directed.

**Resolution:** resolved by the owner, 2026-12-14. (1) Pushing a task branch is authorised once per task and covers later pushes to that branch until the task is complete; opening a pull request is authorised separately; no direct push to `main`, no force push, no rewriting of shared history. (2) The owner merges pull requests by hand, after successful checks and independent review. (3) Branch protection is not yet approved: it depends on the repository's visibility — see Q-032. Recorded in `docs/workflow.md` and `AGENTS.md`.

### Q-031: Assumptions in the foundations task files

- **Kind:** Assumption
- **Raised:** 2026-12-14 by `software-architect`; logged by the main session
- **Blocks:** TA-1 blocks TASK-002 becoming `Ready`; TA-2 and TA-3 block TASK-004. TASK-001
  and TASK-003 are not blocked.

| # | Point | As written in the task | Options | Recommendation |
|---|---|---|---|---|
| TA-1 | How one migration file names its grantee on both servers. ADR-0013 rule 1 puts each grant "in the migration that creates each table"; rule 7 gives the test server "the same three roles under test names" | Migrations grant to `app_runtime`. On the test server `app_runtime` and `app_migrator` also exist as roles that cannot log in, and the test login roles are members that inherit from them | (a) As written. (b) Another mechanism from `database-architect` or `security-architect` | (a), after one confirmation by `security-architect` that it keeps ADR-0013's guarantees and the guard's `session_user` check |
| TA-2 | How the phone link answers an address outside its allow-list. No approved document says | 404 `not_found`, since no Stage A reply is 401 or 403 (`docs/api.md` section 3) | (a) 404. (b) 403 | (a) |
| TA-3 | Whether "answers one client address only" covers loopback | The one-client rule applies to the phone-link listener only; the founder can still use the dashboard on the Mac while the phone uses the diner site | (a) As written. (b) One client in total while the mode runs | (a): the trial procedure has the founder at the dashboard while a participant orders |
| 4 | "Security checks" in CI (the owner's F-1 list) | The automated security tests as they arrive, the secret-file test, locked installs, a test of the workflow file's own triggers and permissions, and actions pinned to commit SHAs. No dependency audit or secret scanner: `docs/security.md` places those at T2 | (a) As written. (b) Add an audit or scanner now — a change to the approved security design | (a) |
| 5 | Where Playwright first appears | Declared and pinned in TASK-001; first used, and browsers downloaded, in TASK-003 | (a) As written. (b) Wholly in TASK-003 | (b): it matches "introduce checks incrementally" |
| 6 | Who runs the Mac-side checks | Codex runs the listening-port checks on the owner's Mac and records them; the owner alone changes Docker, network, hotspot and sharing settings and does everything at the iPhone | Confirm that Codex runs on that Mac | Confirm |

Recorded, not for decision: the populated previous-version migration check
(`docs/data-model.md` section 9.2) and the API type generator (ADR-0011 rule 7) need the
first slice's tables and routes and are carried to its tasks; Safari cookie persistence
likewise (`docs/api.md` section 2 says "the foundations task" — to be clarified there when
the first slice is planned). The iPhone's real width is recorded by the owner; the
360-pixel case of NFR-010.1 is an automated browser test.

**Resolution:** resolved by the owner, 2026-12-14. Item 4 accepted as written; dependency vulnerability scanning and further security tooling stay pre-pilot obligations (`docs/security.md`, T2). TA-1, TA-2 and TA-3 accepted; TA-1 was verified by `security-architect` in a focused review on 2026-12-14: it holds, with corrections now in TASK-002 — the one membership and its options stated exactly (`INHERIT TRUE, SET FALSE, ADMIN FALSE`), the test migrator login owning the test databases, no `app_migrator` on the test server, harness-created databases stripped of `PUBLIC`'s defaults, a check that no migration names a test role, and a comparison of the development database's schema dump. Not run against a server: TASK-002's tests prove it. Two follow-ups, neither blocking: a clarifying line for `docs/data-model.md` section 9.5 (the test server also holds the non-login `app_runtime`), and whether `docs/security.md` section 4 should state that `PUBLIC` still gives every role `CONNECT` on the server's built-in databases. Item 5 stays as written. Item 6: the owner intends to run Codex locally on the Mac in this repository; Codex verifies and records its actual environment before relying on Mac-specific checks (`AGENTS.md`).

### Q-032: Repository visibility before any further push

- **Kind:** Question
- **Raised:** 2026-12-14 by the main session, at the owner's direction
- **Blocks:** every push, pull request and remote CI run (TASK-001 AC-17). Not local work.

The owner, 2026-12-14: "The repository is currently public, but this is a commercial
software product. I prefer a private repository."

**What is already public.** The push the owner instructed on 2026-12-13 published 42
files, among them the product brief, the requirements, the discovery notes (the owner's
messages verbatim, and the company's name), the customer discovery kit, the open
questions including the legal ones, and the voice feasibility plan. The repository has
no forks, stars or watchers (checked 2026-12-14). Making it private stops further
access; it cannot recall what was already cloned, cached or indexed.

**The unpushed commits** (12 on 2026-12-14) were scanned: no password, key, token,
e-mail address, telephone number or local file path. They add design documents of the
same kind — API contract, UI design, security design, task files — and more of the
owner's messages verbatim.

**Consequences of private, on a personal GitHub Free account** (GitHub's documentation,
read 2026-12-14; the account's plan was not confirmed):

| | Public | Private on Free |
|---|---|---|
| Standard-runner Actions usage | Free | An included monthly amount ($12, about 2,000 Linux minutes at the listed rate); with no payment method, usage is blocked when it runs out |
| Protected branches | Available | Listed only under GitHub Pro and Team — so the proposed branch protection would not be enforceable |
| Artifacts | — | 500 MB shared with Packages |

| Option | What it means |
|---|---|
| (a) Private on Free | No cost. CI works within the included amount. "No direct push to `main`" rests on the rule in `AGENTS.md` and the owner merging by hand, not on GitHub enforcing it |
| (b) Private on GitHub Pro | A paid subscription — the owner's own action. Branch protection enforceable |
| (c) Stay public | Free CI and enforceable protection; every further document is published |

**Recommendation:** (a) now, since the owner prefers private and merges by hand anyway;
move to (b) before a second person or an external pilot. Under either, before the first
remote run: confirm no payment method is on file or set a zero Actions budget, and set
default workflow permissions to read-only.

**Resolution:** partly resolved by the owner, 2026-12-14. Settled: the owner changes visibility and every GitHub setting personally; branch protection rests on the development workflow until the plan supports native enforcement; billing controls and read-only workflow permissions are verified before any remote CI run; no push is authorised. **Visibility resolved by the owner, 2026-12-14: the repository stays public for now**, superseding the earlier preference for private — GitHub Free, standard runners, native branch protection. Branch protection approved in principle: pull requests required for `main`; the `checks` status required once CI is operational; branches up to date; zero required approving reviews; no force push or deletion; the owner merges by hand. Applying it is a repository setting and needs the owner's separate approval.

### Q-033: A native POS as the next major phase — against the approved brief

- **Kind:** Conflict
- **Raised:** 2026-12-18 by the main session
- **Blocks:** every change to an approved document on account of the POS, and all POS requirements and design. **Does not block Stage A:** TASK-003, TASK-004 and the first slice continue unchanged.

**Statement A** — the owner, 2026-12-18 ([discovery-notes.md](discovery-notes.md) §2, "Owner's direction — a native POS")
> I would like to expand our existing restaurant automation platform by adding our own native Restaurant Point of Sale (POS) system in the next development phase. … Add the POS system as the next major phase after the current MVP.

**Statement B** — approved documents. Each row cannot stand beside the request as written.

| # | Approved text | Where | What the request asks for |
|---|---|---|---|
| 1 | "Replacing the restaurant's POS, or its sales and tax reporting — The product adds an ordering route; it is not a till." (R) | Brief §10 | A native POS; tax, sales and cash reports |
| 2 | "Delivery, QR-code ordering and dine-in table management remain excluded (OC)." | Brief §2, §10 | Dine-in and delivery orders; table management; QR-code and table-level QR ordering |
| 3 | "Marketing, loyalty, coupons, gift cards, catering and multi-day advance orders, native mobile apps — None is needed to prove the value proposition." (R) | Brief §10 | Loyalty and rewards; marketing automation; coupons; a native Android application as a candidate |
| 4 | "An AI-powered ordering platform through which a restaurant receives and manages **pickup** orders"; "with no POS integration to buy or wait for"; G-3 "without POS integration" | Brief §2, §5 | "A comprehensive AI-powered restaurant management platform" |
| 5 | "Commercial production investment must be supported by customer evidence."; "Nothing is CUSTOMER-VALIDATED."; Stages C and D are decided on "Customer evidence" | Brief §1, §5, §6 | A POS phase placed on the roadmap before any restaurant has been interviewed |
| 6 | M-10: "the product is never the only way to order" (R) | Brief §6c | A till is, by its nature, the only way the restaurant takes money while it is in use |
| 7 | "about 15–20 hours a week and $150–$300 a month"; G-5: support ≤ 1 founder hour per restaurant per month; G-9: setting up one restaurant ≤ 8 founder hours | Brief §5 | Printers, cash drawers, card readers and tablets to install and support on site; test hardware is a paid commitment |
| 8 | An order's lines, prices, tax and total "never change afterwards" (BR-032); D-14: "Defer editing confirmed order contents"; one cart "becomes at most one" order | Requirements BR-032; brief §16; data model §3 | Hold, retrieve and modify orders; open tabs; split checks; items sent to the kitchen before the bill is closed |
| 9 | "the engine is the only code that reads or writes the database"; "nothing else: no separate front-end server, queue, cache, background worker or relay" | Architecture §2 (ADR-0002); ADR-0006 | SQLite on devices, synchronisation, a hardware bridge or a local server — each a new running part, or a second place where order rules run |
| 10 | D-1 (whose payment account takes the money) is undecided; Q-006 (card-payment compliance, who is the merchant, refunds, sales tax) is open | Brief §16; Q-006 | Card-present payments, refunds, tips, reconciliation |

**Why they conflict / what is unknown.**

- **Rows 1–4 are scope.** The owner set or approved them and may change them. What is needed is the changed wording, approved with its impact in view (workflow, "Changing an approved requirement"). The eleven-part vision in brief §2 would become the twelve-module vision of the request.
- **Rows 5–7 are rules about when the business invests and what it promises a restaurant.** The request does not say whether they still hold for the POS. They are business decisions and are not made by default.
- **Rows 8–10 are design facts.** They do not stop the POS; they mean it cannot be "another channel" on the present order model without new decision records, and that payments wait on a legal answer already logged.
- **"The current MVP" has two possible meanings.** The documents call Stage A a prototype ("The prototype is not the MVP") and Stage C the commercial MVP. What is being built today is Stage A.
- **The sub-phase names collide.** "Phase A" to "Phase E" would sit beside Stages A to D and milestones A0 to A5.

**What the main session challenges** (RECOMMENDATION unless marked; the owner asked for a critical evaluation).

1. **Size against evidence.** Stage A — a prototype with no payments, hardware, sign-in or offline mode — is estimated at 205–325 founder hours (requirements §10.4). The POS list contains each of those four and much more. A first rough ESTIMATE is several times Stage A: years, not months, at 15–20 hours a week. It is the largest investment the product could make, and no rung of the evidence ladder (brief §11) has been reached.
2. **The real argument for it is already in the brief.** Risk 3: "A separate dashboard outside the POS was rated the likeliest reason a restaurant abandons the product." A native POS removes that risk; so does integration with the POS a restaurant already has (F-6), at far lower cost for restaurants that will not change tills. Which one a restaurant wants is a customer question. Brief §17 already lists "which POS each runs" among the things only restaurants can answer.
3. **Square Terminal as the reader ties each restaurant to a Square account.** Square sells its own restaurant POS and already offers its sellers conversational and voice ordering (notes §19e). The native POS must therefore win on something Square's does not do. What that is has not been tested (ASSUMPTION).
4. **"Offline-first", "a browser application" and "no duplicated business logic" pull against each other.** The ordering rules run in one Python engine on a server (ADR-0002; goal G-2). A till that keeps working with no internet needs those rules inside the restaurant: either a small local server running the same engine, or a second copy of the rules on the device, which G-2 forbids. This is the most expensive single item in the request and should be evaluated before it is promised. A simpler first step: an online counter till with a narrow, defined behaviour when the connection drops.
5. **"Hardware-independent" is a test matrix one person cannot hold.** Windows, Android, iPad, USB, Bluetooth, Ethernet and Wi-Fi at once multiply every printer and drawer test. Recommend one reference kit first, others when a paying restaurant needs them.
6. **Not needed, or not yet.** An event-driven style with its own infrastructure (ADR-0010 deliberately has none; a database table of pending work is enough if a need appears). A payment abstraction built for providers that are not yet integrated: design the boundary, implement one. Sub-phase E (inventory, ingredients, purchase orders, suppliers, food costing) is a second product. Kiosks, Bluetooth printers and automatic device discovery can wait for a customer who asks.
7. **Missing from the list.** Menu management screens for the restaurant (today the founder loads the menu from a terminal). Sales-tax and tip reporting duties, which are legal questions like Q-006. A written fallback for when the till is down. A training mode. Export to the restaurant's accountant. Gift cards and store credit (excluded today). The on-site installation and support model. "Shift" is used for two different things — a cash drawer session and an employee's working hours — and they need separate names.
8. **What the MVP should change now: probably very little.** The foundations already fit: one engine behind thin adapters, every record owned by a restaurant, whole cents, status history that is only added to, and NFR-032's rule that later capabilities are "not designed out, and nothing is built for them". The owner's own boundary of 2026-12-12 still applies: "Do not add new infrastructure or production capabilities merely to accommodate hypothetical future requirements." The likely form is a short list of design sentences, and a decision record only where a later change would be costly once real data exists. The list needs High-effort analysis and is not written yet.

**Impact if left unresolved:** the brief and the request describe two different companies. Any POS document written now would rest on a scope the approved brief excludes.

**Options:**

1. **Stage E, planned now, built on evidence.** Add "Stage E — Native POS" to the brief after Stage C, with sub-phases E1 to E5 in place of "Phase A" to "Phase E". Lift exclusions 1–3 for Stage E only. Stages A to C keep their scope word for word. Row 5's rule stays: the POS is planned now and built only when the evidence the brief already asks for supports it, at a decision point the owner names. F-6 stays beside it as the cheaper route for restaurants that keep their till.
2. **Committed next.** The POS follows Stage A directly and is not gated on customer evidence. Row 5's rule is changed for it, and Stage C's first live restaurant may be a POS installation.
3. **Integration first.** The POS stays out of scope for now; F-6 is brought forward and the native POS is revisited after the first pilots.

**Recommendation:** 1. It records the owner's vision in full, costs only documentation now, protects Stage A, and leaves the largest spending decision where the brief already puts every such decision: after restaurants have been asked.

**Resolution** (2026-12-18, product owner): option 1 — "Yes, go ahead". The POS is planned now as Stage E, after Stage C, and is built only when customer evidence supports it. The changed wording of the brief is drafted in [pos-plan.md](pos-plan.md) and is not in force until the owner approves it; until then brief §2 and §10 stand as written.

### Q-034: POS architecture, schema, APIs and backlog requested before POS requirements exist

- **Kind:** Conflict
- **Raised:** 2026-12-18 by the main session
- **Blocks:** the POS documentation itself: which documents are written, in what order, and with what standing.

**Statement A** — the owner, 2026-12-18 ([discovery-notes.md](discovery-notes.md) §2)
> Review and update all relevant existing project documents, including: … System architecture · Database schema and ER diagrams · API specifications · … · Development backlog · Architecture decision records … Do not simply provide recommendations in the chat. Make the actual documentation changes.

**Statement B** — `docs/workflow.md`, Stages (Approved); and the owner's resolution of Q-001, 2026-12-12
> technical design and implementation for a capability do not begin until its product requirements are approved

> The implementation roadmap is deferred until the relevant product requirements and technical architecture are approved. The approved workflow is unchanged.

Also `docs/workflow.md`, Principles: "Code and specification that no requirement asks for is scope creep"; and Document status: a change in meaning to an approved document needs the owner's approval of that change.

**Why they conflict / what is unknown.** No POS requirement exists, and the brief excludes a POS (Q-033). Writing a POS schema, API contract, decision records and task backlog into the approved documents now would be design ahead of requirements — the case Q-001 settled. It would also leave Codex reading approved specifications that describe a product nobody has agreed to build yet. Against that, the owner wants more than chat advice, and three of the fifteen deliverables are useful only now: the gap analysis, what to change during the MVP, and what can wait.

**Impact if left unresolved:** either nothing is written, or a large set of unapproved specifications is written once and goes stale before the POS starts.

**Options:**

1. **Workflow order.** The brief change first; then POS requirements; then design; then tasks. Each approved before the next begins. Slowest; no exception needed.
2. **One planning document, as with the voice experiment.** The brief change is drafted for the owner's approval (Q-033). Beside it, one Draft document — `docs/pos-plan.md`, "authorises nothing" like `voice-feasibility-plan.md` — carries all fifteen deliverables at planning depth: gap analysis, what is reused, what to change now and what can wait, candidate entities, APIs and state machines as outlines, the client and hardware comparison with researched prices, the offline and payment strategies, sub-phases with a prioritised backlog and exit criteria, estimates, risks, and readiness criteria for a first installation. Approved documents receive only a one-line pointer to it, plus any change the "change now" analysis justifies — each such change as a proposed decision record put to the owner. Detailed requirements, specifications and task files are written per sub-phase, in workflow order, when that sub-phase is taken up. The owner grants this explicitly, as an exception to the stage order for planning purposes.
3. **Everything now.** Every listed document is edited and new specifications are created for the whole POS. Needs the owner to set aside the stage order and Q-001 for the POS, and makes the approved documents describe unbuilt, unvalidated scope.

**Recommendation:** 2. It gives the owner every deliverable in a form that can be read, challenged and approved as one thing, keeps Stage A's documents clean for Codex, and defers only detail that would be rewritten anyway.

**Also needed from the owner before drafting:** the plan's design sections (offline synchronisation, payments, schema, security) are High-effort work under the owner's effort rule; and the documents belong to the specialist roles in `CLAUDE.md`, which may be used only with the owner's authorisation.

**Resolution** (2026-12-18, product owner): option 2 — "Yes, go ahead", written by the main session at High effort. One Draft planning document, [pos-plan.md](pos-plan.md), which authorises nothing. Detailed requirements, specifications and tasks are written per sub-phase, in workflow order, when a sub-phase is taken up.

*Applied again, 2026-12-18.* The owner's payment-processor decisions of the same day (Square and Helcim; discovery notes §2) asked for the architecture, requirements, schema, API and decision records to be updated. They are part of the same POS phase, so they were handled the same way: in the Draft [pos-plan.md](pos-plan.md) (section 9), with changes to approved documents proposed in its section 19.1. No approved document changed in meaning.

*Applied a third time, 2026-12-18.* The owner asked for a task-level backlog of Stage E. It is a second Draft, [pos-implementation-backlog.md](pos-implementation-backlog.md), which authorises nothing: its entries are not `tasks/TASK-###` files and none is `Ready`. They become tasks only through the workflow, after the gate, the requirements, the specifications, the decision records and the slice plan. Its section 11 lists what is unresolved.
