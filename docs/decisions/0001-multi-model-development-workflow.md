# ADR-0001: Multi-model development workflow

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-12 |
| **Proposed by** | Product owner (decision stated in the project brief; record drafted by Claude) |
| **Decided by** | Product owner |
| **Requirements** | — (process decision; predates product requirements) |

## Context

The product is built by one person who is product owner, developer, and operator. AI
systems will do most of the specification and implementation work. A single AI system
that writes the requirements, the code, and the review of that code has the same blind
spots at every step: a misunderstanding introduced in the specification is carried into
the implementation and then confirmed by the review. A solo developer has no second
engineer to catch it.

The owner also wants to build engineering judgement through the project, which means
decisions and their reasoning need to be visible, not buried inside generated code.

## Options considered

### Option A — One AI system does everything

Simplest to run: one tool, one set of instructions, no handoff.

- **For:** least process; no context lost between systems.
- **Against:** no independent check. The author of the code grades its own work.
  Requirements tend to live in chat history and drift.
- **Cost to operate:** lowest.

### Option B — Split specification and review from implementation (chosen)

Claude owns discovery, requirements, architecture, task definitions, and review. OpenAI
Codex (GPT Astra) owns implementation and testing. They share nothing but the repository.

- **For:** the reviewer did not write the code and comes from a different model family,
  so its errors are less correlated with the implementer's. Because the two systems
  cannot share a conversation, everything that matters has to be written down — which
  forces requirements and decisions into documents the owner can read and learn from.
- **Against:** handoff overhead; specifications must be complete enough to implement
  without a conversation; two toolchains to maintain.
- **Cost to operate:** moderate. Paid mostly in writing things down, which has value of
  its own.

### Option C — Human-only review of AI-written code

- **For:** strongest independence.
- **Against:** the owner's time is the scarcest resource, and reviewing everything alone
  is the bottleneck this workflow is meant to remove.

## Decision

We will use Option B. The repository's documents are the only interface between the two
systems:

- `docs/` holds approved requirements and specifications; it is the source of truth.
- `tasks/` holds implementation tasks written by Claude and approved by the owner.
- Codex implements `Ready` tasks and writes the tests.
- Claude's reviewers inspect the result against the approved requirements and write
  findings to `reviews/` without changing the code.
- The owner approves at each gate and makes every final decision.

The detailed process is in [../workflow.md](../workflow.md).

## Consequences

- **Gains:** independent verification; requirement-to-task-to-review traceability; a
  written record of why the system is the way it is; clear ownership of every file.
- **Costs:** each feature pays a specification and review overhead. For trivial changes
  this will feel heavy. Specifications that are vague will produce wrong implementations
  rather than clarifying questions, so task quality becomes the main lever on outcome.
- **Risk:** the two systems' instructions (`CLAUDE.md`, `AGENTS.md`) can drift apart.
  `docs/workflow.md` is the single description of the process that both defer to.
- **Follow-up:** none; this ADR establishes the structure the rest of the project uses.

## Revisit when

- The overhead is clearly slowing delivery of small changes — consider a lightweight
  path for trivial fixes (for example, a one-paragraph task and a single review).
- Reviews routinely find nothing, or routinely miss defects that reach the owner —
  either means the review step is not earning its cost in its current form.
- A second human joins the project.

## Background for the owner

- **Separation of duties** is the general principle at work: the party that produces
  work should not be the only party that verifies it. It is why code review, audits, and
  two-person rules exist.
- **Correlated errors:** two checks only add safety to the extent that they fail
  independently. A reviewer that shares the author's context and assumptions tends to
  share the author's mistakes, which is why reviewers here start from the requirements
  rather than from the implementer's description of the work.
- **ADRs** were introduced by Michael Nygard in "Documenting Architecture Decisions"
  (2011); the format used in this folder is a small extension of his.
