# ADR-0014: Terraform describes cloud infrastructure, when there is any

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-14 |
| **Proposed by** | Product owner (the candidate listed in `docs/architecture.md` section 12, Group 5); written up by the main session |
| **Decided by** | Product owner — decided 2026-12-14 |
| **Requirements** | None in Stage A. NFR-033 (Stage A is an isolated demonstration) and NFR-032 (nothing is built for a later capability) bound it; workflow (ADR triggers: an infrastructure component; production and real-world actions) |
| **Review group** | 5 — before any external deployment. The first Group 5 record. Changes no accepted record |

## Context — the decision and the problem it solves

**Decision needed:** how cloud infrastructure will be created and changed once the product
leaves the founder's Mac.

Stage A has no cloud infrastructure, and this record adds none. But before an external
pilot something must run somewhere — an application host, a managed PostgreSQL, a
container registry, secrets, access rules. Created by hand in a web console, such things
drift: nobody can say exactly what exists, why, or how to rebuild it. *Infrastructure as
code* means describing them in files kept in Git, so that every change is reviewed like
code and can be repeated.

The owner has decided the tool now, ahead of the hosting decision, because it shapes the
roadmap and is part of the owner's cloud, platform and SRE learning objectives.

## Options considered

### Option A — Terraform (chosen)

A tool that reads declarative files, compares them with what exists (recorded in a
*state* file), shows a *plan* of what it would create, change or destroy, and applies it
on approval.

- **For:** the plan is a reviewable statement of what will change before anything does;
  works with every large cloud, so the tool decision does not force the hosting decision;
  the most widely used tool of its kind, with the most documentation.
- **Against:** the state file is a new thing to store, protect and recover; a second
  language to learn; overhead for a deployment of a handful of resources.

### Option B — the cloud's console or command line by hand (the simpler alternative)

- **For:** nothing to learn or keep; fastest for a first deployment.
- **Against:** no record, no review, no repeatable rebuild; mistakes are found in
  production.
- **Cost to migrate later:** existing resources can be imported into Terraform one by
  one — tedious, error-prone, and usually done after something has already gone wrong.

### Option C — a cloud's own tool, or a general-purpose-language tool

For example a single cloud's deployment manager, or a tool that describes infrastructure
in Python or TypeScript. Not chosen: the first ties the tool to the host before the host
is decided; the second adds a programming model where a declarative file is enough.

## Decision — recommendation and justification

**Terraform is the infrastructure-as-code tool for all cloud infrastructure.** What this
record fixes, and what it does not:

1. **Nothing changes in Stage A.** Local PostgreSQL stays on Docker Compose (ADR-0004);
   continuous integration stays on GitHub Actions (workflow). TASK-001 to TASK-004 need
   no Terraform and no cloud credential, and no check of theirs depends on either.
2. **The hosting platform is not decided here.** Google Cloud remains the owner's
   preferred candidate until the hosting record is accepted.
3. **Application schema migrations stay with dbmate** (ADR-0005). Terraform creates the
   database server; it never creates or alters a table.
4. **When cloud implementation is authorised**, configurations live under
   `infra/terraform/`. Tool and provider versions are pinned. Formatting and validation
   checks join GitHub Actions when Terraform files exist — not before.
5. **Secrets, state and saved plans never enter Git.** Each environment has its own
   state, with restricted access and a written recovery procedure.
6. **GitHub Actions reaches the cloud with short-lived credentials**, never a stored
   long-lived key.
7. **Plan, review, approve, apply, verify.** A plan is generated in a trusted workflow
   for the intended environment and reviewed, replacements and deletions above all.
   Applying it needs the owner's explicit approval of that plan. Afterwards the deployed
   service is verified and a follow-up plan must show no unexpected change.
8. **Every provisioning, every apply and every cost is a real-world action** under the
   workflow, authorised by the owner each time. Recurring costs are estimated before
   anything is provisioned.

*Justification.* Option B is cheaper today and is what the workflow's "keep it simple"
principle would choose for a first, tiny deployment. The owner accepts Terraform's
overhead for two stated reasons: a real pilot holds real orders, where an unreviewed
change is the costly kind; and operating infrastructure this way is a learning objective
of the project. Deciding the tool commits to no spending and builds nothing.

## Work this record sets up, before an external pilot

None of it is authorised by this record; each is its own approval.

1. Propose the smallest deployment that can support the approved pilot. If Google Cloud
   is selected, evaluate Cloud Run, Cloud SQL for PostgreSQL, Artifact Registry, IAM,
   Secret Manager and monitoring. Estimate recurring costs before provisioning.
2. Plan separate environment state, restricted access, recovery procedures and
   short-lived GitHub Actions credentials.
3. On authorisation, write the configurations under `infra/terraform/` and add the
   formatting and validation checks to GitHub Actions.
4. Deploy by rule 7 above.

## Estimated costs

None now. Terraform itself is free to run from a developer machine or a hosted runner.
The infrastructure it will describe has recurring costs that are not estimated here —
`ASSUMPTION`: they are estimated in the hosting record, before any provisioning. Learning
and set-up time is not estimated.

## Learning value

Declarative infrastructure, state and drift, plan review, least-privilege access for
automation, and short-lived credentials — the core of platform and SRE practice, on a
system small enough to read whole.

## Vendor lock-in and reversibility

The tool works across clouds, but configurations are written against one cloud's
resources: moving hosts means rewriting them. Leaving Terraform is possible — the
resources exist independently of it — at the cost of managing them some other way.
*Not verified here:* Terraform's current licence terms and how they compare with its
open-source fork; to be read when the tool is first installed, since installing it and
accepting its terms is the owner's own action.

## Consequences

- The Group 5 list in `docs/architecture.md` section 12 has one decided row. Hosting,
  staff sign-in, containerising the application and telemetry remain open.
- Deployment will need the application built as a container image if the host requires
  one — a separate Group 5 decision (the owner's direction on ADR-0004 stands: the whole
  application is not containerised without a requirement that justifies it).
- **The deployment workflow will be a separate GitHub Actions workflow file.** The CI
  workflow of TASK-001 is specified with read-only permissions and no secrets, and a
  test holds it to that. Cloud access needs wider permissions, so it must not be added
  to that file.
- `docs/security.md` already places a platform secret store, rotation and per-environment
  keys at its T2 tier; the cloud design must meet that tier before a pilot.

## Revisit when

The hosting record chooses a platform whose own tooling makes Terraform redundant; or the
pilot's infrastructure proves so small and static that the state file costs more care
than it saves.

## Background for the owner

A plain example. For a pilot at one restaurant, the infrastructure might be one
application service, one database and one secret. Terraform's file says "these three
exist, with these settings". Change the database's size in the file and run a plan: it
answers "1 to change, 0 to destroy". If it instead answers "1 to destroy, 1 to create" —
a *replacement* — the database holding the restaurant's orders would be deleted and
rebuilt empty. That line is what the review in rule 7 exists to catch, and why applying
needs approval of the specific plan and not of the change in general.

## Acceptance

Decided by the product owner on 2026-12-14: "Record my decision to use Terraform for
cloud infrastructure as code. Keep the existing Docker Compose setup for local PostgreSQL
and GitHub Actions for continuous integration. Google Cloud remains the preferred
candidate until the hosting decision is approved." The full message is in
`docs/discovery-notes.md` section 2.

| The owner's direction | Where it is in this record |
|---|---|
| "Keep TASK-001 through TASK-004 independently runnable without Terraform or cloud credentials" | Rule 1 |
| "Use dbmate for application schema migrations" | Rule 3 |
| "place Terraform configurations under `infra/terraform/`. Pin tool and provider versions. Add formatting and validation checks to GitHub Actions when Terraform files exist" | Rule 4 |
| "Keep secrets, state and saved plans out of Git"; "separate environment state, restricted access, recovery procedures" | Rule 5 |
| "short-lived GitHub Actions credentials" | Rule 6 |
| "Generate a plan in a trusted workflow … Require explicit approval before applying the reviewed plan. Verify the deployed service and confirm a follow-up plan shows no unexpected changes" | Rule 7 |
| "Leave application code, Terraform installation, workflow execution, cloud spending, provisioning and remote pushes for separate authorization" | Rule 8; "Work this record sets up" |
