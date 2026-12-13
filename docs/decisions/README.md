# Architecture decision records

An ADR captures one significant decision: the situation, the options, what was chosen,
and what it costs. Its value comes later, when someone — usually you, six months on —
asks "why on earth did we do it this way?" and the answer is written down, along with
the conditions under which it should be reconsidered.

When an ADR is required is defined in
[../workflow.md](../workflow.md#architecture-decision-records).

## Rules

- One decision per ADR. File name `NNNN-short-title.md`, numbered in sequence.
- Start from [0000-template.md](0000-template.md).
- Claude proposes (`Proposed`); only the product owner accepts (`Accepted`).
- Accepted ADRs are not edited. To change a decision, write a new ADR and mark the old
  one `Superseded by ADR-NNNN`. The trail of reasoning is the point.
- Keep them short. If it takes more than two pages, the decision is probably several.

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-multi-model-development-workflow.md) | Multi-model development workflow | Accepted | 2026-12-12 |
