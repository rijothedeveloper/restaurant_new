# ADR-0004: Primary database — PostgreSQL 18, run in a container by Docker Compose in Stage A

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-13 |
| **Proposed by** | software-architect (`database-architect` to confirm when `docs/data-model.md` is drafted) |
| **Decided by** | Product owner — accepted 2026-12-13 |
| **Requirements** | REQ-016, REQ-024, REQ-025, REQ-081, BR-032, BR-040, NFR-006, NFR-011, NFR-012, NFR-020, NFR-022, NFR-030, NFR-033; EVAL-030; workflow (definition of done, item 8; production and real-world actions); brief G-10, L-6 |
| **Review group** | 2 — the core stack. Depends on ADR-0002 |

**What changed in this revision, and why.** The first version proposed PostgreSQL 18 installed directly on the founder's Mac, with a container as an alternative. On 2026-12-13 the owner accepted PostgreSQL 18 as the database and asked for the record to be revised: "My preference is to run PostgreSQL through Docker Compose during Stage A, while keeping FastAPI and frontend development tooling running locally", on stated conditions, and "identify any remaining material disadvantages before marking it Accepted" (discovery-notes §2). So the container is now the proposal and the direct install is the simpler alternative. New in this version: the proposed arrangement, the list of remaining material disadvantages, and how NFR-033 is enforced and verified. The reasoning for PostgreSQL over the other databases is unchanged and shortened.

## Context — the decision and the problem it solves

**Decision needed:** which database holds the product's data — now settled by the owner: PostgreSQL 18 — and how that database is run during Stage A.

The data is the menu, carts, orders with their status history, conversations, and the records the integrity check and the evaluation need. The requirements are strict about it: a cart survives a restart (NFR-011); no confirmed order is lost or duplicated by an interruption (NFR-012); one confirmation creates exactly one order (REQ-025); an order is created only if it still equals what the diner was shown (REQ-024) and is then a fixed copy (BR-032); two views may change one cart at once (REQ-016); and at least fifty tests are written to break these rules (EVAL-030).

Stage A runs only on the founder's own equipment and must not be reachable by anyone else (NFR-033), at a load of thirty orders an hour (NFR-006). Test data is kept until the founder removes it (NFR-022). Nothing secret may be committed (workflow, definition of done, item 8).

The owner's five reasons for a container: "Reproducible development environments", "Database isolation and recreation", "Integration testing", "Future CI compatibility", "My platform and cloud engineering learning objectives". The owner's conditions: "explicitly binding the published database port to localhost, using a current Docker version and verifying network isolation"; "Do not expose PostgreSQL to the iPhone, local network or public internet"; "Use persistent storage for development data and a separate isolated testing database"; "Do not containerize the entire application unless a specific requirement justifies it".

## Options considered

### Which database — decided by the owner: PostgreSQL 18

*PostgreSQL* is an open-source relational database that runs as its own server program. Verified 2026-12-13: each major version is supported for five years; version 18 (current release 18.7) was first released on 2025-09-25 and is supported until November 2030; version 19.0 was released on 2026-11-19. The licence is "a liberal Open Source license, similar to the BSD or MIT licenses".

- **For:** transactions, constraints the database itself enforces, and row-level locks that let a confirmation and a simultaneous cart change take turns on one cart; exact number types for money. The same database is offered as a managed service by every large cloud, so integrity tests proven in Stage A stay valid when the product is hosted.
- **Against:** a server program to run and keep at a known version; heavier than a file.
- **The simpler alternative, SQLite** — a database in one file, with nothing to run. It would carry Stage A's load: "any site that gets fewer than 100K hits/day should work fine with SQLite". But it allows "only … one writer at any instant in time", so the concurrency tests would prove the rules under a whole-database lock, not under the row-level locking a hosted product would use; and SQLite's own checklist reads "Is the data separated from the application by a network? → choose client/server". **Cost to migrate later:** ESTIMATE 10–30 founder hours to convert schema and queries, plus re-proving every integrity test at the start of Stage C.
- **Others, not proposed:** MySQL or MariaDB (able; no advantage here); a hosted document database (relational rules left to the application, and hosted); a managed PostgreSQL service in Stage A (a paid account to hold fictional data).

PostgreSQL 18 and not 19: version 19.0 is less than a month old; 18 has had more than a year of maintenance releases, is supported until November 2030, and is the default on Google's managed PostgreSQL service, which does not yet list 19.

### How PostgreSQL runs in Stage A

#### Option A — In a container run by Docker Compose, the database only (proposed)

A *container* is a program packaged with everything it needs and run in isolation from the rest of the machine. An *image* is the packaged program, identified by a version tag. *Docker Compose* starts containers from a short file kept in the repository. On a Mac, containers do not run on macOS itself: "Docker Desktop runs the Docker Engine inside a lightweight Linux virtual machine". The application, the front-end tooling and dbmate stay on the Mac and connect to the database at `127.0.0.1`.

- **For:** the exact PostgreSQL build is named in the repository, so every environment gets the same one. A throw-away test server is one more entry in the same file. The development database can be destroyed and rebuilt from migrations without touching macOS. The same image can later serve a CI pipeline. It teaches the container skills the owner listed.
- **Against:** see "Remaining material disadvantages" below — chiefly that isolation now depends on one line of configuration, a vendor's terms must be accepted, and a virtual machine must be running.

**What it requires on a Mac** (verified 2026-12-13 unless marked):

| Product | Terms | Fits? |
|---|---|---|
| Docker Desktop | Free for small businesses — "fewer than 250 employees AND less than $10 million in annual revenue" — and for personal use, education and non-commercial open source. Installing means accepting Docker's Subscription Service Agreement: "Docker Desktop won't run if you do not agree to the terms". The install page states no requirement for a Docker account, and Docker's administrator documentation says "By default, users can access Docker Desktop without signing in to your organization" | Yes, on the free terms — proposed. **Accepting the agreement is the owner's action to take and authorise** (workflow: accepting terms). The owner confirms that the business is within the free limits. If the product turns out to require an account, creating one is also the owner's action |
| Colima | Open source, MIT licence; uses the open-source Docker command-line tools | A fallback with no vendor agreement. Not verified: how it publishes ports on a Mac — it would have to pass the checks below before use |
| Podman | Open source, Apache-2.0 | As Colima; its Compose support was not verified |
| OrbStack | Free for personal use only; freelance, business and commercial users "must purchase a license for each user" | No — no recommendation here may depend on a paid plan |

#### Option B — Installed directly on the Mac (the simpler alternative; this record's first proposal)

The operating system's package manager installs PostgreSQL 18; it runs as an ordinary background program.

- **For:** one fewer tool, no virtual machine, no vendor agreement. Isolation is the default: "The default value is localhost, which allows only local TCP/IP 'loopback' connections". A test database is a second database in the same server.
- **Against:** the version is set on the machine, not in the repository; recreating a clean server is manual; nothing carries over to a CI pipeline or to container skills.
- **Cost to move in either direction:** ESTIMATE under an hour of set-up — the application sees only a connection address — plus a dump and reload if development data is to be kept, and re-running the isolation checks.

#### Option C — The whole application in containers

- Not proposed. The owner's instruction is "Do not containerize the entire application unless a specific requirement justifies it", and no Stage A requirement does. It would also slow the edit-and-reload loop and put the application's own port behind the same publishing rule.

### Comparison

| | A — container, database only | B — installed directly | C — everything in containers |
|---|---|---|---|
| Development complexity | Low; one Compose file | Lowest | Higher: builds and file sharing for every code change |
| Operational complexity (one person) | Docker Desktop must be running; updates about weekly | One background program | As A, and more to rebuild |
| Order integrity (I-1…I-4) | The same PostgreSQL 18 | The same | The same |
| NFR-033 | Holds by one line of configuration, verified by checks | Holds by default | As A, for two ports |
| Cost to move away later | To B: under an hour (ESTIMATE) | To A: under an hour (ESTIMATE) | — |

## The proposed arrangement

The Compose file itself is the implementer's, written in the foundations task. What it must satisfy:

1. **Image.** The official `postgres` image, pinned to a full version tag — `18.7-trixie` today — and its digest recorded, so an upgrade is a deliberate change. It is published for Apple-silicon Macs (`arm64v8`).
2. **Port.** Published as `"127.0.0.1:5432:5432"`. Never the short form `"5432:5432"`: Docker's Compose reference says "If you do not specify a host IP (such as 127.0.0.1), Docker binds to all interfaces (0.0.0.0)". The macOS firewall is not relied on to catch a slip: it decides by application, and on a Mac every published port belongs to one application — Docker's documentation says "Host firewalls can permit or deny inbound connections by filtering on `com.docker.backend`" — so it cannot admit one port and refuse another. No `network_mode: host`. Connection settings say `127.0.0.1`, not `localhost`, so nothing depends on an IPv6 loopback mapping; none is published. **A second control:** Docker Desktop's own default is changed to loopback — its documentation says the all-interfaces default "can be modified to bind to `localhost` by default in Docker Desktop's network settings" — so that a slip to `"5432:5432"`, or an ad-hoc `docker run -p`, is harmless.
3. **Development data.** A named volume mounted at `/var/lib/postgresql` — the location for version 18 and above, which differs from earlier versions. A named volume, not a folder on the Mac: the image's documentation notes that with a folder "the user needs to make sure that the directory exists" and that permissions are right.
4. **Test database: a second server.** A second service from the same image, published as `"127.0.0.1:5433:5432"`, with throw-away storage and its own password. Compared with the simpler form — a second database inside the development server — it costs one more entry and one more port to check, and it means a test run cannot reach development data at all: different server, different port, different password. Two guards make a mix-up fail instead of destroying data: tests read their own setting and never the application's, and the test run refuses to start unless that setting points at port 5433.
5. **Password.** The image requires one. It lives in a local `.env` file that Git ignores; a committed example file holds only placeholders. Written as `${NAME:?…}`, Compose stops with an error if it is missing. The setting `trust`, which needs no password, is "not recommended" by the image's documentation and is not used. The application connects as the image's one built-in user, a superuser. That is accepted in Stage A — one founder, fictional data, loopback only; a separate role with fewer rights is decided with hosting (Group 5).
6. **Schema dump.** PostgreSQL's client programs are not on the Mac. dbmate runs on the Mac with its automatic dump switched off (`--no-dump-schema`), and the schema file is written by an explicit step that runs the database container's own `pg_dump`. The client then always matches the server — "pg_dump cannot dump from PostgreSQL servers newer than its own major version" — and a failure is an error, never the silent skip ADR-0005 warns of. Alternatives: Homebrew's `libpq` on the Mac (version 19.0 today, so the dump would be written by a newer major version than the server), or dbmate's own container image (it bundles a PostgreSQL client whose version was not verified).
7. **Initialisation.** The schema comes only from migrations, applied by dbmate. The image's start-up scripts are not used for schema: they "are only run if you start the container with a data directory that is empty", and would be a second place where the schema lives.
8. **Docker version.** Docker Engine 28.0.0 or newer, checked and recorded in the foundations task. Docker's documentation: "In releases older than 28.0.0, hosts within the same L2 segment (for example, hosts connected to the same network switch) can reach ports published to localhost." Docker Desktop 4.101.0 (2026-11-30) carries Engine v29.10.1.

Illustrative only — a sketch of items 1 to 5, not the file:

```yaml
services:
  db:
    image: postgres:18.7-trixie
    ports: ["127.0.0.1:5432:5432"]          # loopback only
    environment:
      POSTGRES_PASSWORD: ${DEV_DB_PASSWORD:?set it in .env}
    volumes: ["dev-data:/var/lib/postgresql"]   # the location for 18 and above
  db-test:
    image: postgres:18.7-trixie
    ports: ["127.0.0.1:5433:5432"]          # loopback only
    environment:
      POSTGRES_PASSWORD: ${TEST_DB_PASSWORD:?set it in .env}
    tmpfs: ["/var/lib/postgresql"]          # thrown away with the container
volumes:
  dev-data:
```

## Remaining material disadvantages

These remain after every condition above is met.

1. **Isolation rests on one line of configuration.** Under a direct install the database is unreachable from the network by default; here it is unreachable only while each `ports` entry names `127.0.0.1`. *Consequence of a slip:* the database is open to the local network or the phone's hotspot, against NFR-033; the macOS firewall, which decides by application, must not be relied on to stop it. *Mitigation:* an automated check fails the build on any port not bound to loopback; Docker Desktop's default set to loopback; the listening checks below. Accepted as a cost.
2. **A vendor's terms must be accepted, and can change.** Docker Desktop is free only inside the limits quoted above. *Consequence:* an action only the owner can take; a later change of terms could force a move. *Mitigation:* Colima or the direct install, each under an hour away.
3. **A virtual machine must be running.** Docker Desktop does not start at sign-in by default, and the memory limit of its virtual machine "Defaults to 50% of your host's memory". Its three latest releases are dated 2026-11-23, 2026-11-30 and 2026-12-07. *Consequence:* one more thing to start before work, memory given up, frequent update prompts. *Mitigation:* lower the memory limit; update deliberately and re-run the checks. Accepted as a cost.
4. **One command destroys the development data.** The `-v` option of `docker compose down` is documented as: "Remove named volumes declared in the "volumes" section of the Compose file and anonymous volumes attached to containers". After milestone A3 that data includes conversations and evaluation records the founder is meant to keep (NFR-022). *Mitigation:* the project's own commands never pass `-v`; the product's reset (NFR-022.1) is a founder command that empties data through the ordering engine and never removes the volume; a dump is taken before a Docker or PostgreSQL upgrade. Not verified: what resetting or uninstalling Docker Desktop does to volumes — assume it destroys them.
5. **The version 18 image moved its data directory.** A volume mounted at the pre-18 path would leave the data outside the named volume — an inference from the image's documentation, which says the volume location "was changed in 18 and above" and that mounts should use the new one. *Consequence:* development data silently lost when the container is recreated. *Mitigation:* the mount in item 3, and a persistence test in the foundations task — write a row, remove and recreate the container, read the row back.
6. **The schema dump needs an arrangement of its own.** With a direct install, `pg_dump` arrives with the server at the same version. Here it is not on the Mac, and dbmate left to its default would skip the dump without an error (ADR-0005). *Consequence:* one more project command to get right. *Mitigation:* item 6 of the arrangement, and a migration check that fails when no dump is produced.
7. **More to verify, repeatedly.** Two published ports where a direct install has none, and a Docker Engine version to keep at 28.0.0 or newer. *Consequence:* the checks below are re-run after each Docker Desktop update and each time the phone-check mode is used — minutes each time. Accepted as a cost.
8. **Two of the five benefits are deferred.** "Future CI compatibility" is realised only when a remote repository and a pipeline are authorised; "Reproducible development environments" matters little while there is one machine. The benefits that are real in Stage A are the disposable test server, clean recreation, and the learning.

## NFR-033 — how isolation is enforced and verified

| Control | Kind | Check, and the expected result |
|---|---|---|
| Every `ports` entry names `127.0.0.1`; no host networking | Enforced by configuration | Automated, in the lint check on every run: fails if any published port lacks a loopback address or `network_mode: host` appears |
| Only loopback is listening | Verified by a check | On the Mac, list what is listening on ports 5432 and 5433 (for example `lsof -nP -iTCP:5432 -sTCP:LISTEN`): every line shows `127.0.0.1`; none shows `*` or another address |
| Not reachable at the Mac's other addresses | Verified by a check | From the Mac, try to connect to 5432 and 5433 at each of its non-loopback addresses (for example `nc -vz <address> 5432`): every attempt is refused |
| Docker Desktop's default binding is loopback | Enforced by configuration (a setting on the Mac, outside the repository) | Publish a throw-away container with no address given, list its listener, remove it: the listener shows `127.0.0.1` only |
| Docker Engine is 28.0.0 or newer | Verified by a check | `docker version` shows the engine version; recorded |

The two Mac-side checks — what is listening, and the refused connections — are the evidence. Nothing is tested from the iPhone: Safari fails to open a PostgreSQL port whether it is closed or open, so that would show nothing. The first check runs with every quality-check run. The others are run in the foundations task and recorded in its implementation notes, then again after each Docker Desktop update and each time the phone-check mode is switched on, recorded with that procedure's results (architecture.md section 8.3). The exact commands are fixed in the foundations task.

**Assumed, not verified:** that between checks Docker Desktop forwards ports as its documentation describes; that programs run by the founder on the Mac itself are trusted — any local program can reach a loopback port, as with a direct install; and that the 28.0.0 fix, described for Linux hosts, is the right floor for Docker Desktop on a Mac, where the host port is opened by "Docker Desktop's backend process".

## Decision — recommendation and justification

We propose **PostgreSQL 18** — accepted by the owner as the database — **run in a container by Docker Compose, the database only (Option A)**, under the eight conditions of "The proposed arrangement" and the checks above, with Docker Desktop on its free terms as the container runtime once the owner has accepted Docker's agreement. The application, the front-end tooling and dbmate run on the Mac.

Said plainly: for the database alone, A and B are both sound. On simplicity B is ahead — it needs no virtual machine, no agreement and no isolation checks. A is ahead on a pinned build, a disposable test server and what it teaches. The first version of this record treated a container runtime as a component that no requirement needs. On reflection it is a development tool: the product still has one application and one database. The two are therefore independently reasonable, and under the brief's rule L-6 the owner's direction and learning objectives fairly decide between them. They are what tips it.

L-6 adds: "The complexity rule in the approved workflow still applies." That rule asks that every additional moving part be forced by an approved requirement. No requirement forces a container. What the rule counts — the product's deployable applications and datastores — is unchanged at one application and one database; the container runtime and the test server are development tools. If the owner reads the rule more strictly than that, Option B is what it points to.

## Estimated costs

- **Stage A:** $0, provided the business is within Docker Desktop's free terms quoted above — for the owner to confirm; no paid plan is needed or proposed. PostgreSQL and its image are open source. Founder time, ESTIMATE: 3–6 hours to install, learn the handful of commands and run the isolation checks, against 1–2 hours for Option B; then minutes for each repeat of the checks.
- **Indicative, later:** a managed instance is the usual way to run PostgreSQL for real customers. The only figure verified is the statement on Firebase's SQL Connect pricing page that "Cloud SQL pricing starts as low as $9.37 / month", which does not say what configuration it covers; Google Cloud's own Cloud SQL price table could not be read. ESTIMATE: $10–$40 a month for one small instance with backups, inside the brief's $150–$300 monthly planning budget — to be replaced by published prices in the hosting decision (Group 5).

## Learning value

Database engineering — transactions, constraints, locking — and, with Option A, the working vocabulary of containers: images, volumes, published ports and Compose. **Learning value and the owner's preference did influence this recommendation** (L-5, L-6): they decide between A and B, which are each reasonable without them. The simpler alternative is set out beside it above.

## Vendor lock-in and reversibility

PostgreSQL is open source and offered by many suppliers; moving between hosts is a copy of the data. With native SQL (ADR-0005) there is *dialect* lock-in, accepted deliberately. The container adds a dependence on Docker's terms for Docker Desktop, but not on Docker's technology: the image and the Compose file work with other runtimes, and Option B is under an hour away.

## Consequences

- **Gains:** invariants stated in the database itself; one engine from the first test to production; the database's exact build in the repository; a test server that cannot touch development data.
- **Costs:** the eight disadvantages above.
- **Future voice and messaging channels:** more interfaces mean more simultaneous writers to the same carts and orders, which is where row-level locking earns its keep. How the database is run does not affect them. Nothing is added for them now (NFR-032).
- **Follow-up:** the owner accepts Docker's agreement and installs Docker Desktop, or directs otherwise; the foundations task writes the Compose file, the checks and the persistence test; `database-architect` writes `docs/data-model.md` for PostgreSQL 18.

## Revisit when

- Docker's terms change, or the business passes the free limits: move to Colima or to Option B.
- A continuous-integration pipeline is authorised: reuse the same image there.
- PostgreSQL 19 has had two or more maintenance releases and the chosen host offers it: plan the upgrade.
- The product is first deployed externally: a managed instance, backups and a restore target are decided then (Group 5). Whether the application itself is packaged in a container is decided there too.

## Background for the owner

**What problem it solves.** Two problems. PostgreSQL keeps the product's facts consistent when things happen at once or stop half-way: a diner presses Confirm five times in two seconds and exactly one order for RO-1 must exist (REQ-025.1). The container answers a different question — "which PostgreSQL, set up how?" — by writing the answer in the repository, not in the memory of one Mac.

**How it works.** A *transaction* saves a group of changes entirely or not at all; a *constraint* is a rule the database refuses to break; a *row lock* makes two requests for the same cart wait their turn. Around that, the container: an *image* is the packaged server; a *volume* is where its data outlives the container; a *published port* is the one door from the Mac into it.

```
the Mac                                              Linux virtual machine (Docker Desktop)
  application, dbmate ──▶ 127.0.0.1:5432 ══forwarded══▶ container "db"      ──▶ volume dev-data (kept)
  tests               ──▶ 127.0.0.1:5433 ══forwarded══▶ container "db-test" ──▶ memory (thrown away)

  iPhone, other devices ──✕ nothing listens on the Mac's network addresses
```

The door is the delicate part. Written `"5432:5432"`, it opens on every network address the Mac has — a phone on the same hotspot could connect to the database. Written `"127.0.0.1:5432:5432"`, it opens only to programs on the Mac itself.

**Why it is appropriate here.** The product's hardest promises are the ones a relational database exists to keep. And the tests that try to break them — two confirmations for RO-1 at the same instant — run against a server that is created empty for the purpose and can never be the one holding last week's evaluation orders.

**What would happen without it.** Without PostgreSQL's guarantees, a crash at the wrong instant could leave an order created and its cart still open, and the next press would create a second. Without the container (Option B), nothing breaks: the version lives on the machine, and the test database shares a server with development data.

**When we would outgrow the simpler solution.** SQLite stops being simpler at the first external deployment, when the database lives on another machine. The direct install stops being simpler when a second environment — a pipeline, a second machine — must have exactly the same database.

**Sources** (all read 2026-12-13).
PostgreSQL: versioning — <https://www.postgresql.org/support/versioning/>; licence — <https://www.postgresql.org/about/licence/>; default `listen_addresses` — <https://www.postgresql.org/docs/18/runtime-config-connection.html>; `pg_dump` version rule — <https://www.postgresql.org/docs/18/app-pgdump.html>. SQLite, "Appropriate Uses" — <https://www.sqlite.org/whentouse.html>.
Docker: port publishing, default addresses and the 28.0.0 warning — <https://docs.docker.com/engine/network/port-publishing/>; Engine 28.0.0 release notes (2025-02-19) — <https://docs.docker.com/engine/release-notes/28/>; Compose `ports` — <https://docs.docker.com/reference/compose-file/workload-spec/>; Compose `.env` and `${VAR:?}` — <https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/>; `docker compose down` — <https://docs.docker.com/reference/cli/docker/compose/down/>; Docker Desktop networking — <https://docs.docker.com/desktop/features/networking/>; settings — <https://docs.docker.com/desktop/settings-and-maintenance/settings/>; release notes — <https://docs.docker.com/desktop/release-notes/>; Mac install and agreement — <https://docs.docker.com/desktop/setup/install/mac-install/>; licence — <https://docs.docker.com/subscription/desktop-license/>; sign-in not required by default — <https://docs.docker.com/security/for-admins/enforce-sign-in/>.
Official `postgres` image: documentation — <https://raw.githubusercontent.com/docker-library/docs/master/postgres/content.md>; tags — <https://raw.githubusercontent.com/docker-library/official-images/master/library/postgres>.
Other runtimes: Colima — <https://github.com/abiosoft/colima>; Podman — <https://github.com/containers/podman>; OrbStack licensing — <https://docs.orbstack.dev/licensing>.
dbmate — <https://github.com/amacneil/dbmate>; Homebrew `libpq` — <https://formulae.brew.sh/api/formula/libpq.json>. Cloud SQL supported versions — <https://docs.cloud.google.com/sql/docs/postgres/db-versions>; starting price as quoted on Firebase's SQL Connect pricing page — <https://firebase.google.com/docs/sql-connect/pricing>.

**Not verified:** the name and place of the Docker Desktop setting that makes loopback the default (its documentation says only "network settings"); whether Docker Desktop asks for a sign-in on first run that cannot be skipped; what resetting or uninstalling Docker Desktop does to volumes; whether the pre-28.0.0 issue ever applied to Docker Desktop on a Mac; how Colima and Podman publish ports on a Mac; the Engine version inside Docker Desktop 4.102.0 (2026-12-07), which its release notes do not list; the Compose `tmpfs` attribute as written in the sketch (not found on the two Compose reference pages read), so the mechanism for throw-away storage is fixed in the foundations task; the commands in the checks table, which are examples; the PostgreSQL client version in dbmate's container image; Google Cloud's own price table.

## Acceptance

Accepted by the product owner on 2026-12-13. The text above is unchanged from what was accepted and is now fixed; "We propose" reads as "We will". The owner's words, recorded in full in `docs/discovery-notes.md`, section 2, "Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)":

> ADR-0004:
> Accept PostgreSQL 18 with Docker Compose as proposed.
> Verify database identity and credentials in addition to the port before allowing destructive test operations.
> Docker installation and acceptance of its terms remain separate actions.

| Owner's direction | Where it will be met |
|---|---|
| "Verify database identity and credentials in addition to the port before allowing destructive test operations" | Strengthens item 4 of the arrangement: before any test operation that empties or drops data, the test run checks the port **and** that it is connected with the test server's own credentials to a database that identifies itself as the test database; otherwise it refuses. Specified in `docs/data-model.md` and the foundations task |
| "Docker installation and acceptance of its terms remain separate actions" | Nothing in this record authorises either (architecture AS-8; workflow, production and real-world actions). They are the owner's own actions |

The owner also accepted the main session's remaining interpretations as stated (open-questions Q-024 and Q-025).
