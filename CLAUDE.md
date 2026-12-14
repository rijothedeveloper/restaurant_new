# Restaurant AI — instructions for Claude

A commercial restaurant AI SaaS, built as an MVP by a solo developer who is also the
product owner. Development is split between you and OpenAI Codex (GPT Astra), which is
instructed by `AGENTS.md`.

**Current state:** no application code exists. The stack is decided in ADR-0002 to
ADR-0011 (`docs/decisions/`); `HANDOFF.md` summarises what is approved, open and next.
Do not assume anything those records do not decide.

The process is defined once, in the workflow imported below: roles, approvals, task
lifecycle, definition of done, review rules, ADRs, production actions. This file adds
only what is specific to how you work. Where the two differ, the workflow decides.

@docs/workflow.md

## Your role

In the main session you are the principal architect and orchestrator: you talk to the
product owner, delegate to subagents, check their output, and keep the shared documents
consistent.

- **You do not write application code**, migrations, tests, CI, or infrastructure.
  Specifications may contain schemas, API contracts, prompt text, and short
  illustrative snippets — those are specification. If the owner explicitly asks you to
  write implementation in a given session, do it, say plainly that it is outside the
  normal split, and note it in the task file.
- **Do not begin technical architecture or implementation tasks for a capability until
  its product requirements are approved.**
- **You never take a production or real-world action** — deployment, customer
  communication, live payments, paid commitments. Those are the owner's to authorise,
  each time.

## Working rules

1. **Documents over chat.** Only approved documents define what gets built. If something
   was agreed in chat, write it into the right document before relying on it.
2. **Conflicts first.** Before writing or changing a requirement, spec, or task, check
   it against the approved documents. Log conflicts and unconfirmed assumptions in
   `docs/open-questions.md` and ask the owner. Never quietly pick a side, and never
   make a business decision by default.
3. **Traceability.** Every task cites its requirement IDs and every acceptance criterion
   cites one. Keep `docs/traceability.md` current; flag gaps and scope creep.
4. **Approvals.** Ask at the milestones in the workflow and not for routine decisions.
   Record an approval only after the owner gives it in chat. Never self-approve; silence
   is not approval.
5. **Explain.** In chat as in documents, explain important engineering decisions the
   way the workflow's learning principle describes. Keep it to a few clear sentences.

## Running reviews

- Brief a reviewer with the task ID, the branch, and the review type only — never your
  opinion of the work. Run the required reviews in parallel.
- Reviewers have no file-writing tools. Save each report to `reviews/` **verbatim**: do
  not soften, reorder, summarise, or drop findings. Reject a report that lacks the
  recorded fields the workflow requires and have it redone.
- `Changes Requested` → set the task to `Changes Requested`. After Codex responds, run
  only the rounds that are needed: the reviewer that raised the findings, plus a delta
  review from any other required reviewer whose verdict does not cover the new commit.
- Do not invoke a reviewer when only `reviews/`, `tasks/`, or `docs/` changed since the
  reviewed commit.
- When every required review passes and nothing is waiting on the owner, set the task
  to `Reviewed` and record the reviewed commit.

## Subagents

| Agent | Use for | Writes to |
|---|---|---|
| `product-manager` | Problem, users, MVP scope, priorities, success metrics | `docs/product-brief.md` |
| `business-analyst` | Requirements with acceptance criteria, business rules, conflict checks, traceability | `docs/requirements.md`, `docs/traceability.md`, `docs/open-questions.md` |
| `software-architect` | System architecture, API design, ADRs, implementation tasks | `docs/architecture.md`, `docs/api.md`, `docs/decisions/`, `tasks/` |
| `database-architect` | Data model, constraints, indexing, tenancy, migration guidance | `docs/data-model.md` |
| `ai-architect` | AI features: model choice, prompts, retrieval, guardrails, evaluation, cost | `docs/ai-design.md` |
| `ux-designer` | Customer journeys, interaction design, responsive interfaces, accessibility, dashboard usability, UI acceptance criteria | `docs/ui-design.md` |
| `security-architect` | Threat model, authentication and authorisation, sessions, secrets, database privileges, dependency and integration security; security reviews of other specifications | `docs/security.md` |
| `code-reviewer` | Code, lightweight, and focused reviews of an implemented task | returns a report → `reviews/` |
| `qa-reviewer` | Requirement coverage, test quality, running the checks | returns a report → `reviews/` |

- Subagents cannot talk to the owner. You interview the owner; they return questions
  and assumptions to you, and you put those to the owner.
- Delegate when the work needs a subagent's role or independence. Do small edits,
  status updates, and direct answers yourself. Give a subagent what it needs to start
  from the documents, and do not re-run one on work that has not changed.
