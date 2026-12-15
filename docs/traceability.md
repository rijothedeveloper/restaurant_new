# Traceability matrix

Maps every requirement to the tasks that implement it and the reviews that verified it.
Maintained by Claude (`business-analyst` for requirements, `software-architect` for
tasks, the main session for review verdicts). See [workflow.md](workflow.md#traceability).

**How to read it:** a requirement row with no task is a gap; a task that appears in no
row is scope creep. Both must be raised with the product owner.

## Requirements → tasks → reviews

**Stage A.** The rows below come from [requirements.md](requirements.md), which is
`Approved` (product owner, 2026-12-13). No task exists yet: tasks are written at task
planning, a slice at a time, after the design that slice depends on is approved. Business rules (`BR-###`) and AI evaluation criteria (`EVAL-###`) are numbering
series internal to that document; they have no rows of their own and are reached through
the requirements that cite them (the evaluation criteria through REQ-080 to REQ-083).

**Milestone** is the first of the owner's milestones A1 to A5 at which the requirement
must hold (requirements §10). A0 — design approval and foundations — holds one
requirement, NFR-032, which is checked by reading the design documents.

| Requirement | Summary | Priority | Milestone | Goal | Tasks | Code review | QA review | Status |
|---|---|---|---|---|---|---|---|---|
| REQ-001 | Realistic menu | Must | A1 | G-1 | — | — | — | Not started |
| REQ-002 | Browse the menu, at any hour | Must | A1 | G-1 | — | — | — | Not started |
| REQ-003 | Customise an item | Must | A1 | G-1 | — | — | — | Not started |
| REQ-004 | Unavailable items | Must | A1 | G-2 | — | — | — | Not started |
| REQ-005 | A menu change takes effect on every interface | Must | A1 | G-2 | — | — | — | Not started |
| REQ-010 | Add an item to the cart | Must | A1 | G-1 | — | — | — | Not started |
| REQ-011 | Change a cart line | Must | A1 | G-1 | — | — | — | Not started |
| REQ-012 | Remove a line or empty the cart | Must | A1 | G-1 | — | — | — | Not started |
| REQ-013 | Cart totals | Must | A1 | G-10 | — | — | — | Not started |
| REQ-014 | One shared cart | Must | A3 | G-2 | — | — | — | Not started |
| REQ-015 | Checkout details shared between chat and cart | Should | A3 | G-2 | — | — | — | Not started |
| REQ-016 | One consistent cart under simultaneous change | Must | A4 | G-10 | — | — | — | Not started |
| REQ-020 | Contact details | Must | A2 | G-1 | — | — | — | Not started |
| REQ-021 | Pickup time (‡ same-day scheduled times verified at A4) | Must | A2 | G-1 | — | — | — | Not started |
| REQ-022 | No order while ordering is closed | Must | A2 | G-1 | — | — | — | Not started |
| REQ-023 | Review before confirming | Must | A2 | G-10 | — | — | — | Not started |
| REQ-024 | Confirm what was shown | Must | A2 | G-10 | — | — | — | Not started |
| REQ-025 | One confirmation, one order | Must | A2 | G-10 | — | — | — | Not started |
| REQ-026 | No order without explicit confirmation | Must | A2 | G-10 | — | — | — | Not started |
| REQ-027 | Order confirmation | Must | A2 | G-1 | — | — | — | Not started |
| REQ-028 | Order tracking on screen | Must | A2 | G-3 | — | — | — | Not started |
| REQ-029 | No change by the diner after confirmation | Must | A2 | G-10 | — | — | — | Not started |
| REQ-030 | Pay at pickup | Must | A2 | G-1 | — | — | — | Not started |
| REQ-031 | Estimated and staff-confirmed pickup times are distinguished | Must | A2 | G-1, G-3 | — | — | — | Not started |
| REQ-033 | An allergy-related note is kept word for word | Must | A2 | G-10 | — | — | — | Not started |
| REQ-034 | The diner is told when the restaurant has not accepted the order | Must | A4 | G-3 | — | — | — | Not started |
| REQ-035 | Declare an allergy explicitly | Must | A2 | G-10 | — | — | — | Not started |
| REQ-036 | An allergy statement over the supported limit is never cut, and blocks the order | Must | A2 | G-10 | — | — | — | Not started |
| REQ-040 | Disclosure that the assistant is automated | Must | A3 | G-1 | — | — | — | Not started |
| REQ-041 | Order by conversation | Must | A3 | G-1 | — | — | — | Not started |
| REQ-042 | Spelling variations of menu names | Must | A3 | G-1 | — | — | — | Not started |
| REQ-043 | Clarify instead of guessing | Must | A3 | G-1 | — | — | — | Not started |
| REQ-044 | Follow a correction | Must | A3 | G-1 | — | — | — | Not started |
| REQ-045 | Answer menu questions from approved information | Must | A3 | G-1 | — | — | — | Not started |
| REQ-046 | Nothing invented; the ordering rules decide | Must | A3 | G-10 | — | — | — | Not started |
| REQ-047 | Dietary labels repeated, never inferred | Must | A3 | G-10 | — | — | — | Not started |
| REQ-048 | Allergy questions referred; no assurance | Must | A3 | G-10 | — | — | — | Not started |
| REQ-049 | Pickup time and contact details in conversation | Must | A3 | G-1, G-2 | — | — | — | Not started |
| REQ-050 | Read-back before confirmation | Must | A3 | G-10 | — | — | — | Not started |
| REQ-051 | Submit only on explicit confirmation of the latest read-back | Must | A3 | G-10 | — | — | — | Not started |
| REQ-052 | Hand over when the assistant cannot complete | Must | A3 | G-1 | — | — | — | Not started |
| REQ-053 | Assistant unavailable | Must | A3 | G-1 | — | — | — | Not started |
| REQ-054 | Identical carts give identical orders, whatever the interface | Must | A3 | G-2 | — | — | — | Not started |
| REQ-055 | An allergy-related statement in conversation is kept word for word | Must | A3 | G-10 | — | — | — | Not started |
| REQ-056 | Declare an allergy while ordering by conversation | Must | A3 | G-10 | — | — | — | Not started |
| REQ-060 | Order queue | Must | A2 | G-3 | — | — | — | Not started |
| REQ-062 | Audible alert when a new order arrives | Must | A2 | G-3 | — | — | — | Not started |
| REQ-063 | Audible reminders until the order is acted on | Must | A4 | G-3 | — | — | — | Not started |
| REQ-064 | Staff can tell when sound is not working | Must | A2 | G-3 | — | — | — | Not started |
| REQ-065 | Staff can tell when the dashboard is not live | Must | A4 | G-3 | — | — | — | Not started |
| REQ-066 | Reconnection retrieves everything and resumes the alerts | Must | A4 | G-3 | — | — | — | Not started |
| REQ-067 | Accept an order with a preparation time | Must | A2 | G-3 | — | — | — | Not started |
| REQ-068 | Reject a pending order with a reason | Must | A2 | G-3 | — | — | — | Not started |
| REQ-069 | Mark an order ready, then collected | Must | A2 | G-3 | — | — | — | Not started |
| REQ-070 | Finished orders remain viewable | Should | A2 | G-3 | — | — | — | Not started |
| REQ-071 | Staff cancel an accepted order | Should | A4 | G-3 | — | — | — | Not started |
| REQ-072 | An unacknowledged order is marked overdue | Must | A4 | G-3 | — | — | — | Not started |
| REQ-073 | Allergy statements are flagged prominently for staff | Must | A2 | G-10 | — | — | — | Not started |
| REQ-074 | Staff review an allergy statement before accepting | Must | A2 | G-10 | — | — | — | Not started |
| REQ-080 | Run the accuracy evaluation | Must | A3 | G-1 | — | — | — | Not started |
| REQ-081 | Integrity verified on every order | Must | A2 | G-10 | — | — | — | Not started |
| REQ-082 | Conversation outcomes counted | Must | A3 | G-1 | — | — | — | Not started |
| REQ-083 | AI cost per conversation | Must | A3 | G-8 | — | — | — | Not started |
| REQ-084 | Menu-loading hours recorded (a founder's log; nothing to build) | Must | A1 | G-9 | — | — | — | Not started |
| REQ-085 | The assistant can be exercised against a simulated AI provider | Must | A3 | G-10, G-8 | — | — | — | Not started |
| NFR-001 | A new order reaches staff within 5 seconds, when connected, operational and sound enabled | Must | A2 | G-3 | — | — | — | Not started |
| NFR-003 | A status change reaches the diner within 5 seconds | Must | A2 | G-3 | — | — | — | Not started |
| NFR-004 | Assistant response time | Should | A3 | G-1 | — | — | — | Not started |
| NFR-005 | Menu and cart responsiveness | Should | A1 | G-1 | — | — | — | Not started |
| NFR-006 | Prototype load | Should | A4 | G-3 | — | — | — | Not started |
| NFR-010 | Supported browsers for the Stage A demonstration | Must | A1 | G-1, G-3 | — | — | — | Not started |
| NFR-011 | The cart survives | Must | A1 | G-1 | — | — | — | Not started |
| NFR-012 | No confirmed order is lost or duplicated by an interruption | Must | A2 | G-10 | TASK-002 (foundations only, in part) | — | TASK-002: code review r3 Approve; QA, focused migration and focused authorisation r1 Approve with notes, covered by r3 | In progress — TASK-002 reviewed |
| NFR-015 | Accessibility basics | Should | A1 | G-1 | TASK-003 (foundations only, in part) | — | — | Not started |
| NFR-020 | No real customer data, and plainly a demonstration | Must | A1 | G-1 | TASK-001, TASK-003 (foundations only, in part) | — | TASK-001: code review r3 Approve, QA review r2 Approve | In progress — TASK-001 reviewed and merged |
| NFR-021 | No outbound messages | Must | A2 | G-1 | — | — | — | Not started |
| NFR-022 | Test data kept, and removable | Must | A3 | G-1 | — | — | — | Not started |
| NFR-023 | Bounded AI spend | Should | A3 | G-8 | — | — | — | Not started |
| NFR-030 | Records for evaluation, integrity and timing | Must | A2 | G-10 | — | — | — | Not started |
| NFR-031 | Test conditions can be produced on demand | Must | A1 | G-10 | — | — | — | Not started |
| NFR-032 | Later capabilities are not designed out, and nothing is built for them (checked by reading the design) | Must | A0 | G-2, G-3 | — | — | — | Not started |
| NFR-033 | Stage A runs only as an isolated demonstration | Must | A1 | G-3, G-10 | TASK-002, TASK-003, TASK-004 (foundations only, in part) | — | TASK-002: code review r3 Approve; QA, focused migration and focused authorisation r1 Approve with notes, covered by r3 | In progress — TASK-002 reviewed |

**Stage A totals:** 65 functional requirements (62 Must, 3 Should) and 17 non-functional
(12 Must, 5 Should). By milestone, functional + non-functional: A0 0 + 1; A1 10 + 7;
A2 25 + 5; A3 23 + 3; A4 7 + 1; A5 none of its own (it completes the evaluation criteria
of requirements §6). The criteria marked ‡ in the requirements — same-day scheduled
pickup — belong to requirements tagged A2 and A3 and are verified at A4.

**Deferred — not Stage A; not to be implemented in Stage A.** Simulated online payment,
kept as documented optional scope by the owner's decision of 2026-12-12 (D-2). These rows
are not gaps: no task is to be written for them.

| Requirement | Summary | Priority | Milestone | Goal | Tasks | Code review | QA review | Status |
|---|---|---|---|---|---|---|---|---|
| REQ-100 | Restaurant payment setting | Later | — | G-1 | — | — | — | Not started |
| REQ-101 | Simulated payment step | Later | — | G-10 | — | — | — | Not started |
| REQ-102 | Payment failure | Later | — | G-10 | — | — | — | Not started |
| REQ-103 | One confirmation, at most one payment | Later | — | G-10 | — | — | — | Not started |
| REQ-104 | Payment taken but order not created | Later | — | G-10 | — | — | — | Not started |
| REQ-105 | Refund when a paid order is rejected | Later | — | G-10 | — | — | — | Not started |
| REQ-106 | Payment status visible | Later | — | G-3 | — | — | — | Not started |
| REQ-107 | Paying for an order placed by conversation | Later | — | G-10 | — | — | — | Not started |

**Status values:** `Not started` · `Specified` (task is Ready) · `In progress` ·
`In review` · `Verified` (reviews passed) · `Done` (merged) · `Accepted` (slice accepted
by the owner) · `Withdrawn`

Example row, for format only:

| Requirement | Summary | Priority | Milestone | Goal | Tasks | Code review | QA review | Status |
|---|---|---|---|---|---|---|---|---|
| REQ-001 | _short summary_ | Must | A1 | G-1 | TASK-003, TASK-004 | Approve | Approve with notes | Verified |

## Gaps and scope creep

| Date | Item | Kind | Raised with owner | Resolution |
|---|---|---|---|---|
| 2026-12-12 | All 82 Stage A requirements (65 REQ, 17 NFR; 76 before the final review of 2026-12-12) have no task | Gap — expected: the requirements were approved on 2026-12-13; design and task planning have not begun | Returned to the main session 2026-12-12 | Open until the slices are planned |
| 2026-12-12 | Brief §13 Stage A item 6, "founder hours against plan" — no requirement | Approved item with no requirement: a project log, not a property of the product | Returned to the main session 2026-12-12; requirements §9 | Requirements §10.4 now gives the plan to log against |
| 2026-12-12 | D-2 simulated online payment; D-14 "require staff intervention" beyond rejection; D-15 "configurable alerts and escalation" — no baseline requirement | Approved decisions not yet met by the baseline, pending the owner | Q-010, Q-011, Q-012 | Decided by the owner 2026-12-12: D-2 deferred (REQ-100…REQ-107, priority Later); D-14 met by REQ-068 and REQ-071; D-15 met by REQ-062, REQ-063, REQ-072 and REQ-066 (P-19), configurable and external escalation deferred |
| 2026-12-12 | REQ-005, REQ-015, REQ-070, NFR-020.1, NFR-023, NFR-031, and the allergy notice in BR-007 — no approved capability names them | Scope beyond the approved items; each justified in requirements §9, REQ-015, REQ-070 and NFR-023 marked removable | Returned to the main session 2026-12-12 | — |
| 2026-12-12 | REQ-071 (staff cancel) and REQ-100…REQ-107 (simulated payment) | Drafted outside the baseline; scope only if the owner chooses | Q-011, Q-010 | Decided 2026-12-12: REQ-071 is a Stage A requirement (Should, P-25); REQ-100…REQ-107 are deferred, not Stage A |
| 2026-12-12 | P-26, "the workflow when staff are unavailable" — only a proposal exists (REQ-034, BR-049) | Approved capability whose content the owner has not decided | Q-018 | Decided by the owner 2026-12-12 (Q-018): REQ-034 is a requirement (Must, A4) and now sits under P-19. A bounded policy for unacknowledged orders and dashboard outages is Stage C, before a live pilot — not a Stage A gap |
| 2026-12-12 | REQ-034 (proposal), REQ-064, and the listed-term recognition of allergy statements (BR-047) — no approved capability names them | Scope beyond the approved items; each justified in requirements §9 | Q-018, Q-017 | REQ-034: decided 2026-12-12, no longer beyond scope. Listed-term recognition: kept as supplementary to the explicit declaration (Q-017, decided 2026-12-12). REQ-064: unchanged |
| 2026-12-12 | A0 — the Stage A design documents, decision records, repository and automated checks — has no requirement and so no row | Work with no product requirement: it comes from the workflow, not from a capability. Not scope creep, but it must be visible in the plan | Q-019; requirements §10.1 and §10.3 | A0 accepted by the owner 2026-12-12 (Q-019). It now holds one requirement, NFR-032, checked by reading the design |
| 2026-12-14 | TASK-001 to TASK-004 (the foundations slice) implement no `REQ`; their criteria cite NFR-012, NFR-015, NFR-020, NFR-033, accepted ADRs, the workflow's quality checks and the owner's CI decision | Not scope creep: the workflow requires the checks and the accepted ADRs require the rest; approved by the owner with the slice plan, 2026-12-14 | Recorded |
| 2026-12-13 | REQ-085, NFR-032, NFR-033 — requirements on how Stage A is tested, designed and run, not on what a diner or staff member can do | Not scope creep: each states a condition the owner set on 2026-12-12 (mock AI provider; later capabilities not designed out; isolated demonstration). NFR-032 forbids building anything for the later capabilities, so a task citing only NFR-032 would itself be scope creep | Returned to the main session 2026-12-13 | — |
| 2026-12-13 | NFR-006 and NFR-015 (both Should) — no approved capability names them; found by the independent verification | Scope beyond the approved items; each justified in requirements §9 and marked removable | Returned to the main session 2026-12-13; shown to the owner at the final review as going beyond the brief | Approved with the requirements, 2026-12-13 |
