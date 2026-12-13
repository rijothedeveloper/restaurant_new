# Restaurant AI

A commercial AI SaaS for restaurants, built as an MVP by a solo developer.

**Status:** project scaffolding only. No application code yet, and no technology stack
chosen — both follow from product discovery and approved requirements.

## How this project is built

Two AI systems work on this repository with deliberately separate responsibilities, and
the product owner decides at every gate.

| Who | Responsibility | Instructions |
|---|---|---|
| **Product owner** | Final decisions. Approves requirements, specs, decisions, and tasks; accepts finished work. | — |
| **Claude** | Product discovery, requirements, business analysis, architecture, database design, API design, AI system design, implementation task definitions, independent code and QA review. | [CLAUDE.md](CLAUDE.md) |
| **OpenAI Codex** (GPT Astra) | Application code, migrations, frontend, backend, automated tests, infrastructure, bug fixes. | [AGENTS.md](AGENTS.md) |

The two systems share nothing except this repository, so everything that matters is
written down:

```
 idea
  │
  ▼
 Discovery ──▶ Requirements ──▶ Design + ADRs ──▶ Task ──▶ Implementation ──▶ Review ──▶ Accepted
  Claude         Claude           Claude          Claude      Codex            Claude     Owner
  docs/          docs/            docs/           tasks/      code + tests     reviews/
                                  docs/decisions/
   ▲ owner approves each of these milestones ▲                   ◀── Codex resolves ─────┘
```

The reasoning behind this split is recorded in
[ADR-0001](docs/decisions/0001-multi-model-development-workflow.md). The full process is
in [docs/workflow.md](docs/workflow.md).

## Ground rules

1. Approved documents in `docs/` are the authoritative source of requirements.
2. Claude owns specifications and task definitions.
3. Codex owns implementation and testing.
4. Claude's reviewers inspect implementations independently against approved requirements.
5. Reviewers never modify application code; they report findings, Codex resolves them, and Claude verifies the fixes.
6. Significant architectural changes require an architecture decision record.
7. Conflicting requirements are surfaced and resolved by the owner before work proceeds.
8. Every task traces to a requirement, and every requirement to its tasks and reviews.
9. Architecture stays as simple as a solo developer building an MVP can sustain.
10. Important technical decisions are explained, not just made.
11. Automated checks — unit and integration tests, linting, type checking, migration
    validation — gate every merge.
12. Merging to `main` never authorises a production deployment, customer communication,
    live payment, or paid commitment; each needs the owner's explicit authorisation.

## Repository layout

```
CLAUDE.md                 Instructions for Claude
AGENTS.md                 Instructions for Codex
.claude/agents/           Claude subagent definitions
docs/
  README.md               Index of documents and their status
  workflow.md             The development process
  traceability.md         Requirement → task → review matrix
  open-questions.md       Conflicts, questions, assumptions awaiting the owner
  decisions/              Architecture decision records (ADRs)
tasks/                    Implementation task definitions (Claude writes, Codex implements)
reviews/                  Independent review reports
```

Specification documents (`product-brief.md`, `requirements.md`, `architecture.md`,
`api.md`, `data-model.md`, `ai-design.md`) are added to `docs/` as each stage begins.

## Claude subagents

| Agent | Role |
|---|---|
| `product-manager` | Problem, users, MVP scope, priorities, success metrics |
| `business-analyst` | Testable requirements, conflict detection, traceability |
| `software-architect` | Architecture, API design, ADRs, implementation tasks |
| `database-architect` | Data model, constraints, tenancy, migration guidance |
| `ai-architect` | Model choice, prompts, grounding, guardrails, evaluation, cost |
| `code-reviewer` | Code and architecture compliance review (read-only) |
| `qa-reviewer` | Requirement coverage and test quality review (read-only) |

## Working with it

**In Claude Code** — ask in plain language; Claude delegates to the right subagent, or
name one:

- "Use the product-manager to run discovery for the MVP."
- "Turn the approved brief into requirements."
- "Design the architecture for REQ-001 to REQ-012 and propose the stack."
- "Write the tasks for the first slice."
- "TASK-003 is in review — review it."

**In Codex** — point it at a ready task:

- "Implement TASK-003." (Codex reads `AGENTS.md`, the task, and the documents it cites.)
- "Address the findings in reviews/TASK-003-code-review.md."

**As product owner** — you approve at milestones: the brief, the requirements, the
architecture and specs, each ADR, the task plan for each slice, and the finished slice.
You also resolve anything in `docs/open-questions.md` and any review finding Codex
disputes. Routine development decisions are not brought to you; they are recorded in the
task and review files where you can read them.
