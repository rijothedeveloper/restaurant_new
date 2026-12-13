# ADR-NNNN: <decision stated as a short noun phrase>

| | |
|---|---|
| **Status** | Proposed \| Accepted \| Superseded by ADR-NNNN |
| **Date** | YYYY-MM-DD |
| **Proposed by** | <subagent> |
| **Decided by** | Product owner |
| **Requirements** | REQ-###, NFR-### |
| **Review group** | <number and name of the group in the decision map, `docs/architecture.md`> |

_Every ADR provides the owner's eleven items (owner, 2026-12-13; discovery-notes §2).
Where each one lives: (1) decision and problem being solved — Context; (2) recommended
approach, (3) simpler alternative, (4) other credible alternatives, (5) advantages and
disadvantages, (6) development and operational complexity — Options considered;
(7) estimated costs; (8) learning value; (9) vendor lock-in and reversibility — their own
sections; (10) consequences for future voice and messaging channels — Consequences;
(11) recommendation and justification — Decision. Stay tight: no padding._

## Context — the decision and the problem it solves

**Decision needed:** one sentence.

What situation forces a decision? Which requirements and constraints apply? State the
problem so that someone who was not there understands why a choice had to be made.

## Options considered

### Option A — <name> (recommended)

What it is, in two or three sentences.

- **For:** …
- **Against:** …

### Option B — <name> (the simpler alternative)

_Always present: the simplest workable option, described fairly, even when it is not the
one recommended. If the recommended option is itself the simplest, say so and say what
the next simplest would be._

- **For:** …
- **Against:** …
- **Cost to migrate later:** what moving from this option to the recommended one would
  take once it has been built on.

### Option C — <name> (other credible alternative)

…

### Comparison

| | A | B | C |
|---|---|---|---|
| Development complexity | | | |
| Operational complexity (one person runs it) | | | |
| Order integrity (I-1…I-4), where relevant | | | |
| Cost to move away later | | | |

## Decision — recommendation and justification

We propose … because … _(When accepted: "We will …".)_

## Estimated costs

Separate **Stage A** from **indicative, later**. Every figure is either a published price
with its source and the date checked, or labelled ESTIMATE with its basis. Include the
founder's time where the options differ.

## Learning value

What the owner learns from this option (brief §18), and — plainly — whether learning
value influenced the recommendation (L-5, L-6). It may decide only between alternatives
that are independently reasonable.

## Vendor lock-in and reversibility

Who we would depend on, what leaving would take, and which direction of change is cheap.

## Consequences

- **Gains:** what becomes easier or possible.
- **Costs:** what becomes harder, what we give up, what new risk we carry.
- **Future voice and messaging channels:** what this decision means for SMS, WhatsApp
  and voice, and confirmation that nothing is built for them now (NFR-032).
- **Follow-up:** specs or tasks that must change as a result.

## Revisit when

The concrete signal that this decision should be reopened (a load threshold, a cost
ceiling, a new requirement, a team size).

## Background for the owner

Answer the owner's five questions, with a concrete restaurant-ordering example and a
small diagram where it helps. Define each term on first use.

- **What problem it solves.**
- **How it works.**
- **Why it is appropriate here.**
- **What would happen without it.**
- **When we would outgrow the simpler solution.**

**Sources** — the primary documentation relied on, each with the date it was checked,
and good further reading.
