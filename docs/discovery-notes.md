# Discovery notes

Working record of product discovery. **Not authoritative** — nothing here is a
requirement. It is the input from which `docs/product-brief.md` will be written, and the
evidence of what the product owner actually said as opposed to what was inferred.

- Sections 1 and 2 are the product owner's own words and answers. Only the main session
  adds to them, and never rewrites them.
- Sections 3 onward are the `product-manager`'s research and analysis.

Every statement in this project's discovery is one of five kinds, and is labelled. The
owner asked for this distinction on 2026-12-12.

| Label | Meaning |
|---|---|
| **OWNER-CONFIRMED** (written CONFIRMED below) | The product owner stated it as a decision or a fact about their situation. |
| **MARKET RESEARCH** | Found in published material and cited. It says what vendors charge and claim and what the market looks like. It is not proof that this product's customers want anything. In sections 3–9 it carries a [FETCHED] or [SNIPPET] tag showing how well it was checked. |
| **CUSTOMER-VALIDATED** | Evidence from a real restaurant or its customers: an interview, observed data such as call logs, a signed commitment, a payment. |
| **ASSUMPTION** | Believed or proposed, but not validated by any of the above. Reasoning tagged [INFERENCE] is an assumption until tested. |
| **RECOMMENDATION** | Claude's advice. Becomes a decision only if the owner adopts it. |

**As of 2026-12-12 nothing in this file is CUSTOMER-VALIDATED.** Every claim about what
restaurants need or will pay for is market research or assumption.

## 1. Owner's initial business context (verbatim, 2026-12-12)

The owner supplied this as "initial product inputs subject to discovery and validation",
adding: "Do not assume every proposed capability must be included in the MVP."

> **COMPANY**
> Logic Shades Inc.
>
> **PRODUCT VISION**
> An AI-powered restaurant ordering SaaS platform that enables restaurants to receive
> and manage pickup orders through multiple communication channels using a centralized
> ordering system.
>
> **TARGET CUSTOMERS**
> Independent restaurants and small restaurant chains in the United States.
>
> **PROPOSED ORDERING CHANNELS**
> - Restaurant website with shopping cart
> - Website conversational AI chatbot
> - SMS conversational ordering
> - WhatsApp conversational ordering
> - Live AI voice phone ordering
> - Missed-call SMS follow-up
>
> **PROPOSED CAPABILITIES**
> - Natural human-like conversations
> - Menu browsing and customization
> - Menu availability management
> - Shopping cart management
> - Order confirmation
> - Pickup scheduling
> - Restaurant order management dashboard
> - Optional online payment at checkout
> - Pay at pickup
> - Order status notifications
> - Human staff intervention
> - Restaurant-configurable settings
>
> **CURRENT EXCLUSIONS**
> - Food delivery
> - QR code ordering
> - Dine-in table management
>
> **BUSINESS OBJECTIVES**
> - Reduce missed orders.
> - Reduce restaurant staff workload.
> - Increase direct customer orders.
> - Reduce dependency on third-party marketplaces.
> - Generate recurring subscription revenue.
> - Build a commercially viable SaaS business.
>
> **INITIAL CONSTRAINTS**
> - Solo developer.
> - Single restaurant and location for initial MVP.
> - Future multi-tenant SaaS capability.
> - Minimize operating and infrastructure costs.
> - Avoid unnecessary architectural complexity.
>
> **PERSONAL LEARNING OBJECTIVES**
> - AI engineering
> - Backend engineering
> - Cloud engineering
> - Platform engineering
> - Site reliability engineering

### How these inputs are classified

| Input | Classification | Why |
|---|---|---|
| Company: Logic Shades Inc. | CONFIRMED | Stated as fact. |
| Customers: independent restaurants and small chains in the United States | CONFIRMED as the intended market; which segment within it is open | Stated as the target; "restaurant" covers very different businesses. |
| Pickup orders only; no delivery, QR ordering, or dine-in table management | CONFIRMED for now | Stated as "current exclusions". |
| Solo developer | CONFIRMED | Stated constraint. |
| Single restaurant and location for the initial MVP | CONFIRMED | Stated constraint. |
| Multi-tenant SaaS later | CONFIRMED as an intention; timing and form open | Stated as "future". |
| Minimise operating cost; avoid unnecessary complexity | CONFIRMED | Stated constraints. |
| The six ordering channels | ASSUMPTION | The owner called them "proposed" and said not to assume all are in the MVP. |
| The twelve capabilities | ASSUMPTION | Same. |
| The business objectives | CONFIRMED as goals; that this product achieves them is an ASSUMPTION | No evidence yet that the problems exist at a size customers will pay to fix. |
| Personal learning objectives | CONFIRMED | Stated. They may pull against "smallest commercially valuable MVP"; to be discussed. |

### Owner's guidance for discovery (2026-12-12)

The owner accepted sections 1 and its classification table as an accurate working record
of their initial inputs, and gave this direction. OWNER-CONFIRMED.

- Preserve the complete long-term product vision while identifying the smallest
  commercially valuable MVP. Narrowing the MVP does not delete the vision; later
  channels and capabilities are recorded as future expansion.
- Investigate: ideal customer profile; restaurant operational pain points; existing
  restaurant ordering solutions; competitive differentiation; customer willingness to
  pay; subscription pricing models; customer acquisition strategy; restaurant onboarding
  experience; POS integration requirements; AI reliability and human intervention;
  operating costs and unit economics; commercial viability; MVP scope and future
  expansion.
- Challenge assumptions honestly.
- Do not recommend features simply because they are technically interesting.
- The personal learning objectives are **not** mandatory commercial product
  requirements. They are to be considered later, when choosing between commercially
  reasonable engineering alternatives.
- At most five related questions at a time. Answers are recorded in the interview log.
- The product brief is not finalised until sufficient discovery has been completed.

**Revised by the owner in the Round 2 response (2026-12-12).** Where these differ from
the points above, these apply.

- The project has two objectives: a commercially viable SaaS business, and the owner's
  practical expertise in AI engineering, agentic AI, software architecture, cloud
  infrastructure, platform engineering and SRE. A working prototype has educational
  value before commercial validation is complete.
- Commercial discovery and technical development run as two parallel workstreams.
  Reusable prototype development does not wait for completed customer validation.
  Commercial discovery governs production investment and launch decisions.
- "Educational and technical learning value" is one of the twelve criteria for comparing
  product strategies.
- The $12,000 monthly revenue target is removed from all discovery criteria, financial
  projections, and product decisions.
- The research must cover the whole multichannel vision, not mainly missed-call
  recovery. The platform's viability must not depend on unsolicited missed-call texting.
- The MVP is not finalised until strategies A–F have been evaluated.

## 2. Interview log

Questions put to the owner and their answers, in order. Answers are recorded as given.

### Round 1 — the first customer and the core problem (asked 2026-12-12)

Questions asked:

1. Is there a specific restaurant committed to being the first customer? What is your
   relationship with them, and what do they use today for their point-of-sale system,
   online ordering, and phone?
2. How do that restaurant's pickup orders arrive today, roughly split between phone,
   walk-in, their own website, and marketplaces? What evidence is there of missed
   orders, such as a count of unanswered calls?
3. Which single problem hurts them most: missed calls during a rush, staff time on the
   phone, marketplace commissions, or having no online ordering? If only one channel
   could ship first, which would it be, and why?
4. How do you see a pickup-only product reducing marketplace dependency when delivery is
   excluded? Is that an objective for the MVP, or for later?
5. How many hours a week can you give this, what monthly budget do you have for running
   costs, when do you want the first live order, and what does success in six months
   look like?

#### Owner's response (submitted 2026-12-12, recorded as given)

The response arrived with a covering note saying that the budget, timeline, and business
targets in answer 5 were suggested on the owner's behalf and are provisional because the
owner has not confirmed them. The covering note also challenged the preliminary
recommendation: "Missed-call recovery is a good entry point, but a missed-call text-back
service alone may be too limited to build a sustainable restaurant software business. I
would use it to validate demand while keeping conversational ordering as the longer-term
product."

**1. First customer and ideal customer profile**

I do not currently have a confirmed pilot restaurant.

Kovalam in Tracy, California, is one restaurant I have previously examined as an
example. Its website ordering button redirected customers to DoorDash Marketplace when I
checked it. I have no confirmed information about its POS, telephone system or
willingness to participate.

My proposed initial customer profile is:

- Independent, owner-operated restaurants.
- One to three locations.
- Significant takeout and pickup business.
- Regular telephone orders.
- Limited staff during peak hours.
- Existing dependence on third-party ordering platforms.
- No satisfactory automated ordering solution.

Initially, I would investigate Indian, Chinese, Thai, Mediterranean and pizza
restaurants in Tracy, Mountain House, Manteca and nearby cities.

Treat this customer profile as an **assumption requiring validation**.

**2. Current ordering channels and evidence of missed orders**

I do not have verified customer data regarding order distribution or missed calls.

Do not assume that unanswered calls automatically represent lost orders.

During customer discovery, investigate:

- Daily pickup order volume by channel.
- Incoming and unanswered calls during peak hours.
- Average telephone order duration.
- Average pickup order value.
- Percentage of callers who call back.
- Staff time spent answering repetitive questions.
- Existing ordering software and associated costs.
- Whether missed callers subsequently order through another channel.

Where possible, obtain actual call logs and anonymized order history covering at least
two weeks.

**3. Most important problem and first channel**

My primary working hypothesis is that restaurants lose potential revenue and staff
productivity because they cannot efficiently handle incoming orders during busy periods.

My proposed priority is:

| Priority | Customer problem |
|---|---|
| 1 | Missed orders during peak hours |
| 2 | Staff interruptions from telephone orders |
| 3 | Order-taking errors and communication difficulties |
| 4 | Dependence on third-party ordering platforms |
| 5 | Lack of direct online ordering |

If only one channel could launch first, I would investigate **missed-call recovery
through SMS with direct pickup ordering**.

However, I want to evaluate three possible implementations before making a final
decision.

| Option | Customer experience |
|---|---|
| A | Missed call → SMS → existing restaurant ordering page |
| B | Missed call → SMS → our website cart and checkout |
| C | Missed call → natural conversational SMS ordering with optional cart link |

Option A provides the simplest demand-validation experiment. Option C is closer to my
long-term product vision.

Investigate the commercial viability, technical complexity, operating costs and
differentiation of all three.

Automated outbound messaging remains subject to resolving the consent and compliance
questions identified during research.

**4. Marketplace dependency and pickup-only strategy**

Reducing marketplace dependency is a secondary objective for the MVP.

The primary objectives are to:

- Recover otherwise lost pickup orders.
- Reduce restaurant staff workload.
- Make direct ordering more convenient.
- Increase repeat direct orders.
- Establish a measurable financial benefit for restaurants.

I recognize that pickup-only ordering cannot replace marketplace delivery or customer
acquisition services.

The long-term product vision remains a unified ordering platform supporting the
following channels.

| Channel | Proposed scope |
|---|---|
| Website cart and checkout | Core ordering capability |
| Missed-call SMS recovery | Initial validation |
| Conversational SMS ordering | Early expansion |
| Website AI chat | Future expansion |
| WhatsApp ordering | Future expansion |
| AI voice ordering | Future expansion, subject to economics |

Customers should be able to pay online when enabled by the restaurant or pay at pickup.

Food delivery and dine-in QR ordering remain outside the current scope.

**5. Development resources, budget and success criteria**

Use the following as **provisional planning assumptions until I confirm them**.

| Resource | Proposed target |
|---|---|
| Development team | Solo founder with AI coding assistance |
| Weekly development time | 15–20 hours |
| Initial monthly infrastructure and API budget | $150–$300 |
| First working prototype | 4–6 weeks |
| First live pilot order | 8–12 weeks |
| Initial pilot restaurants | 1–3 |
| Six-month paying customers | 5–10 |
| Target monthly subscription | $99–$249 per location, subject to validation |
| Six-month monthly recurring revenue | $500–$2,000 |

My longer-term business objective is to build a scalable subscription business
generating at least $12,000 in monthly recurring revenue.

Six-month success should also require evidence that:

- Restaurants are willing to pay after the pilot.
- The product generates measurable incremental value.
- Orders reliably reach restaurant staff.
- Restaurants can operate the system without continuous founder assistance.
- Revenue exceeds variable operating and support costs.
- Customer acquisition and onboarding are repeatable.

**Closing position.** Build the first experiment around recovered orders, but keep the
architecture open to conversational ordering. The most important validation is whether
restaurant owners will pay for measurable additional profit. A technically successful AI
ordering demonstration alone will not establish that.

#### How the Round 1 answers are classified

| Statement | Classification |
|---|---|
| There is no confirmed pilot restaurant | OWNER-CONFIRMED |
| Kovalam (Tracy, CA) was examined as an example; its order button led to DoorDash Marketplace when checked; nothing is known of its POS, phone system, or willingness | OWNER-CONFIRMED as an observation. Not a customer, not validated. |
| The initial customer profile, cuisines, and cities | ASSUMPTION — the owner said so |
| There is no verified data on order mix or missed calls; an unanswered call is not assumed to be a lost order | OWNER-CONFIRMED |
| The ranking of customer problems, with missed orders at peak hours first | ASSUMPTION — the owner's working hypothesis |
| First channel to investigate: missed-call recovery by SMS into a pickup order, with options A, B, and C still to be evaluated | OWNER-CONFIRMED as the direction of investigation. Not a scope decision. |
| No automated outbound message until the consent and compliance questions are resolved | OWNER-CONFIRMED |
| Marketplace dependency is a secondary objective for the MVP; the five primary objectives | OWNER-CONFIRMED |
| Pickup-only cannot replace marketplace delivery or customer acquisition | OWNER-CONFIRMED |
| Long-term vision: a unified ordering platform across six channels, staged as in the table | OWNER-CONFIRMED as the vision; the staging is a proposal |
| Pay online when the restaurant enables it, or pay at pickup | OWNER-CONFIRMED as intended; when it is built is open |
| Delivery and dine-in QR ordering remain out of scope | OWNER-CONFIRMED |
| Hours, budget, timeline, pilot count, customer count, price range, six-month revenue | ASSUMPTION — provisional until the owner confirms them |
| Long-term objective of at least $12,000 monthly recurring revenue | OWNER-CONFIRMED as an objective; whether it is reachable is open |
| The six kinds of evidence six-month success should require | OWNER-CONFIRMED as criteria |
| Text-back alone is too limited to be the business; it validates demand, and conversational ordering is the longer-term product | OWNER-CONFIRMED position |

#### Owner's instructions for research round 2 (2026-12-12)

Before finalizing the product brief or MVP, investigate the following:

1. Which restaurant segment has the strongest combination of telephone order volume,
   missed-call problems and willingness to pay?
2. Can we successfully onboard restaurants without direct POS integration?
3. Can existing restaurant ordering pages be used to validate missed-call recovery
   before building our own checkout system?
4. How can we distinguish genuinely recovered orders from customers who would have
   ordered anyway?
5. Would restaurants pay more for conversational SMS ordering than basic text-back
   automation?
6. What prevents a restaurant from purchasing a cheaper existing solution?
7. What is the most practical method of acquiring the first ten paying restaurants?
8. Can this business realistically reach $12,000 MRR with a solo founder?
9. What findings would justify abandoning or materially changing this product?

Do not finalize the MVP yet. Challenge the business assumptions and recommend the
smallest commercial experiment that can establish willingness to pay before committing
to substantial development.

### Round 2 — the owner's commitment to the commercial test (asked 2026-12-12)

Questions asked:

1. Do you confirm the provisional figures, or change any: 15–20 hours a week, $150–$300
   a month in running costs, 8–12 weeks to a first live order, and 5–10 paying customers
   in six months?
2. How many restaurant owners could you speak with in person in the next two to four
   weeks in Tracy, Mountain House and Manteca? Do you have any warm introductions,
   including at Kovalam?
3. Would you run a pilot by hand for one or two restaurants before building anything,
   and are you willing to set up early customers yourself and be reachable during Friday
   and Saturday dinner service?
4. Will you pay for a lawyer's opinion on texting an unanswered caller before any
   automated text is sent, and is that inside or outside the $150–$300 monthly budget?
5. Is this business meant to replace your income or supplement it, and by when do you
   want to reach $12,000 a month?

Two further questions had been held for Round 3 and were answered in the same response:
whether the owner would ask a restaurant for money before a product exists, and what
they would do if prior consent is required for missed-call texting.

#### Owner's response (submitted 2026-12-12, recorded as given)

Titled "Round 2 — Owner responses and revised strategic direction".

**1. Time commitment, budget and timeline**

Retain the following as flexible planning assumptions.

| Resource | Target |
|---|---|
| Weekly availability | 15–20 hours |
| Monthly operating budget | $150–$300 |
| First working prototype | 4–6 weeks |
| First live order | 8–12 weeks |
| Paying customers within six months | 5–10 |

Customer discovery and software development can proceed in parallel.

This project has two objectives:

- Develop a commercially viable SaaS business.
- Develop practical expertise in AI engineering, agentic AI, software architecture,
  cloud infrastructure, platform engineering and SRE.

Consequently, building a working prototype has educational value even before commercial
validation is complete.

**2. Restaurant interviews**

I have no confirmed warm introductions or committed pilot restaurants.

Prepare the interview guide and customer qualification criteria. Keep the recommended
12–15 interviews as a research target, without making their completion a prerequisite
for prototype development.

I will handle customer outreach separately.

**3. Manual pilot and customer onboarding**

I am open to personally onboarding early customers and running a founder-led pilot.

However, I prefer developing a functional software prototype that I can demonstrate to
restaurant owners.

A demonstration may help owners understand conversational AI ordering and provide more
meaningful feedback about whether they would adopt it.

My availability for weekend production support remains unconfirmed.

**4. Legal consultation**

I will address legal consultation later.

For now:

- Document outstanding compliance and legal questions.
- Continue development using simulated calls and controlled test environments.
- Design consent management and opt-out capabilities.
- Keep legal consultation costs outside the provisional infrastructure budget for
  planning purposes.
- Do not activate automated outbound customer messaging until the consent question is
  resolved.

Legal consultation should not block unrelated development activities.

**5. Revenue objectives**

Remove the $12,000 monthly revenue target from all current discovery criteria, financial
projections and product decisions.

I do not currently have a fixed income replacement deadline.

Focus instead on:

- Customer demand.
- Willingness to pay.
- Sustainable unit economics.
- Customer retention.
- Competitive differentiation.
- Operational scalability.
- Long-term commercial potential.

**Round 3 — Preliminary responses**

**6. Would I ask restaurants for money before a product exists?**

My preference is to demonstrate a working prototype before requesting payment.

I am open to a limited free pilot or discounted paid pilot with clearly defined success
criteria, followed by a regular paid subscription.

During discovery, investigate willingness to pay, existing software expenditure and
willingness to participate in a pilot.

**7. What if prior consent is required for missed-call texting?**

If automated missed-call texting requires prior consent, investigate alternative
customer-initiated workflows, subject to compliance review.

- Customers initiating an SMS conversation.
- Customers initiating WhatsApp ordering.
- Website conversational ordering.
- Voice ordering with an explicit SMS opt-in.
- Telephone menus offering customers the option to request an ordering link.
- Website cart and checkout.

The commercial viability of the entire platform should not depend on unsolicited
missed-call texting.

**Important strategic correction**

I believe the current research has become disproportionately focused on missed-call
recovery.

The original product vision is an AI-powered multichannel restaurant ordering platform
that allows customers to order naturally through their preferred channel.

Missed-call recovery is one possible acquisition and conversion feature within that
platform.

The broader product vision remains:

| Channel | Capability |
|---|---|
| Website ordering | Browse menu, customize items, manage cart and checkout |
| Website AI chat | Natural-language ordering and menu assistance |
| SMS | Two-way conversational ordering |
| WhatsApp | Natural conversational ordering |
| AI voice | Answer telephone calls and accept orders |
| Missed-call recovery | Invite eligible unanswered callers to continue ordering |

All channels should eventually share the same menu, pricing, customization rules, cart,
availability, order management and payment capabilities.

The product remains pickup-only, with restaurant-configurable payment options.

**Additional research requested**

Before recommending a final MVP, evaluate the following alternative product strategies
independently.

| Strategy | Primary value proposition |
|---|---|
| A. Missed-call recovery | Recover potentially lost orders |
| B. AI telephone ordering | Reduce staff workload and handle concurrent calls |
| C. Conversational text ordering | Allow customers to order through natural conversation |
| D. AI-powered website ordering | Combine traditional ordering with conversational assistance |
| E. Unified multichannel ordering | Manage multiple ordering channels through one platform |
| F. AI ordering integration layer | Add conversational capabilities to existing restaurant ordering systems |

Compare each strategy against:

- Customer pain severity.
- Existing competition.
- Willingness to pay.
- Development complexity.
- Integration requirements.
- Regulatory exposure.
- Operating costs and gross margins.
- Customer acquisition difficulty.
- Competitive defensibility.
- Suitability for a solo founder.
- Educational and technical learning value.
- Long-term expansion potential.

Additionally, investigate whether we can integrate with existing restaurant ordering
infrastructure instead of requiring restaurants to replace it.

**Development direction**

I want two parallel workstreams.

| Commercial discovery | Technical development |
|---|---|
| Customer interviews | Shared menu and ordering engine |
| Competitor research | Conversational AI prototype |
| Pricing validation | Cart and customization logic |
| Call-volume analysis | Order validation and confirmation |
| Pilot recruitment | Restaurant staff dashboard |
| Compliance investigation | Simulated channel integrations |
| Unit economics | Automated testing and AI evaluation |

Commercial discovery should influence production investment and launch decisions.
Technical development can continue independently where it provides reusable
capabilities and learning value.

Do not finalize the MVP until the alternative strategies have been evaluated. However,
do not require completed customer validation before beginning reusable prototype
development.

**Recommendation included with the response**

The response ended with a section headed "My personal recommendation", written in the
second person ("Given your business and engineering objectives, I would initially
build…"). It is recorded here as advice the owner received and passed on, **not** as an
owner decision, until the owner says whether they adopt it:

> Given your business and engineering objectives, I would initially build a shared
> conversational ordering engine with website chat as its first interface.
>
> A customer should be able to type:
> *I need two chicken biryanis, one medium spicy and one extra spicy, three garlic naans
> and a mango lassi. Make that two lassis. How much is it, and can I pick it up at 7?*
>
> The system should understand modifications, maintain the cart, verify availability,
> calculate the exact price, validate pickup time and request confirmation before
> submitting the order.
>
> Once that works reliably, you can reuse the underlying ordering logic for SMS,
> WhatsApp and voice.
>
> That gives you a demonstrable AI product while you investigate whether restaurants
> will actually pay for it. It also avoids making the first prototype dependent on
> outbound texting approval, telephone infrastructure or a particular POS vendor.

#### How the Round 2 answers are classified

| Statement | Classification |
|---|---|
| Hours, budget, prototype and first-order timing, six-month customer count | ASSUMPTION — retained by the owner as "flexible planning assumptions" |
| The project has two objectives: a commercially viable SaaS business, and practical expertise in AI engineering, agentic AI, software architecture, cloud infrastructure, platform engineering and SRE | OWNER-CONFIRMED. This revises the earlier guidance on learning objectives — see "Owner's guidance", revision note. |
| Customer discovery and software development proceed in parallel; reusable prototype development does not wait for completed customer validation | OWNER-CONFIRMED |
| Commercial discovery governs production investment and launch decisions | OWNER-CONFIRMED |
| No warm introductions and no committed pilot restaurant; the owner handles outreach | OWNER-CONFIRMED |
| 12–15 interviews remain a research target, not a prerequisite for the prototype | OWNER-CONFIRMED |
| Open to founder-led onboarding and a founder-led pilot; prefers to demonstrate a working prototype first | OWNER-CONFIRMED preference |
| A demonstration will produce more meaningful feedback from owners | ASSUMPTION |
| Weekend production support availability | Unconfirmed — the owner said so |
| Legal consultation later, costed outside the running budget; legal questions documented; development uses simulated calls and controlled test environments; consent management and opt-out are to be designed; no automated outbound customer messaging until the consent question is resolved | OWNER-CONFIRMED |
| The $12,000 monthly revenue target is removed from discovery criteria, projections, and product decisions; no income-replacement deadline | OWNER-CONFIRMED. Section 14 is kept as research history only. |
| The seven things to focus on instead (demand, willingness to pay, unit economics, retention, differentiation, operational scalability, long-term potential) | OWNER-CONFIRMED |
| Prefers a demonstration before asking for payment; open to a limited free pilot or a discounted paid pilot with defined success criteria, then a regular subscription | OWNER-CONFIRMED preference |
| If consent is required, investigate customer-initiated workflows; the platform's viability must not depend on unsolicited missed-call texting | OWNER-CONFIRMED |
| The research had become disproportionately focused on missed-call recovery; it is one feature within a multichannel platform | OWNER-CONFIRMED correction |
| The six-channel vision with a shared menu, pricing, customisation rules, cart, availability, order management and payment; pickup-only; restaurant-configurable payment | OWNER-CONFIRMED as the long-term vision |
| Strategies A–F are to be evaluated independently against the twelve criteria; integration with existing ordering infrastructure is to be investigated | OWNER-CONFIRMED research instruction |
| The MVP is not finalised until the strategies have been evaluated | OWNER-CONFIRMED |
| The items listed under "Technical development" | A proposal for the prototype's content. Not yet requirements. |
| "Build a shared conversational ordering engine with website chat as its first interface" | RECOMMENDATION received by the owner. Adoption not yet confirmed. |

### Round 3 — objectives, prototype, and the path to technical work (asked 2026-12-12)

1. Do you confirm this reading of the learning objective: it can decide what the
   prototype is and break ties, while production investment and launch are decided on
   commercial evidence alone?
   - **Answer (2026-12-12):** "Yes, confirmed". OWNER-CONFIRMED.
2. Do you adopt the "conversational ordering engine with website chat first"
   recommendation as your preferred prototype, or is it one candidate to weigh against
   the research?
   - **Answer (2026-12-12):** One candidate, to be weighed against the strategy A–F
     research before choosing. OWNER-CONFIRMED. The prototype is not yet decided.
3. Do you agree the brief should define a prototype scope now and leave the commercial
   MVP undecided, so technical work can start through the normal approval steps?
   - **Answer (2026-12-12):** taken as yes from "Yes, confirmed"; put back to the owner
     to correct if that reading is wrong.
4. Should the prototype use a fictional restaurant and menu, or a real restaurant's
   public menu?
   - **Answer (2026-12-12):** A fictional restaurant, with a realistic menu. No real
     business's name or menu is used without its agreement. OWNER-CONFIRMED. The
     cuisine of the fictional menu is not yet chosen.

### Round 4 — what is sold first, and what counts as evidence (asked 2026-12-12)

Put to the owner after research round 3 (sections 18–22).

1. Having seen the assessment in section 20, do you adopt "a shared conversational
   ordering engine with website chat as its first interface" as the prototype? Should a
   spoken interface, used only in controlled demonstrations, be the second thing built
   on it, or do you want to stay with text?
   - **Answer (2026-12-12):** see "Owner's response to Round 4" below.
2. Which cuisine should the fictional prototype menu imitate?
   - **Answer (2026-12-12):** see "Owner's response to Round 4" below.
3. Should the first thing you sell replace a restaurant's ordering (your menu, cart and
   staff screen, with orders arriving outside its POS) or add to what it has (orders
   arriving in the system the kitchen already watches, or on its existing ordering
   page)?
   - **Answer (2026-12-12):** Answered by the owner's dashboard direction below: orders
     arrive on the product's own restaurant dashboard, which must work without POS
     integration; POS integration, automatic thermal printing and kitchen display
     systems are to remain possible later. OWNER-CONFIRMED.
4. Which problem do you want to lead with when you sell: the phone, or a new way for
   customers to order by typed conversation? If the phone, may AI voice be in the first
   product you sell, or must the first sold product avoid voice?
   - **Answer (2026-12-12):** see "Owner's response to Round 4" below.
5. After a demonstration, what must a restaurant do for you to count its interest as
   real: share two weeks of data, sign the pilot outline, or pay something?
   - **Answer (2026-12-12):** see "Owner's response to Round 4" below.

### Owner direction — restaurant order management dashboard (2026-12-12)

Given by the owner instead of answering Round 4 directly. Recorded as given:

> Include a restaurant-facing order management dashboard in the first version. All
> ordering channels must feed into a centralized real-time order queue with audible
> alerts, accept/reject functionality, preparation-time selection, order status
> management, payment status, customer notifications, manual ticket printing and
> configurable escalation for unacknowledged orders. Support tablet, desktop and mobile
> browsers. Restaurants must be able to pause incoming orders, adjust preparation times
> and mark menu items unavailable. Design the architecture to support future POS
> integrations, automatic thermal printing and kitchen display systems without requiring
> them for the initial MVP. Ensure the restaurant dashboard is a core MVP feature with
> real-time incoming orders, audible alerts, order acceptance and rejection,
> preparation-time management, order status tracking, customer notifications and kitchen
> ticket printing, even without POS integration.

**Classification: OWNER-CONFIRMED decision.** The restaurant dashboard is a core feature
of the MVP and is in the first version. It is the first MVP scope decision the owner has
made. Whether restaurants will operate it is still an ASSUMPTION: earlier research
(section 5 item 4, section 10.2) rated "another screen outside the POS" as the likeliest
reason a restaurant abandons a product like this, and nothing has been validated with a
restaurant.

Capabilities stated, as inputs for the brief and later for requirements. These are not
yet requirements.

1. One central, real-time order queue that every ordering channel feeds.
2. Audible alerts for incoming orders.
3. Accept or reject an order.
4. Choose a preparation time when accepting, and adjust preparation times.
5. Manage and track order status.
6. Show payment status.
7. Notify the customer.
8. Print a kitchen ticket manually.
9. Configurable escalation when an order is not acknowledged.
10. Work in tablet, desktop, and mobile browsers.
11. Pause incoming orders.
12. Mark menu items unavailable.
13. Work without any POS integration.
14. Not prevent later POS integration, automatic thermal printing, or a kitchen display
    system — none of which is required for the initial MVP.

Points raised with the owner by the main session, not yet answered:

- **Customer notifications and the consent rule.** The owner confirmed in Round 2 that
  no automated outbound customer messaging is activated until the consent question is
  resolved (Q-002, Q-004). Notifications can be built and tested in simulation and shown
  inside the channel the customer ordered through; sending them as text messages to
  real customers waits on those questions.
- **Future-proofing and the simplicity principle.** The approved workflow rules out
  speculative abstraction. Item 14 is recorded as "must not prevent", so that the
  architect meets it by the cheapest means and records the choice in an ADR.
- **"First version".** Taken to mean both the prototype and the MVP, because the owner's
  Round 2 list of technical development work already included "Restaurant staff
  dashboard". To be confirmed.
- **Size.** Fourteen capabilities alongside a conversational ordering engine do not fit
  the owner's provisional 4–6 weeks at 15–20 hours a week. Which are needed for the
  first demonstration and which only before a first live order is an open question.

### Owner's response to Round 4 and the open dashboard question (2026-12-12)

Recorded as given. The six points answer, in order: which dashboard capabilities the
first demonstration needs; the prototype; the fictional menu's cuisine; which problem
leads the sale and whether voice may be in the first product sold; what counts as real
interest from a restaurant; and the timeline.

> 1. Dashboard: For the first demonstration, include a real-time order queue, audible
>    alerts, accept/reject functionality, preparation-time selection and order status
>    management. Implement the remaining dashboard capabilities incrementally before
>    live deployment.
> 2. Prototype: Start with traditional website ordering, including menu browsing, cart,
>    checkout and AI conversational website chat. Both interfaces must share the same
>    cart and ordering engine. Add a controlled AI voice demonstration next.
> 3. Cuisine: Use a fictional Indian restaurant offering North and South Indian dishes,
>    with realistic menu complexity, modifiers, customization and pricing.
> 4. Commercial positioning: Lead with AI telephone ordering and direct website
>    ordering. AI voice can be included in the first commercial product, subject to
>    reliability, cost and compliance validation.
> 5. Customer validation: Sharing operational data demonstrates meaningful interest,
>    signing a pilot agreement demonstrates commitment, payment demonstrates commercial
>    validation, and renewal provides stronger evidence of sustained value.
> 6. Timeline: Treat the timeline as flexible. Develop the prototype incrementally
>    without compromising core functionality. Continue commercial discovery and
>    technical development in parallel.
>
> Maintain the long-term multichannel vision and standalone dashboard capability, with
> future POS integration.
> Proceed with the product brief now. Avoid further discovery rounds unless a genuinely
> blocking decision remains.

**Classification: all OWNER-CONFIRMED decisions**, with these notes.

| Decision | Note |
|---|---|
| First demonstration of the dashboard: real-time queue, audible alerts, accept/reject, preparation-time selection, order status management. The other dashboard capabilities follow incrementally, before live deployment. | Settles the staging of the fourteen capabilities. |
| Prototype: traditional website ordering (menu browsing, cart, checkout) **and** AI conversational website chat, sharing one cart and one ordering engine. A controlled AI voice demonstration comes next. | Replaces "one candidate" from Round 3. The prototype now includes a conventional cart as well as chat. |
| Prototype menu: a fictional Indian restaurant with North and South Indian dishes and realistic complexity, modifiers, customisation and pricing. | Completes the Round 3 answer on the fictional restaurant. |
| Commercial positioning: lead with AI telephone ordering and direct website ordering. AI voice may be in the first commercial product, subject to reliability, cost and compliance validation. | Decided against the grain of the research, which rated website ordering saturated and free (strategy D) and AI telephone ordering the most crowded and hardest to build (strategy B). That restaurants will pay for either from this product remains an ASSUMPTION. |
| Evidence ladder: shared operational data = meaningful interest; signed pilot agreement = commitment; payment = commercial validation; renewal = stronger evidence of sustained value. | Becomes the definition of CUSTOMER-VALIDATED for this project. |
| Timeline is flexible; the prototype is built incrementally without compromising core functionality; discovery and development continue in parallel. | The earlier figures (4–6 weeks, 8–12 weeks) remain planning assumptions only. |
| The long-term multichannel vision and the standalone dashboard are kept, with POS integration in the future. | |
| Write the product brief now; no further discovery rounds unless a decision is genuinely blocking. | |

### Owner's refinement instructions for the product brief (2026-12-12)

Given after the first draft of `docs/product-brief.md` was presented for approval. The
owner did not approve or reject the draft; they asked for it to be critically reviewed
and refined. Recorded as given, lightly reformatted. The opening asked Claude to act as
principal product manager and software architect, to continue from the existing
documentation without restarting discovery or discarding confirmed decisions, and to use
the `product-manager` subagent to refine the existing brief.

**1. Product vision.** Preserve the complete long-term product vision: website ordering
through a shopping cart; website conversational AI chatbot; SMS conversational ordering;
WhatsApp conversational ordering; AI voice telephone ordering; missed-call recovery;
centralized restaurant dashboard; restaurant-configurable online payment; pay at pickup;
centralized menu and availability management; customer order status notifications. All
ordering channels must eventually share consistent business rules and ordering
behaviour. Delivery, QR ordering and dine-in table management remain excluded.

**2. Development strategy.** Maintain four distinct development stages: Stage A —
Functional prototype; Stage B — Controlled AI voice demonstration; Stage C — Commercial
MVP; Stage D — Future SaaS expansion. Preserve the existing capability identifiers,
confirmed decisions and traceability. Allow prototype development and commercial
customer discovery to progress in parallel, subject to the approved workflow. Commercial
production investment must be supported by customer evidence.

**3. Functional prototype.** The first prototype should use a realistic fictional Indian
restaurant serving North and South Indian food. Preserve the following capabilities:
realistic menu and modifiers; menu availability; website shopping cart; conversational
AI ordering; shared cart between chat and website; order modifications; checkout and
customer confirmation; pickup scheduling; restaurant order dashboard; audible order
alerts; order acceptance and rejection; preparation time management; order status
management; customer-facing order tracking; AI accuracy evaluation; AI operating cost
measurement. Evaluate simulated online payment and pay-at-pickup workflows during
requirements discovery.

**4. AI behaviour and order integrity.** Separate AI interpretation accuracy from final
order submission integrity.

AI is responsible for: understanding natural language; understanding customer
intentions; asking clarifying questions; understanding corrections; explaining approved
menu information; guiding customers through ordering.

Authoritative application business logic must control: menu items; prices; taxes;
availability; modifier validation; cart calculations; restaurant operating hours; pickup
time eligibility; payment status; order creation and state transitions.

The AI must never invent menu items, prices, availability or unsupported dietary
information.

Evaluate the following integrity requirements: every submitted order matches the
customer's explicitly confirmed order; no unauthorized price changes; no duplicate order
creation; no order submission without confirmation; safe handling of ambiguous customer
requests; human assistance when AI cannot reliably complete a request; no unsupported
allergen assurances.

Define measurable evaluation methods for conversational accuracy, completion rate,
correction rate and order integrity.

**5. Restaurant dashboard.** The standalone restaurant dashboard is a core product
capability. The initial version must operate without mandatory POS integration.
Consider: real-time incoming orders; audible alerts; order acknowledgement; accept and
reject actions; preparation time management; order lifecycle management; kitchen ticket
printing; unacknowledged order escalation; temporary ordering suspension; item
availability management; mobile, tablet and desktop browser support; payment status
visibility. Preserve the distinction between prototype and commercial MVP dashboard
capabilities. Evaluate staff adoption, manual POS re-entry time, missed alerts and
acknowledgement time during commercial validation.

**6. Commercial validation.** Evaluate two potential commercial pilot paths. Pilot A:
direct website ordering; website conversational AI; restaurant dashboard. Pilot B: AI
telephone ordering; direct website ordering; restaurant dashboard. Identify what each
pilot can independently validate. Do not treat website ordering adoption as proof of
demand for AI telephone ordering. Retain the existing customer evidence ladder and
commercial stop-or-change signals.

**7. Pricing and unit economics.** Evaluate the following commercial pricing models:
fixed monthly subscription; base subscription with included voice usage; additional
usage-based charges; feature-based subscription tiers; one-time onboarding fee. Measure
or estimate: AI cost per conversation; AI cost per minute; cost per incoming call; cost
per completed order; cost of abandoned and unsuccessful calls; cost of non-order calls;
telephony and messaging costs; infrastructure costs; customer support costs; restaurant
onboarding costs; contribution margin per restaurant. Do not assume unlimited AI voice
usage is commercially viable. Clearly distinguish measured costs from estimates.

**8. Operational reliability.** Ensure the requirements phase covers: restaurant
internet disconnection; dashboard disconnection; missed browser audio notifications;
duplicate order submissions; concurrent cart modifications; AI provider outages;
telephony provider outages; payment provider failures; successful payment with failed
order creation; restaurant rejection after payment; order cancellation and refunds; menu
price changes during checkout; item availability changes during checkout; restaurant
closing during ordering; excessive incoming orders; customer abandonment; unacknowledged
orders; recovery after service interruption. Identify which scenarios belong to the
prototype, commercial MVP and future expansion.

**9. Outstanding decisions.** Review all existing deferred decisions D-1 through D-13
and open questions. For each decision provide: available options; recommended option;
business implications; technical implications; cost implications; whether it blocks the
current stage; latest appropriate decision point. Ask me only questions that require a
product owner decision at the current stage. Do not silently convert assumptions or
recommendations into confirmed decisions.

**10. Engineering and learning objectives.** Maintain both project objectives: (1) build
a commercially viable SaaS business; (2) develop my practical engineering expertise. My
learning objectives include: AI engineering; agentic AI; LLM application development;
backend engineering; software architecture; database engineering; cloud infrastructure;
platform engineering; site reliability engineering; automated testing; observability;
CI/CD. Explain significant technical decisions, alternatives and engineering trade-offs.
Avoid unnecessary complexity, premature optimization and speculative infrastructure.
Learning objectives may influence technically and commercially reasonable alternatives.

**11. Multi-model development workflow.** Preserve the agreed responsibilities. Claude:
product management; business analysis; requirements engineering; software architecture;
database and API design; AI conversation design; technical specifications;
implementation task definitions; independent code and QA review. OpenAI Codex (Astra):
application implementation; database migrations; frontend and backend development;
automated testing; infrastructure implementation; bug fixes; review finding resolution.
Product owner: business decisions; requirement approval; architecture approval;
commercial decisions; final acceptance; production authorization. All important
decisions must be recorded in shared repository documentation.

**12. Immediate deliverables.** For the current stage: (1) review the existing product
brief critically; (2) identify contradictions, omissions and risks; (3) incorporate the
refinements above without overriding previously confirmed decisions; (4) update
docs/product-brief.md; (5) update docs/open-questions.md where necessary; (6) maintain
the existing document change log; (7) preserve existing identifiers and references; (8)
provide a concise summary of material changes; (9) list decisions requiring my approval;
(10) present the revised product brief for approval. Do not create unnecessary new
documents.

**13. Next stage after approval.** Once I explicitly approve the revised product brief,
use the business-analyst subagent to begin formal requirements engineering for Stage A.
Develop: functional requirements; non-functional requirements; business rules; user
journeys; order lifecycle; cart lifecycle; payment lifecycle; AI conversation workflows;
exception and recovery scenarios; testable acceptance criteria; requirements
traceability matrix. Follow the existing approved workflow and documentation
conventions. Work incrementally and ask a maximum of five related questions at a time.
Do not start technical architecture, technology selection, implementation task
generation or application coding until the relevant approval milestones are satisfied.

#### How these instructions are classified

| Item | Classification |
|---|---|
| The eleven-item vision list; the three exclusions | OWNER-CONFIRMED. Adds the dashboard, configurable payment, pay at pickup, central menu and availability management, and status notifications to the vision as named items. |
| Four stages A–D, with existing identifiers, decisions and traceability preserved | OWNER-CONFIRMED |
| Prototype and discovery in parallel under the approved workflow; commercial production investment must be supported by customer evidence | OWNER-CONFIRMED (restates Round 2 and Round 3) |
| The sixteen Stage A capabilities, including customer-facing order tracking, AI accuracy evaluation, and AI operating cost measurement | OWNER-CONFIRMED. Three of these were RECOMMENDATION in the first draft (parts of P-4, P-14, P-15). |
| The AI interprets; authoritative application logic controls menu, prices, taxes, availability, modifiers, cart calculations, hours, pickup eligibility, payment status, and order creation and state changes. The AI never invents menu items, prices, availability or dietary information. | OWNER-CONFIRMED product principle. How it is achieved is for the architecture stage. |
| The seven integrity requirements; measures for accuracy, completion, correction and integrity | OWNER-CONFIRMED as things to evaluate and define. The specific measures and thresholds are not yet set. |
| The dashboard is core and works without mandatory POS integration; the twelve items listed under "Consider" | Core and no-POS: OWNER-CONFIRMED (restates the dashboard direction). The list is introduced with "Consider" and matches capabilities already confirmed. |
| Staff adoption, POS re-entry time, missed alerts and acknowledgement time are evaluated during commercial validation | OWNER-CONFIRMED |
| Pilot A and Pilot B are to be evaluated; website ordering adoption is not proof of demand for AI telephone ordering | OWNER-CONFIRMED instruction and principle. Which pilot is run is not decided. |
| Five pricing models to evaluate; eleven costs to measure or estimate; unlimited AI voice usage is not assumed viable; measured costs are distinguished from estimates | OWNER-CONFIRMED instruction and principle. No pricing model is chosen. |
| Eighteen reliability scenarios the requirements phase must cover, allocated to prototype, MVP or future | OWNER-CONFIRMED |
| D-1 to D-13 and the open questions are to be analysed with options and a recommendation | OWNER-CONFIRMED instruction. The recommendations that result are RECOMMENDATION until the owner decides. |
| Learning objectives extended with LLM application development, database engineering, automated testing, observability and CI/CD; they may influence technically and commercially reasonable alternatives | OWNER-CONFIRMED |
| Responsibilities of Claude, Codex and the product owner | OWNER-CONFIRMED; consistent with the approved workflow. |
| After explicit approval of the revised brief, requirements for Stage A begin with `business-analyst`; no architecture, technology selection, task generation or coding before the relevant approvals | OWNER-CONFIRMED |

### Owner's approval of the product brief, five decisions, and strategic direction (2026-12-12)

Given after the revised brief was presented. Recorded as given, lightly reformatted.

> I approve the revised product brief, including the vision, stages, scope, exclusions
> and goals.
>
> I accept all five recommendations with the following clarifications.
>
> **D-6b — Dietary labels.** Only repeat restaurant-approved dietary labels. Never infer
> dietary suitability or provide allergy assurances. Refer all allergy-related questions
> to restaurant staff.
>
> **D-14 — Order modifications.** Allow customers to modify their orders before
> confirmation. After confirmation, modifications and cancellations require staff
> intervention.
>
> **D-15 — Acknowledgement.** Accepting or rejecting an order constitutes
> acknowledgement. Unacknowledged orders must have configurable alerts and escalation.
>
> **D-6a — AI disclosure.** Always disclose that the assistant is automated using
> natural, concise wording at the beginning of each conversation.
>
> **D-5 — Language.** English only for Stages A and B. However, the system should handle
> Indian menu names, common spelling variations, pronunciation differences and English
> spoken with different accents. Full multilingual support remains deferred.
>
> **Additional strategic direction**
>
> 1. Evaluate introducing a limited voice feasibility experiment during Stage A. Voice
>    is a major commercial differentiator, and I want to identify technical and economic
>    risks early. Propose the experiment, effort, cost and success criteria before
>    changing the approved scope.
> 2. Prioritize missed-call and after-hours voice answering as the initial Pilot B
>    operating model. Evaluate answering every call later based on measured economics.
> 3. Define separate accuracy metrics for item recognition, quantities, modifiers,
>    corrections and complete orders. Order integrity remains a mandatory invariant.
> 4. Learning objectives may influence technology selection when the alternatives are
>    independently commercially and technically reasonable.
> 5. Keep all proposed numerical targets provisional until their associated requirements
>    are approved.
> 6. No paid service, subscription, infrastructure expenditure or external pilot
>    commitment is authorized by this approval.
> 7. Keep Q-007 open and establish a proposed resolution timeline. Distinguish customer
>    discovery interviews from formal pilot recruitment.
>
> **Next steps**
>
> - Update the product brief status to Approved.
> - Record the five decisions and preserve existing identifiers.
> - Align the discovery kit and related documents.
> - Identify any resulting contradictions or scope changes.
> - Begin drafting detailed Stage A requirements with measurable acceptance criteria,
>   edge cases and traceability to the approved capabilities.
> - Separate functional requirements, non-functional requirements, business rules and AI
>   evaluation criteria.
> - Challenge unnecessary complexity and identify opportunities to reduce development
>   effort without compromising the product vision.
>
> Do not begin implementation or finalize the software architecture yet. Present the
> Stage A requirements for my review and approval first.

#### How this response is classified

Everything in it is OWNER-CONFIRMED. The notes record how each item was written into
the documents, and every reading that goes beyond the owner's words.

| Item | Recorded as | Reading that goes beyond the owner's words |
|---|---|---|
| Approval of the brief | `docs/product-brief.md` is Approved, 2026-12-12: vision, stages, scope, exclusions and goals. | None. |
| D-6(b) dietary labels | Decided: the assistant repeats only restaurant-approved dietary labels, never infers suitability, gives no allergy assurance, and refers every allergy-related question to staff. | The brief's recommendation added "with real customers, decline everything until Q-007 is answered". The owner's clarification does not mention it. It is kept as a RECOMMENDATION for Stage C and is not treated as decided. |
| D-14 order modifications | Decided: customers modify before confirmation; afterwards modifications and cancellations require staff. | What staff can do in Stage A is not stated. Reading: the customer is told to contact the restaurant, and staff act through the order statuses already in Stage A (reject, or cancel). Staff changing the contents of a submitted order is not assumed to be in Stage A; it is put to the owner at requirements. |
| D-15 acknowledgement | Decided: accepting or rejecting is the acknowledgement. Unacknowledged orders have configurable alerts and escalation. | The stage for "configurable alerts and escalation" is not stated. Reading: it is the escalation capability already placed before live deployment (M-6, Stage C); Stage A has the repeating alert. Put to the owner at requirements. |
| D-6(a) disclosure | Decided: always, at the beginning of each conversation, in natural, concise wording. | None. |
| D-5 language | Decided: English only for Stages A and B; full multilingual support deferred. The system handles Indian menu names, common spelling variations, pronunciation differences, and English spoken with different accents. | Spelling variations apply to typed conversation (Stage A). Pronunciation and accents apply to speech (Stage B). Recorded as two new capabilities. |
| 1. Voice feasibility experiment during Stage A | A proposal is to be made — experiment, effort, cost, success criteria. **The approved scope is not changed.** | None. |
| 2. Pilot B operating model | Decided: missed-call and after-hours voice answering first; answering every call is evaluated later on measured economics. This settles D-16. | "Missed-call … voice answering" is the assistant answering calls staff do not answer. It is distinct from missed-call recovery by text message (F-4), which stays in Stage D behind Q-002 and Q-004. |
| 3. Separate accuracy metrics | Item recognition, quantities, modifiers, corrections, and complete orders are measured separately. Order integrity is a mandatory invariant. | None. Thresholds are not set. |
| 4. Learning objectives | Decided: they may influence technology selection when the alternatives are independently commercially and technically reasonable. This settles D-18. | None. |
| 5. Numerical targets | Every proposed number stays provisional until the requirement that uses it is approved. | None. |
| 6. No spending or commitment authorised | The approval authorises no paid service, subscription, infrastructure expenditure or external pilot commitment. | Measuring AI operating cost (P-15) and any voice experiment need a paid AI service, so each needs the owner's separate authorisation before it is run. |
| 7. Q-007 | Stays open, with a proposed resolution timeline. Customer discovery interviews are distinguished from formal pilot recruitment. | Interviews, demonstrations and anonymised data requests are discovery and are not gated. Asking a restaurant to take part in a pilot, or handing over terms, is pilot recruitment and waits for Q-007. |
| Next steps | Stage A requirements are drafted for the owner's review. No implementation; the architecture is not finalised. | None. |

### Owner's decisions on the Stage A requirements draft (2026-12-12)

Given after the first draft of `docs/requirements.md` was presented with five questions.
Recorded as given, lightly reformatted. The requirements document is **not** approved.

> I accept the recommendations for Q-008, Q-009, Q-010, Q-011 and Q-015, with the
> following clarifications. I want to modify Q-012.
>
> **Q-008 — Order consistency.** Identical validated carts must produce identical order
> contents, modifiers, quantities, pricing, taxes and totals under the same business
> conditions, regardless of channel. AI interpretation accuracy must be measured
> separately from deterministic order integrity.
>
> **Q-009 — Dashboard alerts.** Apply the five-second alert target when the dashboard is
> connected, operational and sound is enabled. Upon reconnection, the dashboard must
> retrieve all outstanding orders, preserve their original timestamps and resume the
> appropriate alert behavior. Dashboard disconnection must never cause an order to be
> silently lost or duplicated.
>
> **Q-010 — Payment.** Pay at pickup only for Stage A. Keep simulated online payment
> documented as deferred optional scope. Do not implement it during Stage A.
>
> **Q-011 — Staff actions.** Allow staff to reject pending orders and cancel accepted
> orders with a mandatory cancellation reason. Cancellation of accepted orders is a
> SHOULD requirement for Stage A. Preserve the original order and its status history.
> Defer editing confirmed order contents.
>
> **Q-012 — Unacknowledged orders.** I want basic escalation demonstrated in Stage A.
> - Immediately alert staff when a new order arrives.
> - Repeat the audible alert after 30 seconds.
> - After 60 seconds, prominently mark the order overdue.
> - Continue audible reminders every 30 seconds until accepted or rejected.
> - Resume the appropriate behavior after reconnection.
>
> These timings are provisional. Defer configurable timing, external SMS escalation,
> telephone escalation and multi-device escalation until before live deployment.
>
> **Q-015 — Evaluation.** Accept the lighter evaluation schedule.
> - 40 initial evaluation cases, growing to 100.
> - 12 unscripted trial orders.
> - At least 50 integrity tests.
>
> Treat these as initial engineering and demonstration criteria. They do not establish
> production readiness. Every critical order integrity rule must be tested. Any observed
> integrity violation blocks the relevant acceptance milestone.
>
> **Additional business rule decisions**
>
> 1. Allow menu browsing and cart preparation outside opening hours. Prevent immediate
>    order submission while closed. Defer scheduled ordering.
> 2. Use a restaurant-defined default preparation duration for estimated pickup times.
>    Distinguish estimated pickup times from staff-confirmed pickup times.
> 3. Preserve allergy-related customer statements verbatim, prominently flag them for
>    staff review, prohibit AI safety assurances and require staff review before
>    acceptance. Define the workflow when staff are unavailable.
>
> **Requirements delivery approach**
>
> Organize Stage A into incremental, independently demonstrable milestones.
>
> - A1 — Menu, cart and deterministic ordering rules.
> - A2 — Order submission and restaurant dashboard.
> - A3 — AI conversational ordering.
> - A4 — Failure recovery, alerts and integrity.
> - A5 — Evaluation and demonstration readiness.
>
> Critical integrity requirements must apply from the first relevant milestone, even if
> comprehensive recovery testing occurs later. Challenge these milestone boundaries if
> technical or business dependencies justify a different sequence.
>
> **Before I approve the requirements document:**
>
> 1. Update the brief and requirements with these decisions.
> 2. Present all 29 assumptions in a concise table including the assumption, rationale,
>    impact, risk and recommendation.
> 3. Highlight assumptions that are expensive to reverse.
> 4. Identify requirements that can be deferred without weakening the restaurant
>    demonstration.
> 5. Provide a realistic founder-hours estimate for each milestone, assuming 15–20 hours
>    per week.
> 6. Identify any contradictions introduced by these changes.
> 7. Explain what is included in the minimum demonstration and what remains before full
>    Stage A completion.
>
> Keep D-19, the voice experiment, as a separate pending decision. Present it after the
> requirements review.
>
> No paid services, implementation work or final architecture decisions are authorized
> yet.
>
> Do not mark the requirements document Approved until I explicitly approve it.

#### How this response is classified

Everything in it is OWNER-CONFIRMED. The owner instructed that the approved brief be
updated with these decisions, so each change to the brief below is an approved change.

| Item | Recorded as | Reading that goes beyond the owner's words |
|---|---|---|
| Q-008 | Resolved. Goal G-2's measure in the brief is reworded to the owner's sentence. Interpretation accuracy (G-1) and deterministic order integrity (G-10, G-2) are measured separately. | None. |
| Q-009 | Resolved. Goal G-3's Stage A measure is conditioned on a connected, operational dashboard with sound enabled; reconnection behaviour and "never silently lost or duplicated" are added. | None. |
| Q-010 | Resolved; decision D-2 is settled: pay at pickup only for Stage A. Simulated online payment stays documented as deferred optional scope and is not implemented in Stage A. | The payment-failure scenarios (OR-8, OR-9, OR-10) therefore leave Stage A. |
| Q-011 | Resolved. Staff reject pending orders and cancel accepted orders with a mandatory reason (Should). The original order and its status history are preserved. Editing a confirmed order's contents is deferred. New capability P-25. | Whether a reason is also mandatory when rejecting is not stated; the draft already requires one, and that is kept as an ASSUMPTION. |
| Q-012 | Resolved, **modifying the earlier split** (five dashboard capabilities for the first demonstration; escalation before live deployment): basic escalation is demonstrated in Stage A, with the owner's provisional timings. Configurable timing and SMS, telephone and multi-device escalation stay before live deployment. New capability P-19; M-6 narrowed to the deferred forms. | None. |
| Q-015 | Resolved. 40 initial cases growing to 100; 12 unscripted trial orders; at least 50 integrity tests. Initial engineering and demonstration criteria only. Every critical integrity rule is tested; any observed violation blocks the relevant acceptance milestone. | The provisional thresholds for the separate accuracy measures were part of Q-015; they stay provisional. |
| Business rule 1 | Browsing and cart preparation are allowed outside opening hours; an order cannot be submitted for immediate preparation while closed. | **"Defer scheduled ordering" is ambiguous.** Narrow reading: only placing an order while closed, for a later time, is deferred. Broad reading: every choice of a later pickup time is deferred and Stage A is "as soon as possible" only. "Pickup scheduling" is one of the owner's sixteen Stage A capabilities, so the narrow reading is used and the question is logged (Q-016). |
| Business rule 2 | The estimated pickup time comes from a restaurant-defined default preparation duration, and is distinguished from the staff-confirmed pickup time. | None. |
| Business rule 3 | Allergy-related customer statements are preserved verbatim, flagged prominently for staff, and reviewed by staff before acceptance; the assistant gives no safety assurance. New capability P-26. | The workflow when staff are unavailable is to be defined: a proposal is made in the requirements and put to the owner. |
| Milestones A1–A5 | Stage A is organised into five independently demonstrable milestones. Critical integrity requirements apply from the first relevant milestone. The boundaries may be challenged. | None. |
| Seven items before approval | Deliverables for the requirements review. | None. |
| D-19 | Stays a separate pending decision, presented after the requirements review. | None. |
| Authorisation | No paid services, implementation work or final architecture decisions are authorised. The requirements document is not marked Approved until the owner explicitly approves it. | None. |

### Owner's decisions for the final requirements review (2026-12-12)

Given after the revised Stage A requirements were presented with five questions (Q-013
and Q-014, Q-016, Q-017, Q-018, Q-019). Recorded as given, lightly reformatted. The
requirements document is **not** approved: "Keep docs/requirements.md in Draft until the
final review."

> I approve the proposed direction with the following amendments. Keep
> docs/requirements.md in Draft until the final review.
>
> **First — version control.** Before making further substantial document changes,
> establish local Git version control if this project is not already tracked. Review
> existing files, exclude credentials, environment files, secrets and generated
> artifacts, and create a baseline commit of the existing project documentation. Do not
> publish to a remote repository. Preserve existing identifiers and use incremental
> changes where practical. Report material differences after revisions.
>
> **Q-016 — Scheduled ordering.** Accept same-day scheduled pickup during restaurant
> operating hours as part of full Stage A, after the minimum demonstration. Defer
> future-date ordering and submission while closed.
>
> **Q-017 — Allergy handling.** Accept recorded staff review as a condition of
> acceptance, without introducing a separate order status. Add the following
> requirements:
>
> - Customers must have an explicit way to declare allergies.
> - Keyword detection and AI detection are supplementary.
> - Preserve original allergy statements verbatim.
> - Never silently truncate an allergy statement.
> - If a statement exceeds the supported limit, prevent submission until it is resolved
>   or referred to staff.
> - AI must never remove an existing allergy declaration.
> - Staff must explicitly review the declaration before acceptance.
> - AI must never guarantee that a dish is safe for an allergy.
>
> **Q-018 — Staff unavailable.** Accept the five-minute notification as a provisional
> threshold. The customer must be informed that the restaurant has not accepted the
> order, preparation is unconfirmed, and the customer should contact the restaurant if
> necessary. Provide an accessible restaurant contact option. Do not automatically
> accept or reject orders in Stage A. Before a live pilot, establish a bounded policy for
> orders that remain unacknowledged and for dashboard outages.
>
> **Q-019 — Milestones.** Accept the proposed milestone boundaries, including A0, with
> the following changes:
>
> - Integrity tests must accompany the functionality they verify.
> - A5 consolidates and expands existing integrity tests.
> - An observed integrity violation blocks milestone acceptance until corrected and
>   regression-tested.
> - Relevant previously accepted milestones must be reassessed when a subsequent test
>   discovers a violation.
> - Fifty integrity tests is a minimum, not a maximum.
>
> A3 must be capable of starting with a mock AI provider. Real-model accuracy, latency,
> cost and conversation evaluation require separate authorization when a paid service is
> needed.
>
> **Q-013 and Q-014 — Assumptions.** Accept the remaining applicable Stage A assumptions
> with the following amendments.
>
> - **A-08:** Support configurable operating hours and multiple operating periods per
>   day, including lunch and dinner breaks.
> - **A-09:** Allow the ordering cutoff to be configured independently of the default
>   preparation duration.
> - **A-10:** Warn staff when the selected pickup time exceeds closing.
> - **A-11:** Use a configurable tax rate. Use 8.25% for the Tracy demo. Define
>   deterministic rounding and preserve historical totals. Validate against an actual
>   restaurant receipt before live use.
> - **A-15:** Keep one-level modifiers for Stage A, but support: multiple modifier groups
>   per menu item; required and optional selections; minimum and maximum selection
>   counts; single-select and multi-select options; additional modifier pricing. Defer
>   nested modifiers.
> - **A-16:** Item-level availability is sufficient for Stage A. Avoid decisions that
>   would prevent future modifier-level availability.
> - **A-17:** Separate ordinary instructions from allergy declarations.
> - **A-20:** Accept browser-based tracking for Stage A. Preserve the ability to support
>   future SMS, WhatsApp and voice channels.
> - **A-21:** No authentication is acceptable only for an isolated demonstration using
>   fictional information. Staff authentication is required before external deployment.
> - **A-23:** One Chrome laptop is acceptable for Stage A testing. Design the dashboard
>   to accommodate tablet-sized screens.
> - **A-26:** Rerun relevant evaluations following changes to models, prompts, tools,
>   menu interpretation or business rules. Define when partial and complete evaluations
>   are required.
> - **A-28:** Define test conversation retention and deletion policies.
> - **A-29:** Keep component accuracy targets provisional. Define their denominators,
>   measurement methods and minimum sample sizes. Do not assume component accuracy
>   targets mathematically guarantee complete-order accuracy.
> - **A-38:** Clearly communicate differences between estimated and confirmed pickup
>   times.
>
> **Evaluation.** Treat the 12-order unscripted trial as an exploratory usability and
> failure-discovery exercise. Report actual counts as well as percentages. Do not use
> this small sample as definitive evidence of production readiness.
>
> **Effort and delivery.** Correct the A0–A3 estimate to 145–230 hours based on the
> individual estimates currently provided. Provide two effort estimates: (1) conventional
> founder-led development; (2) AI-assisted founder-led development using Claude Code and
> Codex, including review, testing and learning time. Explain the assumptions behind both
> estimates. Identify opportunities to deliver a working end-to-end demonstration earlier
> without compromising order integrity. Do not add new infrastructure or production
> capabilities merely to accommodate hypothetical future requirements.
>
> **Final review.** After updating the documents: (1) verify every acceptance criterion
> against the approved product brief and subsequent decisions; (2) present any remaining
> contradictions; (3) present a concise list of material changes; (4) identify any new
> assumptions introduced by these changes; (5) confirm that every approved capability
> remains traceable; (6) present the final requirements approval checklist. Avoid another
> full document rewrite unless necessary.
>
> Keep D-19 as a separate pending decision and present it after the requirements review.
> No paid services, remote repository publication, application implementation or final
> architecture decisions are authorized. Do not mark the requirements Approved until I
> explicitly approve them.

**How this is classified.** Everything quoted above is OWNER-CONFIRMED. The readings in
the third column are the main session's and are **not** decisions; each is carried into
the requirements as an assumption for the owner to see at the final review.

| Item | What is now decided (OC) | Reading or gap that is not decided |
|---|---|---|
| Version control | Local Git repository, baseline commit, no remote. Incremental changes; material differences reported. | The commit identity was set for this repository only, from the computer's account name and the owner's email. |
| Q-016 | Same-day scheduled pickup during operating hours is in full Stage A, after the minimum demonstration. Future-date ordering and submission while closed are deferred. | With several operating periods in a day: whether an order placed in one period may be scheduled for a later period the same day. |
| Q-017 | Staff review is a recorded condition of acceptance, with no separate status. An explicit way to declare allergies; keyword and AI detection supplementary; verbatim; never silently truncated; over the limit, submission is prevented until resolved or referred to staff; the AI never removes a declaration and never guarantees safety; staff explicitly review before acceptance. | What "referred to staff" means when Stage A has no staff channel; the limit's value; whether a supplementary detection adds a declaration by itself or prompts the customer. |
| Q-018 | Five-minute notification (provisional): not accepted, preparation unconfirmed, contact the restaurant if necessary; an accessible contact option; nothing accepted or rejected automatically in Stage A; a bounded policy for unacknowledged orders and dashboard outages before a live pilot. | What the contact option is for a fictional restaurant. The bounded policy is Stage C work (D-4). |
| Q-019 | Boundaries accepted, including A0. Integrity tests accompany the functionality; A5 consolidates and expands; a violation blocks acceptance until corrected and regression-tested; previously accepted milestones are reassessed; fifty is a minimum. A3 can start with a mock AI provider; real-model evaluation needs separate authorisation when a paid service is needed. | What A3's acceptance means while only the mock provider has run; which earlier milestones are "relevant" to a violation. |
| Assumptions | The remaining applicable assumptions are accepted, with the fourteen amendments quoted. | "Configurable" in Stage A is read as changeable by the founder without a screen (A-22, accepted). "Isolated demonstration" needs a definition that still allows the volunteer trial. "Accommodate tablet-sized screens" is a layout constraint, not a tested device. The constraints "avoid decisions that would prevent…" and "preserve the ability to support…" are read as limits on design, with nothing built for them, in line with "do not add new infrastructure or production capabilities merely to accommodate hypothetical future requirements". |
| "Tracy demo" | The demonstration uses a tax rate of 8.25%. | Read as the demonstration restaurant being set in Tracy, California (brief section 4 names Tracy as the target area). |
| Evaluation | The 12-order trial is exploratory; counts as well as percentages; not definitive evidence. | Whether E-3's 15% figure remains a pass mark for the trial, or is only reported. |
| Effort | A0–A3 is 145–230 hours on the figures given; two estimates with assumptions; earlier end-to-end demonstration opportunities. | The estimates remain the main session's ESTIMATE. |
| Authorisation | No paid services, remote publication, implementation or final architecture decisions. D-19 stays pending. The requirements are not Approved. | None. |

### Owner's answers to the five final-review questions (2026-12-13)

Given after the final review was presented (verification result, remaining
contradictions, material changes, new assumptions, traceability, the two effort estimates
and the approval checklist) with five questions and a recommendation for each. The
requirements document is **not** approved by this answer.

The questions as put to the owner, with the recommendation beside each:

| # | Question | Recommendation |
|---|---|---|
| 1 | How is A3 accepted while only the mock provider exists? | Two parts: mechanism on the mock (lets A4 begin), then real-model evaluation after your authorisation |
| 2 | What does "isolated demonstration" require for the volunteer trial? | Your own devices, in person. Nothing to build or host; the draft currently allows access you give personally, so this is one small edit |
| 3 | Allergy details: one declaration per order up to 500 characters; over the limit the order cannot be submitted online; ingredient questions get the referral? | Accept all three. The second narrows your "or referred to staff" to "shown the restaurant's number" |
| 4 | Does "one Chrome laptop" cover the diner site too? | No: keep the iPhone check for the diner site, since diners order on phones |
| 5 | Accept the other new assumptions as written, including the trial's 15% not being a pass mark and later-period pickup after a cutoff? | Yes |

The owner's answer, in full:

> Accept all five

**How this is classified.** OWNER-CONFIRMED: each of the five recommendations as worded
above. Recorded in requirements section 11.2 (A-43 to A-69) and in Q-021. Not decided by
this answer: approval of the requirements document, D-19, any paid service, any
architecture decision.

### Owner's approval of the Stage A requirements (2026-12-13)

Given after the five answers above had been applied and the document presented for
approval. The question as put to the owner: "Do you approve the Stage A requirements in
docs/requirements.md as the baseline?" It was put with these statements: approval sets
the Stage A requirements as the baseline, with the provisional numbers adopted as targets
for Stage A; it does not authorise any paid service, architecture or technology decision,
implementation task, application code, or remote publication; and on approval the main
session would mark the document Approved, correct the brief's E-4 definition, update the
document index, present D-19 as a separate decision, and ask for the Q-007 dates.

The owner's answer, in full:

> Approve

**How this is classified.** OWNER-CONFIRMED: approval of `docs/requirements.md` as the
Stage A requirements baseline, and with it the correction of the brief's E-4 definition
(Q-020). Not decided by this answer: D-19; the Q-007 dates; any paid service; any
architecture or technology decision; any implementation; any production or real-world
action.

### Owner's decisions on D-19, Q-007 and the start of Stage A design (2026-12-13)

Given after the requirements were approved, in answer to three recommendations put by the
main session: D-19 option 3 with Step 1 only for now; the Q-007 dates as proposed; and
starting the Stage A design drafts. The owner's message, in full:

> I accept all three recommendations with the following
> directions.
>
> 1. D-19 — VOICE FEASIBILITY
>
> Approve Option 3, Step 1 only.
>
> Run Step 1 alongside Stage A design where practical.
> Step 2 remains pending separate approval after the real-model
> typed conversation evaluation has passed.
>
> Prepare an experiment plan covering:
>
> - Indian dish-name recognition.
> - Similar-sounding menu items.
> - Different English accents, including Indian accents.
> - Quantities and modifiers.
> - Customer corrections.
> - Background noise.
> - Natural speech, hesitation and interruptions.
> - Telephone-quality audio.
> - Estimated conversation duration.
> - Estimated cost per minute and completed order.
>
> Distinguish between transcription accuracy, menu-item
> recognition accuracy and complete-order accuracy.
>
> Define the test dataset, scoring method, success criteria,
> failure criteria and limitations before execution.
>
> Avoid drawing conclusions about end-to-end voice ordering
> from isolated speech recognition tests.
>
> Evaluate the relevance of three architectural approaches:
>
> - Managed voice AI assistants.
> - Native speech-to-speech models with function calling.
> - Separate STT, LLM and TTS pipelines.
>
> Consider Telnyx, OpenAI Realtime and Gemini Live among
> the candidates.
>
> Do not implement production voice infrastructure.
>
> The proposed Step 1 budget is not spending authorization.
> Present named providers, current pricing, data-handling
> terms and expected expenditure before using paid services.
>
> Resolve applicable recording, consent and data-handling
> questions before collecting volunteer recordings or
> transmitting audio to external providers.
>
> 2. Q-007 — LEGAL CONSULTATION
>
> Accept the proposed timeline.
>
> - January 15, 2027: budget and consultation scope.
> - January 31, 2027: question pack and lawyer selection.
> - February 28, 2027: consultation completed, or earlier
>   if pilot discussions require it.
> - Within two weeks after consultation: review the pilot
>   outline and close resolved questions.
>
> Include Q-003 in the consultation scope and evaluate
> including Q-006 if commercially reasonable.
>
> Bring forward any recording-related questions that affect
> the voice feasibility experiment.
>
> No legal expenditure or external communication is
> authorized by this decision.
>
> 3. STAGE A DESIGN
>
> Authorize the preparation of Stage A design drafts.
>
> Cover the complete Stage A architecture at a high level
> and the first end-to-end implementation slice in detail.
>
> The first slice should demonstrate:
>
> Menu → Cart → Validation → Order submission →
> Restaurant dashboard → Staff acknowledgement.
>
> Prepare the following design documents in a logical order:
>
> - System architecture.
> - Component responsibilities and boundaries.
> - Data model and state machines.
> - API contracts.
> - AI conversation and tool-calling design.
> - Order integrity and concurrency design.
> - Error handling and recovery.
> - Security and data-handling design.
> - Testing and evaluation strategy.
> - Local development and future deployment approach.
>
> Keep documentation proportional to Stage A.
>
> ARCHITECTURE PRINCIPLES
>
> Evaluate a modular monolith with a shared deterministic
> ordering engine and channel-specific adapters as a candidate.
>
> All future ordering channels should be capable of using
> the same underlying business rules.
>
> AI must interpret customer intent, while deterministic
> application logic controls prices, availability, validation,
> order creation and state transitions.
>
> Avoid premature microservices, distributed infrastructure,
> unnecessary abstraction and speculative future features.
>
> Preserve the approved Stage A isolation requirements.
>
> TECHNOLOGY EVALUATION
>
> My preferred technologies for evaluation include:
>
> - Python and FastAPI
> - PostgreSQL
> - Native SQL and asyncpg
> - Pydantic
> - Next.js and TypeScript
> - Native AI function calling
> - LangGraph where justified
> - Rust where justified
> - Firebase Authentication
> - Google Cloud
> - Docker
> - Terraform
> - OpenTelemetry
> - Telnyx
> - OpenAI and Gemini
>
> These are candidates, not approved technology decisions.
>
> Challenge my preferences when simpler or commercially
> stronger alternatives exist.
>
> For every significant architectural decision, provide:
>
> - Decision and problem being solved.
> - Recommended approach.
> - Simpler alternative.
> - Other credible alternatives.
> - Advantages and disadvantages.
> - Development and operational complexity.
> - Estimated costs.
> - Learning value.
> - Vendor lock-in and reversibility.
> - Consequences for future voice and messaging channels.
> - Recommendation and justification.
>
> My learning objectives include AI engineering, software
> engineering, cloud engineering, platform engineering
> and SRE.
>
> Learning value may influence a decision when the competing
> alternatives are independently reasonable.
>
> EXPLAIN AS WE PROGRESS
>
> I am building this product both as a commercial business
> and as a practical engineering learning project.
>
> For major design decisions, explain:
>
> - What problem the technology solves.
> - How it works.
> - Why it is appropriate here.
> - What would happen without it.
> - When we would outgrow the simpler solution.
>
> Use diagrams and concrete restaurant-ordering examples
> where helpful.
>
> WORKFLOW
>
> Begin with the system architecture and proposed technology
> decision records.
>
> Present related decisions in manageable groups for review.
> Avoid producing every detailed design document before
> the foundational architectural decisions are accepted.
>
> Preserve the approved requirements baseline.
>
> No paid services, application implementation, production
> infrastructure, remote repository publication or final
> technology decisions are authorized at this stage.

**How this is classified.**

| Item | What the owner decided (OWNER-CONFIRMED) | Not decided |
|---|---|---|
| D-19 | Option 3, Step 1 only, alongside Stage A design where practical. An experiment plan is prepared first, covering the ten listed topics, with dataset, scoring, success and failure criteria and limitations defined before execution. | Step 2 — pending separate approval after the real-model typed-conversation evaluation has passed. Any spending: the Step 1 budget is not a spending authorisation. Any voice architecture or supplier. Collection of recordings or sending audio to a provider, until the recording, consent and data-handling questions are resolved. |
| Q-007 | The timeline: 2027-01-15, 2027-01-31, 2027-02-28 (or earlier if pilot discussions require it), then within two weeks. Q-003 is in the consultation's scope; Q-006 is to be evaluated for inclusion if commercially reasonable; recording-related questions that affect the voice experiment are brought forward. | Any legal expenditure or external communication. The budget ceiling. The choice of lawyer. |
| Stage A design | Preparation of design drafts is authorised: the whole of Stage A at a high level, the first slice (menu → cart → validation → order submission → restaurant dashboard → staff acknowledgement) in detail, beginning with the system architecture and proposed decision records, presented in manageable groups. The architecture principles and the eleven items every significant decision record provides. | Every technology: the listed technologies are "candidates, not approved technology decisions". Any paid service, application implementation, production infrastructure, remote repository publication or final technology decision. |

### Owner's decisions on ADR-0002 to ADR-0006, and directions for the next pass (2026-12-13)

Given in answer to the first two decision groups put by the main session: ADR-0002
(group 1) and ADR-0003 to ADR-0006 (group 2), with the voice experiment plan summarised
beside them. The owner's message, in full (the final "z" is read as a slip of the keys):

> I accept ADR-0002, ADR-0003, ADR-0005 and ADR-0006.
>
> I request a revision to ADR-0004.
>
> ADR-0002 — ACCEPTED
>
> Approve the modular monolith with a shared deterministic
> ordering engine and thin channel adapters.
>
> Maintain enforceable architectural boundaries.
>
> Ensure the subsequent design addresses:
>
> - Idempotent order submission.
> - Database-enforced uniqueness.
> - Transaction boundaries.
> - Concurrent order modifications.
> - Duplicate requests and retries.
> - Confirmation tied to the exact cart version.
> - Separation of AI interpretation from business decisions.
>
> All ordering channels must use the same authoritative
> business rules.
>
> ADR-0003 — ACCEPTED
>
> Python 3.14, FastAPI and Pydantic v2.
>
> Python is my preferred backend language and aligns with
> my existing experience and AI engineering objectives.
>
> Evaluate uv, pytest, Ruff and a static type checker during
> the development tooling decisions.
>
> Verify compatibility of all selected dependencies.
>
> ADR-0004 — REVISION REQUESTED
>
> Accept PostgreSQL 18 as the database.
>
> My preference is to run PostgreSQL through Docker Compose
> during Stage A, while keeping FastAPI and frontend
> development tooling running locally.
>
> The reasons are:
>
> - Reproducible development environments.
> - Database isolation and recreation.
> - Integration testing.
> - Future CI compatibility.
> - My platform and cloud engineering learning objectives.
>
> Address the isolation requirement by explicitly binding
> the published database port to localhost, using a current
> Docker version and verifying network isolation.
>
> Do not expose PostgreSQL to the iPhone, local network
> or public internet.
>
> Use persistent storage for development data and a separate
> isolated testing database.
>
> Do not containerize the entire application unless a
> specific requirement justifies it.
>
> Revise ADR-0004 and identify any remaining material
> disadvantages before marking it Accepted.
>
> ADR-0005 — ACCEPTED
>
> Native SQL through asyncpg, with dbmate for migrations.
>
> Preserve explicit SQL, parameterized queries, clear
> transaction ownership and version-controlled migrations.
>
> Include migration testing and database initialization
> in the subsequent design.
>
> ADR-0006 — ACCEPTED
>
> React, TypeScript and Vite.
>
> Serve the built frontend through FastAPI for Stage A.
>
> Keep public marketing websites and future SEO requirements
> outside the current frontend decision.
>
> Ensure the diner interface is mobile-first and the staff
> dashboard is suitable for laptops and tablets.
>
> IPHONE TESTING
>
> Do not assume that an iPhone hotspot alone guarantees
> network isolation.
>
> Document how NFR-033 will be enforced and verified during
> testing on my own iPhone.
>
> VOICE EXPERIMENT
>
> Keep the existing Step 1 experiment separate from these
> architecture decisions.
>
> Reconsider the statement that OpenAI Realtime and Gemini
> Live cannot be evaluated using prerecorded audio.
>
> Distinguish traditional transcription evaluation from
> native audio understanding and end-to-end voice ordering.
>
> Evaluate whether the same consented recordings could
> support an optional future native audio benchmark.
>
> Do not expand the approved experiment scope, collect
> recordings or incur expenditure without authorization.
>
> NEXT STEPS
>
> Record the accepted ADRs, revise ADR-0004 and proceed
> with the Group 3 decision proposals.
>
> Before finalizing the data model, present the decision
> on single-restaurant versus multi-restaurant architecture.
>
> Evaluate these alternatives:
>
> 1. Strictly single-restaurant architecture.
> 2. Single-restaurant operation with restaurant-aware
>    data structures.
> 3. Full multi-tenant SaaS architecture.
>
> Compare implementation effort, data isolation, future
> migration costs, operational complexity and commercial
> scalability.
>
> My current preference is option 2, subject to your
> independent assessment.
>
> Continue explaining significant engineering decisions
> with practical restaurant-ordering examples.
>
> No implementation, paid services, external deployment
> or remote repository publication is authorized.z

**How this is classified.**

| Item | What the owner decided (OWNER-CONFIRMED) | Not decided |
|---|---|---|
| ADR-0002 | **Accepted.** One application with a shared deterministic ordering engine and thin channel adapters; the boundaries stay enforceable; every ordering channel uses the same authoritative business rules. The design that follows must address seven named points: idempotent order submission, database-enforced uniqueness, transaction boundaries, concurrent order modifications, duplicate requests and retries, confirmation tied to the exact cart version, and separation of AI interpretation from business decisions. | How each of the seven is met — the Group 3 proposals and the documents after them. |
| ADR-0003 | **Accepted.** Python 3.14, FastAPI and Pydantic 2. "Python is my preferred backend language and aligns with my existing experience" settles the assumption the record rested on (architecture AS-4). | The development tools: uv, pytest, Ruff and a static type checker are to be *evaluated* in the tooling decisions, and the compatibility of every selected dependency verified. |
| ADR-0004 | PostgreSQL 18 is the database. | **The record itself is not accepted.** The owner prefers PostgreSQL run through Docker Compose in Stage A, with the application and the front-end tooling run locally, on stated conditions: the published port bound to localhost; a current Docker version; isolation verified; never exposed to the iPhone, the local network or the internet; persistent storage for development data; a separate isolated test database; the whole application not put in containers unless a requirement justifies it. The record is revised, and any remaining material disadvantages identified, before it can be marked Accepted. |
| ADR-0005 | **Accepted.** Native SQL through asyncpg; dbmate for migrations. Explicit SQL, parameterised queries, clear transaction ownership and version-controlled migrations are kept; migration testing and database initialisation are part of the design that follows. | — |
| ADR-0006 | **Accepted.** React, TypeScript and Vite, the built front end served by FastAPI in Stage A (the record's option A; not Next.js). Public marketing websites and later search-engine requirements are outside this decision. The diner interface is mobile-first; the staff dashboard suits laptops and tablets. | Read with NFR-010: "mobile-first" is the 360-pixel phone width of NFR-010.1, and "tablets" the tablet-sized window of NFR-010.3 — no tablet device or touch operation is tested in Stage A (M-7). A reading, for the owner to correct if more was meant; more would be a change to an approved requirement. |
| iPhone testing | A direction: a hotspot is not to be assumed to give isolation by itself; how NFR-033 is enforced and verified while testing on the owner's own iPhone is to be documented. | The method (architecture AS-2 stays open until the documented procedure is accepted). |
| Voice experiment | Step 1 stays separate from the architecture decisions. The statement that OpenAI Realtime and Gemini Live cannot be evaluated with recorded audio is to be reconsidered; transcription evaluation, native audio understanding and end-to-end voice ordering are to be told apart; whether the same consented recordings could serve an optional later native-audio benchmark is to be evaluated. | Any widening of the approved experiment, any recording, any spending. The plan itself is still a Draft. |
| One restaurant or many (brief D-8) | To be presented before the data model is finalised, as three alternatives — strictly one restaurant; one restaurant with restaurant-aware data structures; full multi-tenant — compared on implementation effort, data isolation, later migration cost, operational complexity and commercial scalability. | **The decision.** "My current preference is option 2, subject to your independent assessment" is a preference, not a decision. |
| Standing limits | "No implementation, paid services, external deployment or remote repository publication is authorized." | — |

### Owner's decisions on ADR-0004 and ADR-0007 to ADR-0011 (2026-12-13)

Given in answer to the revised ADR-0004 and the Group 3 records put by the main session.
The owner's message, in full:

> Accept ADR-0004, ADR-0007, ADR-0008, ADR-0009,
> ADR-0010 and ADR-0011 with the following directions.
>
> ADR-0004:
> Accept PostgreSQL 18 with Docker Compose as proposed.
> Verify database identity and credentials in addition to
> the port before allowing destructive test operations.
> Docker installation and acceptance of its terms remain
> separate actions.
>
> ADR-0007:
> Accept option 2, restaurant-owned records with
> single-restaurant operation.
>
> Record this as an architectural exception justified by
> future commercial scalability and modest implementation
> cost. Do not create another product requirement.
>
> Use restaurant-scoped database constraints where practical
> and retain the second fictional restaurant in tests.
> Defer full multi-tenancy.
>
> ADR-0008 and ADR-0009:
> Accept as proposed.
>
> ADR-0010:
> Accept Server-Sent Events as the preferred implementation.
> Validate background-tab behavior, reconnection, missed
> updates and audible alerts during implementation.
> Do not assume the five-second target is proven.
>
> ADR-0011:
> Accept typed business outcomes while preserving meaningful
> HTTP status codes and structured error responses.
>
> Accept your remaining interpretations as stated.
>
> Update the affected ADRs and stale architecture diagram
> incrementally.
>
> Prepare a concise HANDOFF.md and AGENTS.md for Codex,
> referencing existing documentation without duplicating it.
>
> Include outstanding decisions Q-024 and Q-025, remaining
> design work and the next implementation milestones.
>
> Commit locally and stop.
>
> Do not invoke additional subagents, conduct another
> comprehensive review, generate additional design documents
> or begin implementation.
>
> Keep the final response under 300 words.

**How this is classified (OWNER-CONFIRMED).** ADR-0004, 0007, 0008, 0009, 0010 and 0011
are accepted, each with the direction quoted in its own Acceptance section. ADR-0007 is an
architectural exception to the workflow's traceability rule, with no new requirement. The
readings put to the owner — "concurrent order modifications", "mobile-first … laptops and
tablets", and an order number unique within its restaurant (BR-031) — are accepted as
stated. **Not decided or authorised:** installing Docker or accepting its terms; the
five-second target in a hidden tab (to be validated, not assumed); any implementation.

### Owner's review of the data model draft (2026-12-13)

Given in answer to the first draft of `docs/data-model.md` and five recommendations
(Q-026: order numbers; token fingerprint; over-limit allergy text; three refinements of
ADR-0008's wording; name and phone in the first slice). The owner's message, in full:

> I approve the overall data model direction and agree in principle with all five recommendations. However, keep `docs/data-model.md` in Draft status until the following review and refinements are completed.
> Delegate the database-specific work to the `database-architect` subagent at High effort.
> Required refinements
>
> 1. Dashboard change tracking
>    * Evaluate a dedicated transactional order/dashboard revision counter rather than advancing the menu revision for order deletion.
>    * Ensure that order creation, status changes, deletion and reset operations cannot cause the dashboard to miss changes.
>    * Explain the recommended mechanism and its trade-offs.
> 2. Concurrency and transaction safety
>    * Verify the complete lock acquisition order, including implicit locks introduced by foreign keys and constraints.
>    * Avoid claiming that deadlocks are impossible without sufficient justification.
>    * Specify real PostgreSQL concurrency integration tests for simultaneous confirmations, duplicate requests, menu changes, resets and transaction failures.
> 3. Order status integrity
>    * Evaluate whether illegal backward status transitions can be prevented at the database level.
>    * Compare database-level enforcement with application-level enforcement.
>    * Recommend the simplest reliable approach without unnecessary complexity.
> 4. Complete data model review
> Review the sections that were not previously reviewed line by line:
>    * Menu tables and relationships
>    * Menu change history
>    * Indexes and query patterns
>    * Primary and foreign keys
>    * Unique and check constraints
>    * Nullability and default values
>    * Cascade and deletion behavior
>    * Migration strategy
>    * Database test isolation
>    * AI-records outline and its boundaries
> 5. MVP scope and schema complexity
>    * Classify all 26 tables as first-slice, later-slice or deferred.
>    * Explain why each first-slice table is necessary.
>    * Identify unnecessary abstractions or premature generalizations.
>    * Preserve the approved requirements for order integrity and restaurant-level isolation.
> 6. Security and privacy
>    * Verify the browser-token fingerprinting strategy.
>    * Document allergy-information retention, access and deletion.
>    * Ensure sensitive customer information is excluded from inappropriate application logs and AI traces.
>    * Identify database credential and privilege boundaries.
> 7. ADR consistency
>    * Identify every proposed departure from or refinement to an accepted ADR.
>    * Prepare proposed ADR amendments where necessary.
>    * Do not silently change accepted architectural decisions.
>
> Review process
> After the database architect completes its work, perform an independent review against the accepted ADRs, approved requirements and architecture.
> Distinguish between:
>
> * Blocking defects
> * Non-blocking improvements
> * Assumptions
> * Decisions requiring my approval
>
> Update `docs/data-model.md` and the relevant open questions. Commit the revised draft locally.
> Present the findings, significant changes, remaining risks and decisions requiring my approval.
> Do not begin application development, database implementation or migration creation. Do not mark the data model Approved until I explicitly approve the revised document.
> Keep the other previously recorded open decisions unchanged.

**How this is classified.** OWNER-CONFIRMED: the overall direction of the data model, and
agreement *in principle* with the five recommendations. **Not decided:** approval of the
document — it stays Draft until the owner approves the revised version; the five
recommendations are settled with that approval, not before; every other open decision is
unchanged. Seven refinements are required first, with an independent review by the main
session.

### Owner's approval of the data model (2026-12-13)

Given in answer to the second draft of `docs/data-model.md`, the main session's independent
review, and the question "Do you approve the revised data model with these five
recommendations, or do you want changes first?" The five: the order-revision counter; the
status trigger with a note against ADR-0005, leaving order-copy immutability triggers for
the restricted database role; the whole-price-list history and the removals; keeping the
superuser in Stage A with terse error logging and a lock timeout; one short new ADR for
the refinements of accepted records. The owner's message, in full:

> Approve

**How this is classified.** OWNER-CONFIRMED: `docs/data-model.md` approved; the five
recommendations above; and the five agreed in principle in the previous entry, including
AS-1 option (a). **Not decided by this message:** ADR-0012, which is proposed as a result
and needs its own acceptance; every other open decision.

### Owner's acceptance of ADR-0012 and directions for the security design (2026-12-13)

The owner's message, in full:

> I accept ADR-0012, provided it accurately consolidates
> the previously approved data model decisions.
>
> There is no need to have the software architect
> subagent rewrite it.
>
> Before marking it Accepted, clarify two points:
>
> 1. Confirm whether the previously requested restricted
>    database roles are incorporated into the approved
>    design.
>
>    - postgres: bootstrap and administration
>    - app_migrator: schema ownership and migrations
>    - app_runtime: restricted application operations
>
>    If this remains unresolved, flag it explicitly for
>    the security design and reconcile the relevant ADRs.
>
> 2. Confirm the distinction between menu pricing
>    revisions and dashboard order revisions.
>
>    Unrelated order status changes should not invalidate
>    legitimate customer price confirmations.
>
> If either clarification introduces a material change,
> present it for approval instead of silently changing
> an accepted decision.
>
> I confirm the revised design sequence.
>
> Security and data protection design will precede
> API contract design.
>
> I have switched to High reasoning effort.
>
> SECURITY AND DATA PROTECTION DESIGN
>
> Authorize the security specialist subagent for this
> specific task, if available in the project.
>
> Prepare docs/security.md as a Draft.
>
> Cover the following:
>
> - Stage A security boundaries and threat model.
> - Local development and demonstration isolation.
> - Docker and PostgreSQL network isolation.
> - Database roles and least-privilege permissions.
> - Browser session identity and cookie security.
> - Order tracking and unauthorized order access.
> - Restaurant data separation.
> - Input validation and API protection.
> - Customer information and allergy declaration privacy.
> - Logging, redaction and exception handling.
> - Data retention and deletion.
> - Secrets and environment configuration.
> - AI provider data exposure and privacy.
> - AI tool authorization and prompt injection resistance.
> - Dashboard access and operational safeguards.
> - iPhone testing isolation.
> - Database timeouts and transaction recovery.
> - Security testing and acceptance criteria.
>
> Separate the recommendations into:
>
> 1. Mandatory for isolated Stage A.
> 2. Mandatory before any external pilot.
> 3. Future production and multi-restaurant requirements.
>
> Avoid introducing enterprise security infrastructure
> that Stage A does not require.
>
> Preserve the approved requirements, data model and ADRs.
>
> Explain significant security decisions, trade-offs
> and simpler alternatives for my learning objectives.
>
> The main session should perform one focused review
> of the security design against existing decisions.
>
> Do not invoke additional subagents.
>
> Keep the document in Draft until my approval.
>
> No application implementation, dependency installation,
> paid services or infrastructure deployment is authorized.

**How this is classified.** OWNER-CONFIRMED: ADR-0012 accepted, conditional on two
clarifications (both made in its Acceptance section; neither changed its text); the
revised design sequence, with security before API contracts; the scope of
`docs/security.md`. **Recorded as open, not decided:** the three database roles
(`postgres`, `app_migrator`, `app_runtime`). No earlier request for them is recorded in
this log or in any document, and the data model approved earlier the same day keeps the
single superuser in Stage A (DM-15, option (a)). The two cannot both hold: Q-027.
**Note:** the project has no security specialist subagent; the main session wrote the
security design itself and invoked no subagent.

### Owner's approval of the security design, and the three database roles (2026-12-13)

Given in answer to the draft of `docs/security.md` and its four recommendations (SD-1 to
SD-4; Q-027). The owner's message, in full:

> I approve the Stage A security and data protection
> design with all four recommendations.
>
> 1. DATABASE ROLES — Q-027
>
> Approve the introduction of three database roles
> from the foundations milestone:
>
> - postgres: bootstrap and administration.
> - app_migrator: schema ownership and migrations.
> - app_runtime: restricted application operations.
>
> Record ADR-0013 and update the affected sections of
> the approved data model through the established
> change-control process.
>
> The application runtime must not own the schema,
> have superuser privileges or have permission to
> modify immutable historical order data.
>
> Preserve legitimate order status transitions.
>
> Separate bootstrap, migration and runtime credentials.
> The FastAPI process should receive only its required
> runtime credentials.
>
> Keep credentials outside version control.
>
> Document the limitations of local credential isolation
> without introducing unnecessary secret-management
> infrastructure during Stage A.
>
> 2. START-UP ISOLATION
>
> Approve listening-address verification in ordinary
> mode and phone-check mode.
>
> The application must fail closed when required
> isolation checks fail.
>
> 3. DATABASE TIMEOUTS
>
> Approve the following provisional application settings:
>
> - lock_timeout: 5 seconds
> - statement_timeout: 10 seconds
> - idle_in_transaction_session_timeout: 15 seconds
>
> Validate these during implementation.
>
> Ensure appropriate transaction rollback, connection
> pool recovery and safe retry behavior.
>
> Keep migration timeout settings separate.
>
> 4. SECURITY TEST RECORDS
>
> Approve the proposed security test records for each
> milestone.
>
> Include verification of:
>
> - Database privilege restrictions.
> - Immutable order data protection.
> - Restaurant data scoping.
> - Network isolation.
> - Browser session ownership.
> - Sensitive information in logs.
> - Database timeout recovery.
> - AI tool authorization when applicable.
>
> Keep records concise and reference automated test
> results wherever possible.
>
> APPROVAL AND NEXT STEPS
>
> Mark the security design Approved after incorporating
> these directions, provided no new material conflict
> is discovered.
>
> Update the affected ADRs, data model, architecture,
> open questions and handoff documentation incrementally.
>
> Commit the changes locally.
>
> Proceed to API contract design at Medium effort.
>
> Use the existing main session for API design.
> No additional subagent is required at this stage.
>
> Preserve the approved architecture, database and
> security decisions.
>
> Do not begin application implementation.
>
> Avoid unnecessary document rewrites and repeated reviews.

**How this is classified.** OWNER-CONFIRMED: `docs/security.md` approved with SD-1 to SD-4;
three database roles from the foundations milestone (ADR-0013, accepted by this message;
it refines ADR-0004 item 5 and changes `docs/data-model.md` sections 9.5, 9.6 and 10.5);
fail-closed isolation checks; the three provisional timeouts; the security test record.
Next step authorised: API contract design by the main session at Medium effort.
**Earlier the same day** the owner asked for the Git remote to be added and pushed
("add git remote … and push"); later pushes still need the owner's instruction.

### Owner's decisions on the API contract, and the review asked for before approval (2026-12-13)

The owner's message, in full **as received — it ends mid-sentence**:

> I approve all three API contract recommendations:
>
> 1. Make ASAP pickup selection an explicit step in the first slice.
> 2. Adopt the proposed HTTP status code convention, including replacing FastAPI's default validation response.
> 3. Return complete active orders through the staff read endpoint without introducing a separate single-order endpoint.
>
> I also accept the routine decisions regarding the `diner_token` cookie name, seven-day lifetime, one-second tick, five-second disconnected threshold and 16 KB request limit.
> Before marking the API contract Approved, perform a focused review of the following:
>
> * Concurrent order confirmation and database-backed idempotency, including simultaneous requests.
> * Diner session isolation and resource ownership.
> * Cookie security attributes and compatibility with the approved local iPhone testing procedure.
> * Session expiration behavior without affecting existing orders.
> * Live-update disconnection, reconnection and authoritative state recovery.
> * Consistent error response schemas, including authentication, authorization, oversized requests and unexpected failures.
> * Ensure that the core ordering business logic remains independent of browser sessions and HTTP transport, allowing future SMS, WhatsApp, website chat and voice ordering adapters to reuse it.
>
> Do not expand the first-slice scope or implement future-channel functionality.
> Use the relevant existing subagents for focused reviews where appropriate. The security architect should review authentication, authorization and session security; the database architect should review concurrent confirmation and transactional guarantees.
> Check the API contract against the approved requirements, data model, security design and accepted ADRs.
> If the review identifies no material conflicts or unresolved

**How this is classified.** OWNER-CONFIRMED: AP-1, AP-2 and AP-3 of `docs/api.md`; the
five routine values; a focused review on seven points before the contract is marked
Approved, using existing subagents. **Not received:** the end of the last sentence. It
is read as the same condition the owner set for the security design ("Mark … Approved
after incorporating these directions, provided no new material conflict is discovered");
that reading is the main session's and is put back to the owner. **Note:** no security
architect subagent exists in the project; the main session reviewed sessions and
security itself, and the database architect reviewed confirmation and transactions.

### Owner's approval of the API contract; a security-architect subagent; UI/UX design next (2026-12-13)

The owner's message, in full:

> I approve the corrected API contract and both Q-028 recommendations.
>
> 1. Accept one live-update stamp per displayed resource as a clarification of ADR-0010, without creating a new ADR.
> 2. Update the approved data model's command table to explicitly refuse review creation when a cart has already been submitted. Record the clarification in its change log.
> 3. Accept non-idempotent cart additions for Stage A, consistent with ADR-0008.
>
> Ensure the following implementation safeguards are documented:
>
> * Following an ambiguous or lost response to a cart mutation, the frontend must retrieve and display the authoritative cart state. It must not automatically retry the mutation.
> * Omitting the Secure cookie attribute is permitted only in the approved isolated local development and iPhone testing environment. Production deployment must use HTTPS and secure cookies.
> * Safari cookie persistence remains a foundations verification item.
>
> Mark the API contract Approved, resolve Q-028, update the handoff and relevant project records, and commit locally.
> Additionally, establish a dedicated security-architect subagent following the conventions of the existing project subagents. Its responsibilities should include threat modeling, authentication, authorization, session management, secrets, database privileges, dependency security and future integration security.
> Do not reopen approved architectural decisions or repeat completed reviews without a specific material reason.
> After completing the approval and documentation updates, proceed with the UI/UX design and interaction flows for the first approved slice.
> Use the appropriate existing subagents, limit their context to relevant documents, and keep the design aligned with the approved requirements, data model, security design and API contract.
> The UI/UX design should cover:
>
> * Diner menu and item selection
> * Cart management
> * Explicit ASAP pickup selection
> * Order review and confirmation
> * Changed-price and unavailable-item handling
> * Order confirmation and status tracking
> * Staff dashboard and permitted order actions
> * Loading, empty, error, disconnected and reconnection states
> * Mobile Safari usability
> * Accessibility and prevention of accidental duplicate actions
>
> Keep the UI/UX document in Draft until I approve it.
> Do not begin application implementation or push to GitHub.
> Report the completed changes, commit identifiers, unresolved decisions and UI/UX design findings.

**How this is classified.** OWNER-CONFIRMED: `docs/api.md` approved; Q-028's two
recommendations; non-idempotent cart additions accepted for Stage A; three safeguards to
be documented; a `security-architect` subagent to be created; UI/UX design for the first
slice to follow, kept in Draft; no implementation and no push.

### Owner's approval of the UI/UX design; a ux-designer subagent; the architecture review next (2026-12-13)

The owner's message, in full:

> I approve the first-slice UI/UX design, subject to the following refinements.
> UX-1 — Approve with refinement
> Require explicit confirmation for Mark ready and Mark collected.
> Prefer an inline confirmation with a clear Cancel option. Do not require staff to complete confirmation within a short countdown. If the authoritative order state changes while confirmation is displayed, dismiss the stale confirmation and refresh the available actions.
> UX-2 — Conditionally approve
> Keep the disconnected-state indicator in milestone A4 to preserve the approved first-slice boundary.
> Explicitly document that the first slice is suitable only for isolated development, demonstration and verification. A dashboard that cannot distinguish a disconnected state from a quiet operational state must not be used to receive real customer orders.
> Make operational connection visibility a mandatory acceptance criterion before a live restaurant pilot.
> UX-3 — Approve
> Keep pickup selection on the cart screen. The review screen presents the authoritative order review without controls that directly mutate the order.
> Additional verification
> Perform a focused consistency review covering:
>
> * Rapid double tapping and accidental duplicate actions.
> * Lost or ambiguous mutation responses and authoritative state reconciliation.
> * Browser back navigation and restored pages.
> * Accessible confirmation interactions.
> * Mobile Safari layout and touch targets.
> * Dashboard sound activation and feedback.
> * Server error presentation.
> * Concurrent staff actions and stale order state.
>
> Do not introduce additional first-slice features.
> Subagent
> Create a dedicated `ux-designer` subagent using the existing project conventions.
> Its responsibilities should include customer journeys, interaction design, responsive interfaces, accessibility, restaurant dashboard usability and UI acceptance criteria.
> Assign ownership of `docs/ui-design.md` to this subagent. It must work within approved requirements and architectural decisions, and must escalate material conflicts rather than independently changing them.
> Do not repeat the completed design work unless a specific defect is identified.
> Approval and documentation
> After incorporating these decisions and completing the focused consistency review:
>
> * Mark the UI/UX design Approved if no material conflicts remain.
> * Resolve the associated UI/UX decisions.
> * Update the handoff, documentation index and relevant project records.
> * Commit locally.
>
> If a material conflict or new product decision is discovered, leave the affected document in Draft and present the decision to me.
> Next milestone — Software architecture review
> Proceed with a focused cross-document architecture review using the relevant architectural subagents.
> Verify consistency across the approved product brief, Stage A requirements, accepted ADRs, data model, security design, API contract and UI/UX design.
> Review component boundaries, dependency direction, transaction ownership, ordering engine independence, failure handling, deployment isolation and testability.
> Review unresolved Q-024 and Q-025 items and distinguish implementation blockers from deferred decisions. Keep voice and legal questions deferred only where they do not affect the approved slice.
> Do not reopen accepted ADRs without a specific material conflict.
> Keep the architecture document in Draft until I explicitly approve it.
> Do not begin application implementation or push anything to GitHub.
> Report all changes, review findings, commit identifiers, remaining blockers and decisions requiring my approval.

**How this is classified.** OWNER-CONFIRMED: `docs/ui-design.md` approved subject to the
refinements to UX-1 and UX-2 and a focused consistency review; UX-3 as drafted; a
`ux-designer` subagent to own the document; connection visibility mandatory before a
live pilot; a cross-document architecture review to follow, with `docs/architecture.md`
kept in Draft; no implementation and no push.

### Owner's go-ahead for the architecture review (2026-12-14)

After the main session paused before the High-effort review and proposed running
`software-architect`, `database-architect` and `security-architect`, the owner's message,
in full:

> Yes, start review

### Owner's approval of the architecture (2026-12-14)

The owner's message, in full:

> I approve docs/architecture.md with all four Q-029
> recommendations and the following clarifications.
>
> 1. TEST DATABASE CREDENTIALS
>
> Accept storing test credentials in the tools credential
> file, loaded through a tests-only settings object.
>
> The FastAPI application must never load administrative,
> migration or test database credentials.
>
> Preserve the existing database identity and destructive
> operation safeguards.
>
> 2. APP_RUNTIME ROLE
>
> Accept the clarification of ADR-0013.
>
> Explicitly document all authorized processes using
> app_runtime, including approved founder commands and
> the read-only integrity check.
>
> Do not expand application runtime privileges unnecessarily
> to accommodate administrative operations.
>
> If privileged operations require additional permissions,
> keep them outside the application server.
>
> 3. DATABASE CLOCK
>
> Accept relative-time testing for the first implementation
> slice.
>
> Keep the settable clock in its planned later slice.
>
> Ensure tests remain reliable across operating hours,
> midnight and transaction boundaries.
>
> Document the PostgreSQL clock semantics used by the
> ordering engine.
>
> 4. SECURITY AND API ALIGNMENT
>
> Accept the proposed wording corrections.
>
> Maintain the distinction between internal engine faults
> and external HTTP responses.
>
> Preserve structured errors and prevent sensitive database
> exception details from reaching logs or API responses.
>
> Update the credential file references to match ADR-0013.
>
> APPROVAL
>
> Mark the architecture document Approved after incorporating
> these clarifications.
>
> Resolve Q-029 and record the approved phone-check procedure.
>
> Confirm that my development machine is a Mac running macOS.
>
> Docker installation and acceptance of its terms remain
> my separate responsibility.
>
> Preserve all implementation-time verification obligations,
> including:
>
> - Uvicorn socket address verification.
> - Vite proxy Host header behavior.
> - Database transaction and concurrency tests.
> - Security and isolation tests.
> - Hidden dashboard tab behavior.
> - iPhone connectivity and isolation.
>
> Update the affected documentation, index and handoff
> incrementally.
>
> Commit locally. Do not push to GitHub.
>
> No further comprehensive architecture review is needed
> unless a material new conflict is discovered.
>
> NEXT STEP
>
> Present the remaining Stage A0 design activities and
> identify which are prerequisites for the foundations
> implementation task.
>
> Distinguish between:
>
> - Work required before foundations implementation.
> - Work required before A1.
> - Work that can be completed alongside development.
> - Work required before A3.
>
> Prepare a proposed foundations task plan suitable for
> Codex, including scope, dependencies, acceptance criteria,
> testing obligations and completion conditions.
>
> Do not begin application implementation yet.
>
> Keep the response concise and recommend the reasoning
> effort for the next task.

**How this is classified.** OWNER-CONFIRMED: `docs/architecture.md` approved; Q-029
resolved with clarifications; the phone-check procedure approved; the development machine
is a Mac running macOS; Docker remains the owner's own action; every implementation-time
verification obligation stands; a foundations task plan to be proposed; no
implementation and no push.

### Owner's approval of the foundations plan, with continuous integration from the beginning (2026-12-14)

The owner's message, in full:

> I approve the foundations plan with one change to F-1.
>
> F-1 — USE GITHUB ACTIONS FROM THE BEGINNING
>
> Implement both local quality checks and GitHub Actions
> continuous integration.
>
> CI/CD is an important part of my cloud engineering,
> platform engineering and SRE learning objectives.
>
> Use GitHub Actions for:
>
> - Python dependency installation with uv.
> - Ruff linting and formatting checks.
> - Static type checking with mypy.
> - pytest unit and integration tests.
> - PostgreSQL 18 integration testing.
> - Database migration verification.
> - Architecture boundary checks.
> - Security checks.
> - Frontend TypeScript checks, linting and builds
>   when applicable.
>
> Introduce checks incrementally as their corresponding
> components are implemented.
>
> CI REQUIREMENTS
>
> - Use standard Linux runners.
> - Run automatically on pull requests targeting main.
> - Run automatically on pushes to main.
> - Support manual workflow execution.
> - Avoid duplicate workflow runs.
> - Cancel superseded pull request runs.
> - Use dependency caching where appropriate.
> - Apply least-privilege GitHub Actions permissions.
> - Use isolated disposable test databases.
> - Never use local development database credentials.
> - Keep local and CI quality commands consistent.
> - Document checks that require physical Mac or iPhone
>   verification separately.
>
> Use GitHub-hosted runners only for automated testing
> with fictional test data.
>
> Do not deploy the application.
>
> Do not authorize paid GitHub Actions usage.
>
> Before remote execution, verify available included
> usage and spending controls.
>
> Use feature branches and pull requests.
>
> Prepare the proposed branch protection and required
> status-check configuration for my approval.
>
> Do not push directly to main.
> Remote pushes and repository setting changes require
> my explicit authorization.
>
> F-2 — FOUR TASKS
>
> Accept the proposed four-task structure and sequence.
>
> F-3 — IPHONE TESTING
>
> Keep TASK-004 within foundations.
>
> Update TASK-001 to include the initial functioning
> GitHub Actions workflow.
>
> Extend the workflow incrementally through subsequent
> tasks.
>
> Prepare all four task files with scope, dependencies,
> acceptance criteria, testing requirements, definition
> of Done and recommended reasoning effort.
>
> Update HANDOFF.md and AGENTS.md accordingly.
>
> Commit the planning documents locally.
>
> Do not begin implementation yet.
>
> Once ready, provide the initial Codex implementation
> prompt for TASK-001.

**How this is classified.** OWNER-CONFIRMED: the foundations plan approved; F-1 changed
to GitHub Actions from the beginning, with the listed requirements; feature branches and
pull requests, no direct push to `main`; remote pushes and repository settings need
explicit authorisation; no paid usage; F-2 and F-3 as proposed; four task files to be
prepared; no implementation yet. The direction changes `docs/workflow.md` ("every push
to a task branch"; merging), recorded in its change log.

### Owner's decision to use Terraform for cloud infrastructure (2026-12-14)

The owner's message, in full:

> Include Terraform in the restaurant ordering project
> Instructions for Claude at A0
> Record my decision to use Terraform for cloud infrastructure as code. Keep the existing Docker Compose setup for local PostgreSQL and GitHub Actions for continuous integration. Google Cloud remains the preferred candidate until the hosting decision is approved.
> Update the roadmap and HANDOFF.md. In the foundations plan, add a short reference to the future cloud work. Follow the existing decision-record process and preserve accepted records. Keep TASK-001 through TASK-004 independently runnable without Terraform or cloud credentials.
> Cloud work before an external pilot
>
> 1. Propose the smallest deployment that can support the approved pilot. If Google Cloud is selected, evaluate Cloud Run, Cloud SQL for PostgreSQL, Artifact Registry, IAM, Secret Manager and monitoring. Estimate recurring costs before provisioning.
> 2. Plan separate environment state, restricted access, recovery procedures and short-lived GitHub Actions credentials. Keep secrets, state and saved plans out of Git. Use dbmate for application schema migrations.
> 3. When cloud implementation is authorized, place Terraform configurations under `infra/terraform/`. Pin tool and provider versions. Add formatting and validation checks to GitHub Actions when Terraform files exist.
> 4. Generate a plan in a trusted workflow for the intended environment. Review proposed changes, especially replacements and deletions. Require explicit approval before applying the reviewed plan. Verify the deployed service and confirm a follow-up plan shows no unexpected changes.
>
> Scope of this update
> Make documentation changes only and commit locally. Report the changed files and any decision that affects the current four tasks. Leave application code, Terraform installation, workflow execution, cloud spending, provisioning and remote pushes for separate authorization.

**How this is classified.** OWNER-CONFIRMED: Terraform for cloud infrastructure as code
(recorded as ADR-0014, Accepted); Docker Compose and GitHub Actions unchanged; Google
Cloud the preferred candidate, the hosting decision still open; documentation only.
Nothing is authorised: no installation, workflow run, spending, provisioning or push.

### Owner's approval of TASK-001, and decisions on pushes, security checks and the repository (2026-12-14)

The owner's message, in full:

> I approve TASK-001 and the proposed foundations task
> structure, subject to the following decisions.
>
> Q-030 — PUSH AUTHORIZATION
>
> Accept authorization once per task.
>
> Once I explicitly authorize a task branch for pushing,
> subsequent pushes to that same branch are permitted
> until the task is completed.
>
> Opening a pull request requires separate authorization.
>
> Do not push directly to main.
> Do not force push or rewrite shared history.
>
> I will manually merge pull requests after successful
> CI checks and independent code review.
>
> Q-031 — SECURITY CHECKS
>
> Accept the proposed automated security tests,
> secret-file checks and locked dependency installations.
>
> Keep dependency vulnerability scanning and additional
> security tooling recorded as pre-pilot obligations.
>
> Accept the three proposed assumptions regarding
> migration grants, phone-check allow-list behavior
> and loopback access.
>
> Have the security architect verify migration grants
> before TASK-002 becomes Ready, using a focused review.
>
> CODEX ENVIRONMENT
>
> I intend to run Codex locally on my Mac using the
> existing repository.
>
> Verify the actual execution environment and required
> capabilities before relying on Mac-specific checks.
>
> GITHUB REPOSITORY
>
> The repository is currently public, but this is a
> commercial software product.
>
> I prefer a private repository.
>
> Before any push:
>
> - Review the eleven pending commits for sensitive
>   information and confidential business records.
> - Check the consequences of changing repository
>   visibility, including branch protection and CI usage.
> - Present the recommended repository configuration.
>
> Do not change repository visibility, push commits,
> open pull requests or change GitHub settings yet.
>
> TERRAFORM
>
> Record Terraform as the selected infrastructure-as-code
> technology for future cloud infrastructure.
>
> Include it in the roadmap and handoff documents.
>
> Terraform must not become a dependency of the four
> current foundations tasks.
>
> TASK READINESS
>
> Mark TASK-001 Ready if its prerequisites are satisfied.
>
> Keep TASK-002 through TASK-004 in the appropriate
> dependency-controlled status.
>
> Update AGENTS.md and HANDOFF.md as necessary.
>
> Commit documentation changes locally.
>
> Do not begin application implementation.
>
> Provide the exact initial prompt for Codex to implement
> TASK-001, including relevant document references,
> branching instructions, acceptance criteria and
> completion reporting expectations.
>
> Keep the response concise.

**How this is classified.** OWNER-CONFIRMED: TASK-001 approved; push authorisation once
per task, pull requests separately, no force push, the owner merges by hand; Q-031's
security-check scope and three assumptions, with `security-architect` to verify the
migration grants; Codex to run locally on the Mac, its environment verified first; a
private repository preferred, with a review and a recommendation before any push;
Terraform as already recorded in ADR-0014. Nothing remote is authorised.

### Owner's decision on Q-032 and authorisation of TASK-001 for local implementation (2026-12-14)

The owner's message, in full:

> I accept the recommended direction for Q-032.
>
> I want the repository to be public now.
>
> I accept that branch protection will be enforced
> through our development workflow until the GitHub
> plan supports native enforcement.
>
> Before remote CI execution, verify the billing
> controls and read-only workflow permissions.
>
> Do not change repository visibility or GitHub
> settings on my behalf. I will handle those actions.
>
> Record the migration-grant review findings when
> the security architect finishes.
>
> Keep TASK-002 in Draft until its prerequisites
> are satisfied.
>
> TASK-001 is now authorized for local implementation
> by Codex.
>
> Provide the exact TASK-001 implementation prompt
> for Codex, including the relevant task filename,
> branch name, approved scope, verification commands
> and completion reporting requirements.
>
> Do not start implementation yourself.
>
> No push, pull request or remote operation is authorized.
>
> After Codex completes TASK-001, you will independently
> review the Git diff and verification results.
>
> Keep your response concise.

**How this is classified.** OWNER-CONFIRMED: TASK-001 authorised for local implementation
by Codex; no push, pull request or remote operation; the owner alone changes repository
visibility and GitHub settings; billing controls and read-only workflow permissions are
verified before any remote CI run; TASK-002 stays Draft; the main session reviews
TASK-001's diff and results independently. **Not clear — put back to the owner:** the
message accepts "the recommended direction for Q-032", which was a *private* repository
on the free plan, and accepts workflow-enforced branch protection, which is the
consequence of private; but it also says "I want the repository to be public now".

### Owner's final decision on repository visibility, and authorisation to push the planning commits (2026-12-14)

The owner's message, in full:

> Clarification for Q-032:
>
> My final decision is to keep the GitHub repository PUBLIC
> for now. This supersedes my earlier preference for a
> private repository.
>
> Use GitHub Free with standard GitHub Actions runners
> and native branch protection.
>
> I approve the following branch protection configuration
> in principle:
>
> - Require pull requests before merging into main.
> - Require the checks status once CI is operational.
> - Require branches to be up to date.
> - Zero mandatory approving reviewers.
> - Disable force pushes and branch deletion.
> - I will merge pull requests manually.
>
> Record Q-032 as resolved regarding repository visibility.
>
> I authorize pushing the pending documentation and
> planning commits through a dedicated branch named:
>
> docs/a0-foundations-baseline
>
> Before pushing, verify the remote, review all outgoing
> commits for sensitive information and confirm the
> no-paid-usage requirements.
>
> If sensitive information is found, stop before publishing
> and report it.
>
> Do not push directly to main or force push.
> Do not change repository settings without separate approval.
>
> After pushing, provide the branch URL and request
> authorization to create the pull request.
>
> TASK-001 remains authorized for local implementation
> by Codex.
>
> Do not begin implementation yourself.
>
> Provide the final TASK-001 starting prompt for Codex.

**How this is classified.** OWNER-CONFIRMED: the repository stays public for now, on
GitHub Free with standard runners and native branch protection; the branch protection
configuration approved in principle (applying it is a setting change and needs separate
approval); the pending documentation and planning commits may be pushed on the branch
`docs/a0-foundations-baseline`, after the stated checks; no push to `main`, no force
push; a pull request needs separate authorisation; TASK-001 remains authorised for local
implementation by Codex.

### Owner asks for research on four live-call architectures (2026-12-14)

The owner's message, in full:

> research using different architecture for live calls , telnyx managed one, using telnyg and gemini ai, telnyx managed chatgpt live , telnyx to chatgpt

**How this is classified.** A research request, answered in chat from the suppliers'
published pages. It decides nothing: no architecture is chosen, no account, expenditure
or recording is authorised (D-19), and `docs/voice-feasibility-plan.md` is unchanged.

### Owner requests the independent review of TASK-001 and approves a bootstrap exception in principle (2026-12-14)

The owner's message, in full:

> Codex has completed the local implementation of TASK-001.
>
> Branch:
> task/TASK-001-project-skeleton-and-quality-checks
>
> Commit:
> 87455ff0957ad7a9f8cc19b1292666225f6619c5
>
> Status: In Progress.
>
> All seven local verification commands passed from a
> fresh local clone.
>
> 15 of 18 acceptance criteria are reported as met.
> AC-11, AC-13 and AC-17 await remote verification.
>
> Perform an independent pre-merge code review of
> TASK-001 against the approved task specification,
> architecture, security design and relevant ADRs.
>
> Review the complete Git diff against main.
>
> Use the project's code-reviewer subagent if available.
> I authorize that specific subagent for this review.
>
> Review the following:
>
> 1. Project structure and maintainability.
> 2. Python and frontend dependency management.
> 3. Dependency version compatibility and lock files.
> 4. Import boundary enforcement.
> 5. Quality check effectiveness and negative fixtures.
> 6. Test quality and meaningful coverage.
> 7. GitHub Actions workflow correctness and security.
> 8. Credential-file handling and accidental disclosure.
> 9. Compliance with all 18 acceptance criteria.
> 10. Unnecessary complexity and implementation defects.
>
> Independently verify local checks where practical.
>
> Codex identified a specification issue concerning
> GitHub workflow_dispatch requiring the workflow to
> exist on the default branch.
>
> I approve in principle a one-time bootstrap exception
> for TASK-001.
>
> Define which acceptance criteria must pass before
> merging and which require post-merge verification.
>
> Preserve all acceptance criteria. Do not declare
> untested criteria passed.
>
> Classify findings as:
>
> - Blocking
> - Major
> - Minor
> - Suggestions
>
> Provide file references, reasoning and actionable
> instructions for Codex to address each finding.
>
> Do not modify application code.
> Do not push or create a pull request.
> Do not merge anything.
> Do not begin TASK-002.
>
> Provide a concise review report and your recommendation
> on whether the implementation is ready for remote CI.

**How this is classified.** OWNER-CONFIRMED: the `code-reviewer` subagent is authorised
for this review; a one-time bootstrap exception for TASK-001 is approved in principle
(which criteria are verified before the merge and which after it is to be defined, with
every criterion preserved); no push, pull request, merge or TASK-002 work is authorised.

### Owner requests the re-review of TASK-001, then confirms the bootstrap sequence and authorises the QA review (2026-12-14)

The owner's messages, in full:

> Codex has completed the requested corrections.
>
> Perform a focused re-review of the current task.
>
> Compare the latest commit against the previously
> reviewed commit.
>
> Verify each previous finding by its ID.
>
> Classify each finding as:
>
> - Resolved
> - Partially resolved
> - Unresolved
> - Unverified
>
> Check for regressions introduced by the corrections.
>
> Run relevant verification checks.
>
> Avoid repeating the entire original review unless
> the changes materially affect other components.
>
> Do not modify code, commit, push or merge.
>
> Provide the updated review verdict and generate
> a Codex correction prompt only if additional
> changes are necessary.

Then, asked "Do you confirm the bootstrap sequence, and do you authorise the QA review?":

> Yes, both

**How this is classified.** OWNER-CONFIRMED: the first-run sequence in TASK-001 (which
evidence is gathered before the push, before the merge and after it); the `qa-reviewer`
subagent is authorised for TASK-001's QA review. Not authorised: any push, pull request
or merge of the task branch.

### Owner reports Codex's fixes for QA-1 and QA-2 (2026-12-14)

The owner's message, in full:

> QA-1 and QA-2 are fixed and committed locally.
>
> * QA-1: Added named rejection tests for bracket-form secrets and connection URLs containing credentials. The workflow remains unchanged.
> * QA-2: Added an offline transitive dependency test that verifies uv’s own refusal without installing packages or rewriting the lock.
>
> All seven commands passed in a fresh offline clone. 78 integration tests and 2 unit tests passed.

**How this is classified.** A report of Codex's work, not a decision. The claims were
checked by the two delta reviews, not taken as evidence.

### Owner authorises pushing the TASK-001 branch (2026-12-14)

Asked "Do you authorise pushing the task branch task/TASK-001-project-skeleton-and-quality-checks to GitHub?", the owner answered, in full:

> Yes, push it

**How this is classified.** OWNER-CONFIRMED: pushing `task/TASK-001-project-skeleton-and-quality-checks`,
which under the workflow covers later pushes to that same branch until the task is
complete. Not authorised by this: opening the pull request, any repository setting, any merge.

### Owner authorises the TASK-001 pull request (2026-12-14)

Asked "Do you authorise opening the pull request from task/TASK-001-project-skeleton-and-quality-checks into main?", the owner answered, in full:

> Yes, open it

**How this is classified.** OWNER-CONFIRMED: opening pull request 2. The owner merged it
by hand the same day.

### Owner asks for TASK-001's evidence check, its status, the asyncpg decision and TASK-002 `Ready` (2026-12-14)

> needs to verify the recorded evidence, complete TASK-001's formal status transition, resolve the asyncpg typing decision and mark TASK-002 Ready.

**How this is classified.** OWNER-CONFIRMED: TASK-002 is to become `Ready`. Claude's
reading, not the owner's words: "formal status transition" is taken as `Reviewed`,
because `Done` is Codex's to set under the workflow; and the asyncpg decision is taken
as a library choice within the approved stack, recorded in TASK-002 as D-1 with D-2
(the workflow test's password rule) beside it.

### Owner opens the documentation pull request from the app (2026-12-14)

The owner used the app's "Create PR" action for `task/TASK-001-project-skeleton-and-quality-checks`
into `main`. **How this is classified.** OWNER-CONFIRMED: push of that branch and pull
request 3, which the owner then merged.

### Owner asks for an independent code review of the current Codex task (2026-12-14)

> Perform an independent code review of the current
> Codex implementation task.
>
> ROLE
>
> Act as a senior software engineer, software architect
> and independent code reviewer.
>
> Claude owns design and independent review.
> Codex owns implementation and corrections.
> I own final approval and merging.
>
> IDENTIFY THE TASK
>
> Automatically identify:
>
> - Current Git branch.
> - Task ID and corresponding task file.
> - Latest commit SHA.
> - Base branch and implementation diff.
> - Working tree status.
>
> Read AGENTS.md, docs/workflow.md, the applicable task
> file and relevant sections of approved design documents.
>
> Avoid rereading unrelated documentation.
>
> REVIEW SCOPE
>
> Review the complete implementation diff against the
> approved task specification.
>
> Evaluate the following where applicable:
>
> 1. Correctness and business logic.
> 2. Acceptance criteria compliance.
> 3. Architecture and ADR compliance.
> 4. Code quality and readability.
> 5. Separation of responsibilities.
> 6. Security and data protection.
> 7. Database integrity and transactions.
> 8. Concurrency and idempotency.
> 9. Error handling and recovery.
> 10. Performance and resource efficiency.
> 11. Type safety and validation.
> 12. Automated test quality and coverage.
> 13. Dependency management.
> 14. CI/CD configuration.
> 15. Maintainability and unnecessary complexity.
> 16. Regressions and unintended scope changes.
>
> VERIFICATION
>
> Independently verify the implementation.
>
> Run relevant safe local checks where practical.
>
> Do not assume Codex's reported results are correct.
> Distinguish independently verified results from
> reported results.
>
> Check whether the tests actually detect failures.
>
> Verify every acceptance criterion and classify it as:
>
> - Verified
> - Failed
> - Pending remote verification
> - Pending manual verification
> - Unverified
>
> Never mark unexecuted tests as passed.
>
> REVIEW FINDINGS
>
> Classify findings by severity:
>
> BLOCKING — Prevents safe progression.
> MAJOR — Significant correctness, security or
> maintainability issue.
> MINOR — Limited impact improvement.
> SUGGESTION — Optional enhancement.
>
> For every material finding provide:
>
> - Finding ID.
> - Severity.
> - File and line reference.
> - Description.
> - Why it matters.
> - Realistic failure scenario.
> - Recommended correction.
> - Regression test recommendation.
>
> Distinguish actual defects from personal preferences.
>
> Do not invent findings to justify the review.
>
> LEARNING OBJECTIVES
>
> Explain significant engineering findings in practical
> terms so I understand the underlying concepts.
>
> Focus on software engineering, AI engineering,
> database engineering, cloud, platform engineering
> and SRE where relevant.
>
> RESTRICTIONS
>
> - Do not modify implementation code.
> - Do not rewrite approved requirements.
> - Do not expand task scope.
> - Do not commit, push, merge or deploy.
> - Do not change repository settings.
> - Do not change task status.
> - Do not invoke subagents without authorization.
> - Do not perform unrelated comprehensive reviews.
>
> FINAL REPORT
>
> Provide:
>
> 1. Executive summary.
> 2. Acceptance criteria verification.
> 3. Findings ordered by severity.
> 4. Independently executed test results.
> 5. Outstanding verification requirements.
> 6. Important engineering lessons.
> 7. Readiness for remote CI.
> 8. Readiness for merge.
> 9. Readiness to mark the task Done.
>
> Conclude with one of:
>
> - APPROVED
> - APPROVED WITH MINOR FINDINGS
> - CHANGES REQUESTED
> - BLOCKED
>
> If corrections are required, generate a concise,
> ready-to-use prompt for Codex containing the
> specific findings and required fixes.
>
> Keep the review focused and proportional to the task.

Told that the review needed High reasoning effort and offered the reviewer subagent, the owner answered:

> Start in main session

**How this is classified.** OWNER-CONFIRMED: a code review of TASK-002 by the main
session, without a subagent. Result: `reviews/TASK-002-code-review-r1.md`.

### Owner asks for a focused re-review (2026-12-14)

> Codex has completed the requested corrections.
>
> Perform a focused re-review of the current task.
>
> Compare the latest commit against the previously
> reviewed commit.
>
> Verify each previous finding by its ID.
>
> Classify each finding as:
>
> - Resolved
> - Partially resolved
> - Unresolved
> - Unverified
>
> Check for regressions introduced by the corrections.
>
> Run relevant verification checks.
>
> Avoid repeating the entire original review unless
> the changes materially affect other components.
>
> Do not modify code, commit, push or merge.
>
> Provide the updated review verdict and generate
> a Codex correction prompt only if additional
> changes are necessary.

**How this is classified.** OWNER-CONFIRMED. Result: `reviews/TASK-002-code-review-r2.md`.

### Owner authorises the QA and focused reviews of TASK-002 (2026-12-14)

Asked "Do you authorise the qa-reviewer subagent and the code-reviewer subagent (for the two focused reviews) to run on TASK-002 at commit d518116?", the owner answered:

> Yes, run them

**How this is classified.** OWNER-CONFIRMED: those three subagent runs, for that commit.

### Owner approves six changes to the TASK-002 specification (2026-12-14)

Asked "Do you approve the six specification changes above as recommended, for me to write into TASK-002?", the owner answered:

> Yes, approve all

**How this is classified.** OWNER-CONFIRMED: changes C-1 to C-6 in TASK-002
("Specification changes after the first reviews"). Not covered: C-7, which was not one
of the six.

### Owner asks for a second focused re-review of TASK-002 (2026-12-15)

The owner sent the same re-review request as on 2026-12-14 ("Codex has completed the
requested corrections. Perform a focused re-review of the current task. …"), quoted in
full above. Result: `reviews/TASK-002-code-review-r3.md`.

### Owner authorises pushing the TASK-002 branch (2026-12-15)

Asked "Do you approve C-7, authorise pushing the task branch, and accept my check in
place of the three subagent rounds?", and after two clarifying questions, the owner
answered:

> ok push to github

**How this is classified.** OWNER-CONFIRMED: pushing
`task/TASK-002-database-roles-and-migration-pipeline`, which under Q-030 covers later
pushes to that branch until the task is complete. Not covered: opening a pull request,
C-7, and whether the main-session round stands as the delta for the QA and focused
reviews — none of these was answered.

### Owner approves C-7, accepts the round 3 delta, authorises the pull request (2026-12-15)

> approve c-7, round 3 check stands in place of the three subagent delta rounds create pr and verify github actions run

**How this is classified.** OWNER-CONFIRMED: change C-7 in TASK-002;
`reviews/TASK-002-code-review-r3.md` stands as the delta round for the QA review and
both focused reviews at `7a7b744`; opening one pull request from the TASK-002 branch
into `main`. Not covered: merging, which the owner does by hand.

### Owner's direction — a native POS as the next major phase (2026-12-18)

Sent after pull request 4 (TASK-002) was merged. Verbatim:

> I would like to expand our existing restaurant automation platform by adding our own native Restaurant Point of Sale (POS) system in the next development phase.
>
> You already have the project context, architecture, functional requirements, technical documentation and implementation roadmap.
>
> Review all existing documentation and update it to accommodate this new product direction.
>
> IMPORTANT:
> - Do not interrupt or change the current MVP implementation.
> - Add the POS system as the next major phase after the current MVP.
> - Identify any foundational architectural changes we should make now to avoid expensive refactoring later.
> - Reuse existing components wherever possible.
> - Maintain the existing technology stack unless there is a strong technical justification for changing it.
> - Update the documentation only. Do not start implementing the POS yet.
>
> ## 1. Product Vision
>
> Our long-term goal is to provide a comprehensive AI-powered restaurant management platform that includes:
>
> - Native restaurant POS
> - AI phone ordering
> - Website ordering
> - SMS and WhatsApp ordering
> - Kitchen Display System (KDS)
> - Payment processing integration
> - Customer relationship management
> - Loyalty and rewards
> - Digital marketing automation
> - Restaurant analytics
> - Self-service kiosks
> - QR code ordering
>
> Restaurants should be able to use our platform in three ways:
>
> 1. Standalone AI ordering and automation alongside their existing POS.
> 2. Integration with supported third-party POS systems.
> 3. Our complete native POS and restaurant management platform.
>
> Each module should be independently configurable and commercially available through subscription plans.
>
> ## 2. Native POS Functional Requirements
>
> Include the following capabilities in the roadmap.
>
> ### Order Management
> - Touchscreen-optimized cashier interface
> - Dine-in, takeaway, pickup and delivery orders
> - Menu categories, modifiers, variations and combinations
> - Special preparation instructions
> - Hold, retrieve and modify orders
> - Order cancellation and voids
> - Discounts, coupons, taxes, tips and service charges
> - Scheduled orders
> - Real-time item availability
> - Order history and reordering
> - Customer identification through phone number
> - Unified management of orders from every channel
>
> ### Payment Management
> - Cash payments and change calculation
> - Card-present payments
> - Contactless payments
> - Apple Pay and Google Pay
> - Online payments
> - Pay at pickup
> - Split payments and split bills
> - Partial and full refunds
> - Payment reconciliation
> - Tips and gratuities
> - Payment failure recovery
> - Duplicate payment prevention
> - Digital and printed receipts
>
> Use Square Terminal as the initial payment integration candidate.
>
> Design a payment provider abstraction that allows us to support additional providers such as Stripe Terminal and others in the future.
>
> Our platform should own the POS software and order lifecycle while certified payment providers handle sensitive card information.
>
> ### Cash Register Management
> - Opening and closing shifts
> - Opening cash balance
> - Cash drawer operations
> - Cash-in and cash-out transactions
> - Expected versus actual cash balance
> - Cash discrepancies
> - End-of-day reconciliation
> - Shift and employee sales reports
> - Manager approval for sensitive operations
>
> ### Table Management
> - Restaurant floor layout
> - Table availability
> - Table assignment
> - Open tabs
> - Transfer and merge tables
> - Split checks
> - Multiple orders per table
> - Table-level QR ordering
>
> ### Kitchen Management
> - Integrate with our existing or planned KDS
> - Real-time kitchen tickets
> - Kitchen station routing
> - Order preparation timers
> - Order prioritization
> - Item-level preparation status
> - Kitchen ticket printing
> - Order recall and reprinting
> - Preparation time analytics
> - Synchronization across multiple kitchen displays
>
> ### Employee Management
> - Employee PIN login
> - Role-based access control
> - Cashier, server, kitchen staff, manager and owner roles
> - Shift management
> - Manager overrides
> - Employee activity tracking
> - Audit logs
>
> ### Reporting and Analytics
> - Real-time sales dashboard
> - Daily, weekly and monthly reports
> - Sales by channel
> - Sales by payment method
> - Item-level profitability where cost data is available
> - Best-selling items
> - Hourly sales trends
> - Refund and cancellation reports
> - Tax reports
> - Employee performance
> - Cash reconciliation reports
> - Customer purchasing patterns
>
> ## 3. Hardware Strategy
>
> We do not intend to manufacture proprietary hardware initially.
>
> Design a hardware-independent POS platform supporting commercially available equipment.
>
> Evaluate the following:
>
> - Windows touchscreen POS terminals
> - Mini PCs with touchscreen monitors
> - Android tablets
> - Apple iPads
> - Customer-facing secondary displays
> - Square Terminal
> - Epson thermal receipt printers
> - ESC/POS-compatible printers
> - Kitchen impact printers
> - Printer-driven cash drawers
> - Barcode scanners
> - Kitchen display devices
> - Self-service kiosks
>
> Design a hardware integration layer supporting, where applicable:
>
> - USB
> - Ethernet
> - Bluetooth
> - Wi-Fi
> - Local network device discovery
> - Printer status monitoring
> - Print queues and retry mechanisms
> - Cash drawer commands
> - Device registration and pairing
> - Remote device health monitoring
> - Hardware configuration per restaurant location
>
> Evaluate whether we should use:
>
> - Browser-based PWA
> - Tauri with Rust
> - Native Android application
> - Local hardware bridge service
> - Local restaurant server
>
> Compare these approaches and recommend the simplest reliable architecture for our requirements.
>
> Do not introduce unnecessary technologies.
>
> ## 4. Offline-First Architecture
>
> Restaurant operations must continue during internet outages.
>
> Design an offline-capable architecture covering:
>
> - Local menu storage
> - Local order creation
> - Cash transactions
> - Local receipt printing
> - Kitchen communication over LAN
> - Local device synchronization
> - Persistent transaction queues
> - Automatic synchronization when connectivity returns
> - Conflict resolution
> - Duplicate order prevention
> - Idempotent operations
> - Device restart and crash recovery
> - Cloud and local database reconciliation
> - Internet connectivity monitoring
>
> Evaluate SQLite for local persistence.
>
> Clearly distinguish between offline restaurant operations and offline card payments, which depend on payment provider capabilities.
>
> Consider failure scenarios including internet outages, cloud outages, printer failures, payment timeouts, device crashes and power failures.
>
> ## 5. Unified Architecture
>
> The native POS must become another ordering channel within our existing architecture.
>
> All channels should share the same underlying business logic for:
>
> - Menu management
> - Pricing
> - Modifiers
> - Taxes
> - Discounts
> - Item availability
> - Order lifecycle
> - Customer management
> - Payment tracking
> - Kitchen routing
> - Loyalty
> - Reporting
>
> Avoid duplicating business logic between the POS, AI agents, website ordering and other channels.
>
> Design for multi-tenant and multi-location support while keeping initial deployment simple.
>
> Consider future support for multiple registers, multiple kitchen stations and multiple devices operating simultaneously within a restaurant.
>
> ## 6. Security and Reliability
>
> Include requirements for:
>
> - Tenant isolation
> - Device authentication
> - Employee authentication
> - Role-based permissions
> - Payment security and PCI DSS scope
> - Encrypted local storage
> - Secure credential management
> - Financial transaction audit trails
> - Idempotency
> - Backup and disaster recovery
> - Monitoring and alerting
> - Remote application updates
> - Backward-compatible database migrations
>
> ## 7. Development Phases
>
> Break the POS initiative into manageable sub-phases.
>
> Phase A — POS Foundation
> - Required architectural preparation
> - Shared business logic
> - Device management
> - Payment provider abstraction
>
> Phase B — Counter Service POS
> - Touchscreen ordering
> - Cash and card payments
> - Receipt printing
> - Cash drawer
> - Basic reporting
> - KDS integration
> - Shift reconciliation
>
> Phase C — Reliability and Offline Operations
> - Local persistence
> - Offline ordering
> - LAN communication
> - Synchronization
> - Failure recovery
> - Hardware monitoring
>
> Phase D — Full-Service Restaurant POS
> - Table management
> - Split checks
> - Advanced employee management
> - Multiple registers
> - Multiple kitchen stations
>
> Phase E — Advanced Restaurant Management
> - Inventory management
> - Ingredient-level tracking
> - Purchase orders
> - Supplier management
> - Food costing
> - Advanced analytics
> - Self-service kiosks
> - Multi-location management
>
> Adjust these sub-phases based on technical dependencies and the existing roadmap. Include minimum reliability requirements before any production pilot.
>
> ## 8. Documentation Updates
>
> Review and update all relevant existing project documents, including:
>
> - Product vision
> - Business requirements
> - Functional requirements
> - Non-functional requirements
> - System architecture
> - Database schema and ER diagrams
> - API specifications
> - Event-driven workflows
> - Order and payment state machines
> - Infrastructure and deployment architecture
> - Security architecture
> - Hardware integration architecture
> - Offline synchronization design
> - Testing strategy
> - Implementation roadmap
> - Development backlog
> - Architecture decision records
> - Project handover documentation
>
> Create additional documents where necessary and maintain consistency across all existing documents.
>
> Use Mermaid diagrams where appropriate.
>
> ## 9. Expected Deliverables
>
> After reviewing the existing project, provide:
>
> 1. A gap analysis between our current architecture and the proposed POS requirements.
> 2. A list of existing components that can be reused.
> 3. Architectural changes recommended during the current MVP development.
> 4. Changes that can safely wait until the POS phase.
> 5. Updated functional and technical documentation.
> 6. Proposed database entities and schema changes.
> 7. Proposed APIs and event contracts.
> 8. Recommended hardware configurations with estimated costs.
> 9. Offline architecture and synchronization strategy.
> 10. Payment integration strategy.
> 11. A detailed, prioritized implementation backlog with acceptance criteria.
> 12. Realistic development estimates for a solo developer using AI-assisted development.
> 13. Technical risks and mitigation strategies.
> 14. Production readiness criteria for the first restaurant installation.
> 15. A summary of all documents created or modified.
>
> ## 10. Important Engineering Principles
>
> - Preserve the current MVP scope and implementation progress.
> - Prefer a modular monolith initially where appropriate.
> - Avoid premature microservices.
> - Avoid unnecessary infrastructure complexity.
> - Avoid rewriting existing working components.
> - Minimize recurring infrastructure and hardware costs.
> - Avoid vendor lock-in where practical.
> - Prioritize financial correctness and operational reliability.
> - Design for incremental implementation and deployment.
> - Keep future expansion possible without overengineering the current product.
>
> Critically evaluate my proposed requirements. Identify missing features, incorrect assumptions, unnecessary complexity and better alternatives.
>
> Do not blindly accept every suggestion.
>
> First inspect the existing architecture, documentation and available source code. Then update the project documentation directly, preserving existing decisions unless a change is justified.
>
> Do not simply provide recommendations in the chat. Make the actual documentation changes and provide a summary of the changes.
>
> Do not implement POS application code at this stage.

**How this is classified.**

- OWNER-CONFIRMED: the long-term vision as the owner states it — the twelve modules and the three ways a restaurant may use the platform; that the current work is not to be interrupted or changed; that this request is for documentation only and no POS code is to be written; Square Terminal as the first payment *candidate*; no proprietary hardware.
- ASSUMPTION (the owner's, untested): that restaurants want a POS from this product; that modules can be sold separately by subscription; every capability list in sections 2 to 6 of the message. No restaurant has been asked (brief §1: "Nothing is CUSTOMER-VALIDATED").
- Not a decision yet: where the POS sits among Stages A to D and whether the rule that production investment follows customer evidence applies to it; the sub-phase contents, which the owner asked to have adjusted; the client, hardware, offline and payment designs, which the owner asked to have evaluated.
- The request conflicts with the approved brief and with the workflow's stage order: Q-033 and Q-034 in [open-questions.md](open-questions.md). No approved document was changed on account of it.

### Owner accepts the three recommendations for the POS direction (2026-12-18)

Told that the POS documents had not been written, and given three recommendations —
(1) add the POS to the brief as a new "Stage E" after the first live restaurant, planned
now and built only when customer evidence supports it; (2) one Draft document,
`docs/pos-plan.md`, covering all fifteen deliverables at planning depth, with a drafted
change to the brief and proposed decision records for anything worth changing in the MVP
now, other approved documents untouched until each change is approved; (3) written in
the main session at High effort — and asked "Shall I go ahead as recommended, once you
have switched the effort setting to High?", the owner answered:

> Yes, go ahead

**How this is classified.** OWNER-CONFIRMED: Q-033 option 1 and Q-034 option 2, and the
work in the main session. Not covered: the wording of the change to the brief, any
change to another approved document, any decision record, any POS requirement, task or
code, and any purchase — each still needs the owner's approval when it is put forward.

### Owner's payment-processor decisions for the POS phase (2026-12-18)

After the Draft plan was reported, the owner wrote "consider this too" and pasted:

> Update the previously planned Restaurant POS phase with the following
> payment processing decisions.
>
> We have decided to support two primary payment processors:
>
> 1. Square
>    - For restaurants already using Square.
>    - Square Terminal integration.
>    - Online and in-person payments.
>
> 2. Helcim
>    - For restaurants seeking interchange-plus pricing.
>    - Helcim Payment Hardware API integration.
>    - Online payments using HelcimPay.js.
>    - Integration Partner Program and potential revenue sharing.
>
> Architecture requirements:
>
> - Create a provider-independent PaymentProvider interface.
> - Design separate Square and Helcim adapters.
> - Allow payment processor configuration per restaurant/location.
> - Keep order management, POS, KDS, loyalty and reporting independent
>   of payment providers.
> - Support cash, card, contactless payments, tips, split payments,
>   partial refunds, cancellations and reconciliation.
> - Support provider-specific hardware capabilities.
> - Support secure merchant onboarding and credential management.
> - Handle webhooks, idempotency, retries and duplicate payment prevention.
> - Maintain provider-independent payment history.
> - Process refunds through the original payment provider.
> - Track processing fees, effective processing rates and potential
>   platform revenue separately.
> - Allow restaurants to migrate between supported processors without
>   losing historical transaction data.
> - Document hardware replacement and compatibility requirements.
> - Never store raw card information.
>
> Future extensibility:
>
> Design the architecture to accommodate Finix, CardPointe, Stripe
> Terminal and other payment processors without major refactoring.
>
> Consider future embedded payments, white-label payment processing
> and payment revenue-sharing opportunities.
>
> Review the latest official API documentation for Square and Helcim
> before finalizing the technical design. Identify any limitations,
> partner approval requirements and unsupported workflows.
>
> Implementation sequence:
>
> - Current MVP: Continue existing implementation without interruption.
> - POS Phase 1: Payment abstraction layer and Square integration.
> - POS Phase 2: Helcim integration.
> - Future Phase: Embedded payments through Finix or similar providers.
>
> Update all relevant existing documentation, including architecture,
> functional requirements, database schema, API specifications,
> implementation roadmap and architecture decision records.
>
> Preserve the existing technology stack and architectural decisions
> where applicable. Avoid unnecessary complexity for a solo developer.
>
> Do not implement these changes yet. Update the documentation and
> future implementation plan only. Avoid duplicating existing documents.

**How this is classified.** OWNER-CONFIRMED: two primary processors, Square and Helcim; a
provider-independent payment interface with a separate adapter for each; the processor
set per restaurant or location; refunds through the original provider; no raw card data
stored; the sequence — the MVP uninterrupted, then the abstraction with Square, then
Helcim, then embedded payments later; documentation only. Not decided by it, and not
assumed: whose merchant account takes the money (D-1 — the request implies the
restaurant's own); whether the product takes a platform fee or a revenue share (D-7, and
each provider's approval); embedded or white-label payments, which carry legal weight
(Q-006). "Loyalty" appears in one list; the brief's exclusion of loyalty (section 10)
stands. The request to update the approved architecture, requirements, schema, API and
decision records is handled as Q-034 was resolved the same day: in the Draft
[pos-plan.md](pos-plan.md), with changes to approved documents proposed there for the
owner's approval.

### Owner asks for a task-level POS backlog (2026-12-18)

Two earlier messages of the same day — the owner's review of the Stage E plan and the
owner's final clarifications — are recorded word for word in
[pos-plan.md](pos-plan.md) sections 19.5 and 19.6, because each asked that only that
document be updated. This message followed them:

> Using the latest `docs/pos-plan.md`, create a detailed implementation backlog in
> `docs/pos-implementation-backlog.md`.
> Break each phase into small, independently implementable tasks suitable for Codex.
> Every task must include:
>
> * Unique task ID
> * Objective and scope
> * Dependencies
> * Expected files and modules affected
> * Database and API changes
> * Acceptance criteria
> * Required automated tests
> * Failure scenarios and edge cases
> * Estimated implementation hours
> * Definition of done
>
> Preserve all existing architectural decisions. Identify unresolved decisions
> separately. Do not introduce unnecessary scope or duplicate existing functionality.
> Do not implement anything yet. Commit documentation changes locally only. Do not push.

**How this is classified.** A request for a second Draft planning document. It is not an
approval of the plan, of any proposed change to an approved document, or of any task:
the workflow lets Codex implement only `Ready` tasks in `tasks/`, and none is created.
The backlog's entries carry their own identifiers (`PB-…`), not `TASK-###` numbers.
Handled as Q-034 was resolved: a Draft that authorises nothing, with unresolved
decisions listed apart in its section 11. Two points were identified while writing it and
are put to the owner there, not decided: when the store-hub part is built (UD-12), and
two additions that would sit beside ADR-0011 (DR-12).

---

**Product-manager research and analysis — sections 3 to 9.** Written 2026-12-12 by `product-manager`. All sources were checked on 2026-12-12. Nothing
below is a decision. Product statements carry the labels defined at the top of this
file. Evidence carries one of these tags:

| Tag | Meaning |
|---|---|
| **[FETCHED]** | I opened the page and read the figure there. |
| **[SNIPPET]** | The figure appeared in a search-result summary; I did not open the page. Treat as a lead, not a fact. |
| **[INFERENCE]** | My reasoning from the evidence. Not a sourced fact. |

Two cautions that apply throughout. First, most published pricing comparisons in this
market are written by vendors about their competitors; where a source is a competitor I
say so. Second, I am not a lawyer; section 7 lists risks to put to one, not legal advice.

## 3. Competitive landscape

### 3a. Direct online ordering (website cart)

| Player | Price found | Positioning | Evidence |
|---|---|---|---|
| DoorDash Online Ordering | 0% commission, no monthly fee, card processing only; included with every DoorDash marketplace plan | "Commission-free" direct ordering for restaurants that already have a DoorDash store | [FETCHED] <https://merchants.doordash.com/en-us/products/pricing> |
| ChowNow | $229 / $319 / $409 per month billed annually ($249 / $349 / $449 monthly); setup fee $119–$499; processing 2.95% + $0.29; printer $250–$420 | Commission-free ordering, branded app, 30+ POS integrations | [FETCHED] <https://get.chownow.com/pricing/> |
| Owner.com | $249/month plus 5% per order, or $499/month flat; in both cases the guest also pays a 5% "order support fee"; month-to-month, setup included | Website + ordering + app + marketing as a "growth system" for independents | [FETCHED] <https://owner.com/pricing> |
| Popmenu | Website plans about $159–$499/month | Menu-led restaurant websites with ordering and marketing | [SNIPPET] <https://get.popmenu.com/pricing> |
| Toast, Square (POS vendors) | Toast online ordering add-on about $75/month (third-party estimate); Square has a free online tier | Ordering bundled into the POS the restaurant already runs | [SNIPPET] <https://www.getsauce.com/post/toast-online-ordering-pricing-fees>, <https://pos.toasttab.com/pricing> |

**How crowded:** saturated. The price anchor is zero: the largest marketplace gives
commission-free direct ordering away to any restaurant with a store on it, and POS
vendors bundle it. Paid products justify $229–$499/month with marketing, apps, loyalty
and POS integration — not with the cart itself.

### 3b. AI voice phone ordering and answering

| Player | Price found | Notes | Evidence |
|---|---|---|---|
| Owner.com AI Phone | $699/month for one location, bundled with its POS and ordering system, 150 AI minutes included, then $0.25/minute | Works only with its own POS; texts the caller a payment link | [FETCHED] <https://www.owner.com/blog/best-ai-phone-ordering-systems-for-restaurants> (vendor's own blog) |
| Maple | Voice from $85/month; Pro from $220/month (annual billing) | 16 POS integrations listed | [FETCHED] same page |
| Loman | Prices unpublished; third parties report about $199–$249 (no ordering) and $299–$529 (with ordering) per location. Terms quoted: 1–12 month commitment, remaining fees due on early exit, minutes metered, no free trial. One report of about $500/month for about 400 minutes | Integrates with Toast, Square, Clover and others; listed in Toast's partner directory | [FETCHED] <https://www.cloudtalk.io/blog/loman-ai-pricing/> and <https://reachify.io/blog/2026-pricing-guide-ai-phone-services-for-restaurants> (both competitors of Loman) |
| Kea | About $450/month cited | Multi-location groups; added text ordering Nov 2025 | [FETCHED] owner.com page; text ordering [SNIPPET] <https://www.fastcasual.com/news/kea-ai-unveils-text-message-ordering-for-restaurants/> |
| Slang | $379 / $539 per location per month | Reservation-led; does not take orders | [FETCHED] owner.com page |
| ReachifyAI | $149/location (answering only), $249/location with voice ordering; claims flat fee, unlimited minutes | Self-published and ranks itself first | [FETCHED] reachify.io page |
| Takeorder AI, RingFoods, Popmenu AI Answering, others | About $199–$399; about $100; from $149 | Directory sites list many more small entrants (I saw at least six further names) | [SNIPPET] <https://www.capterra.com/p/10031440/Takeorder-AI/>, <https://get.popmenu.com/pricing> |

**How crowded:** very, and still filling. Restaurant-specific products cluster at roughly
$150–$530 per location per month, commonly with metered minutes, per-location pricing,
and (for the larger vendors) contracts. The number of small unknown entrants in software
directories tells us the barrier to building *a* voice ordering agent is low; the barrier
to building one restaurants trust at 7pm on a Friday is not.

### 3c. SMS / text and chat ordering

I found no standalone product whose main offer to independents is conversational ordering
by text or web chat. What exists:

- Text ordering as an add-on to a voice product (Kea "Text AI", Nov 2025, same phone
  number as voice) [SNIPPET, URL above]; HungerRush "TextAI" for chains (older) [SNIPPET]
  <https://www.fastcasual.com/news/ai-driven-text-to-order-solution-now-available-via-hungerrush>.
- Text as a *hand-off* from a call: Square's voice agent texts the menu and a payment
  link [FETCHED] <https://squareup.com/help/us/en/article/8568-take-orders-with-ai-powered-voice-ordering>;
  Popmenu and Owner.com text an ordering or payment link [SNIPPET / FETCHED owner.com].
- General business-texting and marketing platforms, sold on message volume, not ordering.

**How crowded:** thin — which is ambiguous. [INFERENCE] The market treats text as a
feature that supports a call or a cart, not as an ordering channel customers seek out.
A gap can mean an opportunity or an absence of demand; I found no evidence of demand.

### 3d. Missed-call text-back

- Generic small-business tools at about $17/month and $79/month flat [SNIPPET]
  <https://ring-back-sms.vercel.app/industries/restaurants>,
  <https://www.getapp.com/all-software/a/beepback/>.
- Bundled into general SMS/CRM suites at roughly $50–$400/month, and into AI receptionist
  products at $249–$499/month [SNIPPET; source pages not opened].

**How crowded:** a commodity feature, not a product. It is cheap to buy and cheap to
build. On its own it is not defensible. Its value is as the *trigger* for something else
(an order link), which is how the voice and website vendors already use texting.

### 3e. What the POS vendors bundle

- **Market shape:** among small US restaurants, Baird (Jan 2026) estimates Clover about
  20% (175,000 locations), Toast about 17% (145,000), Square 13%, Global Payments 11%
  [FETCHED] <https://www.restaurantdive.com/news/toast-clover-battle-for-small-eateries/809137/>.
  [INFERENCE] That implies roughly 850,000 small-restaurant locations, about 60% of them
  on four vendors.
- **Square:** AI voice ordering is available to subscribers of its paid plans. Orders go
  straight to the POS and kitchen display. The caller must pay by a texted link before
  the order is accepted; pay-at-pickup is not supported; it does not answer questions
  about hours, location, reservations or catering [FETCHED, Square help article above].
  Plan prices reported as $49 and $149 per location per month [SNIPPET]
  <https://techcrunch.com/2025/10/08/square-launches-ai-voice-ordering-and-an-integrated-bitcoin-solution-for-merchants>.
- **Toast:** announced an "Answering Agent" ("answers the phone") in early access in
  October 2026, alongside paid AI bundles (Toast IQ Grow from $699/month) [FETCHED]
  <https://www.nrn.com/restaurant-technology/toast-unveils-an-array-of-new-ai-agents-for-restaurants>.
  Whether it takes orders and what it costs: not stated. Toast also lists third-party
  voice-ordering partners that write orders into the POS [SNIPPET]
  <https://pos.toasttab.com/partners/directory/lomanai>.
- **Clover:** not established in this research.

**What this means:** the vendor that owns the kitchen ticket is moving into every channel
on the owner's list. Their versions will be mediocre for a while and then adequate, at
little or no added price, with the one thing a new entrant lacks: the order arrives where
the kitchen already looks.

### 3f. Where is there room for a one-person entrant? [INFERENCE throughout]

**No room:**

- A generic website cart. The price is zero and the incumbents add marketing and
  integrations a solo developer cannot match.
- A head-on general-purpose AI phone agent for "restaurants". Funded specialists compete
  on POS integration breadth and sales reach; POS vendors compete on price and placement.
- Missed-call text-back as a standalone subscription.

**Possible room — each is a hypothesis to test with real restaurants, not a finding:**

1. **A narrow segment the generalists serve badly.** A cuisine, language community, or
   service style with distinctive menus and ordering habits (heavy modifiers, family
   meals, bilingual callers). Generalists optimise for the average menu.
2. **Restaurants that cannot or will not buy from the incumbents**: on a POS with no
   native offering or no integrations, unwilling to sign a contract or pay $250–$700 a
   month, or burned by a vendor. Caveat: these are also the lowest-budget, highest-touch
   customers.
3. **Simple terms as the product**: month-to-month, no setup fee, one flat low price, and
   set up for them in a day. Several incumbents hide prices and use term contracts.
4. **Local, personal service** for the first ten to twenty customers. It does not scale,
   but it is something a funded competitor's sales team does not offer, and it is where
   a solo founder learns what to build.
5. **A cheap wedge assembled from commodity parts** — missed call, text, simple pickup
   order — for restaurants that would never pay for a voice agent.

None of these is a moat. [INFERENCE] The honest position is that differentiation here
will come from *who* is served and *how well*, not from having AI on a channel.

## 4. Commercial viability

### 4a. What independents pay today (from section 3)

| Product type | Typical price to the restaurant |
|---|---|
| Direct web ordering | $0 (marketplace storefront, POS tier) to $229–$499/month, plus card processing; setup fees up to $499 |
| AI phone ordering | about $150–$530 per location per month; bundles to $699; per-minute overage seen at $0.25 |
| Missed-call text-back | $17–$79/month standalone |
| Marketplace pickup order | 6% commission per order [FETCHED, DoorDash pricing page] |

[INFERENCE] There is proven willingness to pay $150–$500/month to have the phone answered
and orders taken. There is no evidence of willingness to pay for text or chat ordering by
itself, and web ordering alone competes with free.

### 4b. Variable cost per order or call — ESTIMATES

Unit prices are one large provider's public US price list, used only as a cost benchmark.
This is not a vendor recommendation; other providers price differently.

| Cost item | Unit price | Evidence |
|---|---|---|
| SMS, outbound, per segment (a segment is up to 160 plain characters) | $0.0083 + carrier fee $0.0035–$0.005 ≈ **$0.013** | [FETCHED] <https://www.twilio.com/en-us/sms/pricing/us> |
| SMS, inbound, per segment | $0.0083 + carrier fee $0–$0.0035 ≈ **$0.010** | same |
| Phone number | $1.15/month | same |
| Business-texting registration (see 7b) | $4.50 once per brand, $15 once per campaign review, then $1.50–$10/month per campaign | [FETCHED] <https://support.telnyx.com/en/articles/5634625> |
| Inbound call, telephony only | $0.0085/minute | [FETCHED] <https://www.twilio.com/en-us/voice/pricing/us> |
| AI voice processing (speech recognition + language model + speech synthesis) | Managed services advertise about $0.06–$0.075/minute; third-party all-in estimates run $0.12–$0.33/minute. One fetched data point: a speech-relay layer at $0.07/minute *before* language-model cost | [SNIPPET] <https://telnyx.com/pricing/voice-ai-agents>, <https://krispcall.com/call-contact-center/ai-phone-agent-pricing/>; [FETCHED] Twilio voice page |
| Card processing (normally borne by the restaurant) | about 2.9% + $0.30 | [FETCHED] ChowNow charges 2.95% + $0.29 |
| WhatsApp replies to a customer | Free up to 1,000 service messages per number per month, charged beyond that, since 1 Oct 2026 | [FETCHED] <https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing> |

I could not establish a reliable all-in cost per minute for AI voice. I use a planning
range of **$0.10–$0.30/minute** below. The cost of AI for a *text* conversation I did not
establish; I treat it as a few cents and it does not change the conclusions.

Per-event arithmetic (volumes are ASSUMPTIONS for illustration, not data):

| Event | Arithmetic | Estimated cost |
|---|---|---|
| Web cart order with two status texts (3 segments) | 3 × $0.013 | **≈ $0.04** |
| Missed-call text-back (1–2 segments) | 1–2 × $0.013 | **≈ $0.01–$0.03** |
| Order taken by SMS conversation (8 customer messages in; 8 replies out at 2 segments each) | 8 × $0.010 + 16 × $0.013 = $0.08 + $0.21 | **≈ $0.30** plus AI text cost |
| Order taken by AI voice (3-minute call) | 3 × ($0.10 to $0.30) | **≈ $0.30–$0.90** |
| Non-order call answered by AI (hours, "is it ready", spam; 1.5 minutes) | 1.5 × ($0.10 to $0.30) | **≈ $0.15–$0.45**, earning nothing |
| Card fee on a $30 order (restaurant's cost) | $30 × 2.9% + $0.30 | $1.17 |
| Marketplace commission on a $30 pickup order (restaurant's cost today) | $30 × 6% | $1.80 |

### 4c. Per-restaurant monthly sketch — ESTIMATES on ASSUMED volumes

| Shape | Assumed monthly usage | Variable cost | At a price of | Gross margin |
|---|---|---|---|---|
| Web cart + status texts + missed-call text-back | 400 orders, 200 text-backs | 400 × $0.04 + 200 × $0.02 + number + registration ≈ **$23–$31** | $99 / $149 | $68–$76 (69–77%) / $118–$126 (79–85%) |
| AI voice on overflow only | 150 answered calls: 90 orders × 3 min + 60 other × 1.5 min = 360 min | 360 × ($0.10–$0.30) + texts ≈ **$40–$112** | $149 | $37–$109 (25–73%) |
| AI voice answers everything | 600 calls: 360 orders × 3 min + 240 other × 1.5 min = 1,440 min | 1,440 × ($0.10–$0.30) + texts ≈ **$160–$450** | $249 flat | **+$89 to −$201** |

What the sketch shows [INFERENCE]:

- Text and web channels are cheap to run; margin is not the problem there, demand is.
- AI voice at a flat price can lose money on a busy restaurant. That is why incumbents
  meter minutes or charge per location with caps. Voice needs a usage component in the
  price, a cap, or a rule limiting which calls the AI takes.
- Conversational SMS ordering costs about as much per order as a short phone call. It is
  not the cheap channel it appears to be.
- These exclude fixed platform cost (not estimable before architecture), support time,
  and the owner's own time, which is the real cost.

### 4d. How many paying restaurants make it worthwhile

"Worthwhile" is the owner's to define (question group B below). The arithmetic:

| Monthly recurring revenue target | At $99 | At $149 | At $249 |
|---|---|---|---|
| $3,000 (side income) | 31 | 21 | 13 |
| $8,000 (ASSUMPTION: a modest full-time income before costs and tax) | 81 | 54 | 33 |

Voice-heavy customers need to be counted net of $40–$450 each in usage.

### 4e. Selling, onboarding, churn

- **Churn:** one vendor blog puts small-restaurant software churn at 18–40% a year, most
  of it restaurants closing rather than switching [SNIPPET]
  <https://www.saashero.net/strategy/restaurant-tech-customer-acquisition-2026/>. Single
  unaudited source. [INFERENCE] If roughly right, a book of 50 restaurants loses 9–20 a
  year, so the owner must win one or two new customers a month just to stand still.
- **Onboarding is labour:** incumbents charge setup fees ($119–$499 at ChowNow) or sell
  "setup and migration with a dedicated specialist" as a feature (Owner.com) [FETCHED].
  [INFERENCE] Each restaurant needs its menu entered with modifiers, hours, taxes, a
  phone number arranged, texting registration, and staff shown the order screen. For a
  solo founder this is likely the binding constraint, ahead of engineering.
- **Selling:** independents are sold in person, by phone, by referral, and through POS
  resellers. Incumbents have sales teams and POS-marketplace listings.

**Could not establish:** customer acquisition cost or sales-cycle length for this
segment; a trustworthy churn figure; what share of independent restaurants have no
online ordering today; how many calls a typical independent misses (every missed-call
statistic I found — for example "33% of calls get missed" — was an unsourced vendor
claim); the all-in cost of an AI voice minute; conversion rate from a missed-call text to
a completed order.

**Plain assessment [INFERENCE]:** a business here is possible but not on the strength of
the technology. Prices of $150–$500/month are proven for phone answering. The
difficulties are distribution (reaching and onboarding 30–80 restaurants alone),
integration (orders reaching the kitchen), and platform owners bundling the same
features. Viability hinges on finding a segment the owner can reach personally and serve
better than the generalists — which is a question about the owner's access to
restaurants, not about AI.

## 5. Assumptions to challenge

Each item: what the inputs assume, and why it may be wrong.

1. **Six channels for a one-person MVP.** ASSUMPTION: breadth of channels is the value.
   Each channel is a separate product with its own failure modes, compliance regime
   (texting registration, WhatsApp policy, call recording), cost model and support load.
   The market does not sell six channels to independents; it sells one painful problem
   solved (the phone, or the website). RECOMMENDATION: one channel plus the minimum to
   fulfil an order, chosen by where the first restaurant actually loses orders.

2. **Pickup-only "reduces dependency on third-party marketplaces".** ASSUMPTION: direct
   pickup ordering displaces marketplace orders. Marketplaces provide delivery and
   customer discovery; a pickup tool provides neither. Marketplace pickup commission is
   6% — about $1.80 on a $30 order — and the largest marketplace already offers
   commission-free direct ordering at no monthly fee [FETCHED, DoorDash]. So the saving
   available is small, applies only to customers who would switch, and the incumbent
   already offers it free. RECOMMENDATION: drop this objective from the MVP's stated
   goals, or restate it as "capture phone and walk-up pickup demand that is being lost",
   which a pickup product can actually affect.

3. **"A single restaurant MVP proves the SaaS."** One restaurant proves the system works
   and that one owner (who may be a friend) tolerates it. It does not prove willingness
   to pay, repeatable sales, onboarding cost, or that the product fits a second menu. If
   the first restaurant is not paying, it proves even less. RECOMMENDATION: treat the
   first restaurant as a design partner, and define the commercial test separately —
   for example, a second and third restaurant, unconnected to the owner, paying.

4. **Restaurants will run another screen.** ASSUMPTION: a "restaurant order management
   dashboard" is acceptable. Kitchens already juggle a POS, a printer, and marketplace
   tablets. Incumbents lead with POS integration and Square's agent writes straight to
   the kitchen display [FETCHED]. An order that staff must re-key into the POS adds work
   and errors — the opposite of "reduce staff workload". This is the single most likely
   reason a restaurant stops using the product. It cannot be answered by research; only
   the first restaurant can say what they will tolerate.

5. **WhatsApp ordering has US demand.** About 32% of US adults use WhatsApp, more among
   Hispanic and Black adults than White adults [SNIPPET, Pew Research Center, Nov 2025]
   <https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/>.
   Using an app is not the same as wanting to order food through it, and I found no US
   restaurant-ordering product built on it. The platform also changed its pricing for
   business replies in October 2026 [FETCHED], a reminder that the channel's terms are
   not the owner's to control. Unless the first restaurant's own customers already
   message it on WhatsApp, this is a "Later".

6. **"Natural human-like conversation" is a requirement.** It may be a liability. The
   customer's goal is a correct order quickly, not a pleasant chat. Human-likeness (a)
   raises cost and latency, (b) invites off-script requests the system cannot fulfil,
   (c) runs into AI-disclosure rules and litigation where callers did not know they were
   speaking to a third party's machine (section 7c, 7d). RECOMMENDATION: restate as an
   outcome — "a caller can place a correct order without learning special commands, and
   always knows it is an automated assistant".

7. **Staff workload goes down.** New channels can raise workload: more order sources to
   watch, AI mistakes to fix with an annoyed customer at the counter, menu upkeep in a
   second system. Workload falls only if the order arrives in the kitchen correctly
   without staff touching it.

8. **"Missed orders" exist at a size worth paying for.** No evidence yet for the first
   restaurant, and the industry statistics are vendor marketing. The first-group
   questions already ask for this; it is the foundation of the whole case.

9. **Pay-at-pickup is a harmless default.** It creates no-shows and food waste, which
   the restaurant will attribute to the product. Square's agent refuses orders until
   paid [FETCHED]. This is a business-rule decision, not a feature toggle.

10. **Subscription is the right pricing model.** Voice cost scales with minutes, so a
    flat subscription can go negative on busy customers (section 4c). Incumbents use
    per-location pricing with metered minutes, or a percentage per order.

11. **The phone is still worth building for.** Supporting evidence: in one 2026 survey,
    40% of takeout orders were placed by phone or in person (up from 35%), against 34%
    through the restaurant's own app or site; 52% for guests over 60 [FETCHED]
    <https://www.marketscale.com/industries/food-beverage/diners-cite-inconvenience-before-price-when-cutting-chain-visits-william-blair-finds>.
    Caveats: the figure combines phone with in-person, the sample is not reported, and
    the survey is chain-oriented. It supports "phone matters"; it does not size it.

12. **Learning objectives and MVP scope pull in the same direction.** They do not. The
    smallest commercially valuable MVP may contain little conversational AI and almost
    no platform or reliability engineering, while "AI, backend, cloud, platform, SRE"
    argues for voice, multi-tenancy and infrastructure early. Both aims are legitimate;
    they should be ranked openly, because unranked, the learning goals will win quietly
    and the product will be late. Multi-tenancy in particular is CONFIRMED only as a
    future intention; building it before a second customer exists is scope the MVP does
    not need.

## 6. Missing requirements and decisions

Gaps the inputs do not cover. Stated as questions; none is answered here.

**Getting the order to the kitchen**
- How does an accepted order reach the people who cook it: POS, printer, a screen, a
  text to the manager? Who acknowledges it, and what happens if nobody does within a few
  minutes?
- Is integration with the first restaurant's POS required for the MVP, or is a separate
  screen acceptable to them? Does that POS allow third-party orders at all?
- If orders are not in the POS, how do they get into the restaurant's sales, tax and
  end-of-day reports?

**Menu**
- Where is the master menu, who updates the product's copy, and how quickly must a price
  change or a sold-out ("86'd") item take effect?
- How deep does customisation go: required and optional modifiers, half-and-half, combos,
  sizes, substitutions, special instructions the kitchen must approve?
- Different menus by time of day (lunch specials), and items unavailable for pickup?

**Money**
- Sales tax calculation (it varies by state, locality and sometimes item); who is
  responsible for its correctness?
- Tips on pickup orders; service or packaging fees; whether the SaaS adds any fee the
  guest sees.
- Who is the merchant of record — whose payment account takes the money — and who
  handles refunds, disputes and chargebacks?
- Discounts, coupons, gift cards and loyalty: in or out?

**Order lifecycle**
- Can a customer change or cancel after confirming? Until when? Through which channel?
- No-shows on pay-at-pickup orders: limits, deposits, blocking repeat offenders?
- Prep-time quoting: who sets it, does it change at rush, can the restaurant pause or
  throttle ordering when the kitchen is overwhelmed?
- Minimum lead time, maximum order size, large or catering orders, scheduled orders for
  later days, ordering outside opening hours.
- What "order status notifications" means: which statuses, set by whom, on which channel.

**Customers**
- How is a repeat customer recognised (phone number?), what is stored about them, for
  how long, and can they ask for deletion?
- Languages the first restaurant's customers actually use.
- Accessibility of the web ordering experience, and an alternative for callers who cannot
  use a speech system.
- Minors, abusive callers, prank orders.

**Safety and AI behaviour**
- Allergen and dietary questions: does the system answer from restaurant-supplied data,
  or always refer to staff? Who is responsible if the answer is wrong?
- What must the AI refuse or hand over to a person (complaints, refunds, anything not on
  the menu)?
- When the AI is wrong — wrong item, wrong price, wrong time — who makes it right with
  the customer, and how does the owner find out it happened?
- How does "human staff intervention" work during a rush when no human is free? What is
  the fallback then?
- What is told to the customer about speaking with an automated system, and about
  recording?
- How is AI quality measured before going live and monitored afterwards?

**Running the restaurant's account**
- Who at the restaurant uses the product, on what device, with what permissions?
- The restaurant's existing phone number: does it stay with their carrier, forward, or
  move? What happens to calls if the product is down?
- Holiday hours, temporary closures, a "stop taking orders now" switch.

**Running the business**
- Onboarding: who enters the menu and does the setup, and how long may it take?
- Support: hours, channel, response time, and who answers at 7pm on a Friday.
- SaaS pricing and billing: price, free trial or pilot terms, usage limits, how the
  restaurant is charged, what happens on non-payment.
- Contract terms with the restaurant: liability limits, data ownership, service levels.
- Reporting the restaurant needs to see value (orders captured, calls answered, revenue).
- Data retention for call audio, transcripts and messages.

## 7. Operational and regulatory risks

**Every item in 7a–7g needs confirmation by a lawyer. I am not one.** The owner should
confirm which apply once the first restaurant's state and the channels are known.

**7a. Automated calls and texts to consumers (federal TCPA and state equivalents).**
The FCC ruled in February 2024 that AI-generated voices are "artificial" voices under the
Telephone Consumer Protection Act, so *outbound* AI calls need the called party's prior
consent [SNIPPET] <https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal>,
<https://www.orrick.com/insights/2024/02/Did-the-FCC-Really-Ban-AI-Generated-Voice-Calls-No-But-Restrictions-Apply>.
Texts: commentary distinguishes transactional messages (order confirmations; a lower
consent standard) from marketing messages (written consent), and says adding a promotion
to a transactional text makes it marketing [SNIPPET]
<https://simpletexting.com/in-depth-guide/sms-compliance-guide/transactional-vs-promotional-texts/>.
**Not established:** whether an automated text sent to someone because they *called and
were not answered* has adequate consent; how the rules treat an AI *answering* an inbound
call or calling a customer back. The missed-call text-back feature turns on the first
point. Statutory damages under this law are per message, which is why it attracts class
actions.

**7b. Carrier registration for business texting ("A2P 10DLC").** US carriers require
businesses that text from ordinary ten-digit numbers to register a brand and a campaign.
Fees are small — $4.50 per brand, $15 per campaign review, $1.50–$10/month — but carrier
penalties for violations are listed at $500–$10,000 per incident [FETCHED]
<https://support.telnyx.com/en/articles/5634625>. **Not established:** whether each
restaurant must be registered as its own brand (likely, and it would make registration an
onboarding step with a waiting period for every customer), and current approval times.

**7c. Call recording and interception.** This is the most serious finding in this
section. AI phone-ordering *vendors* — not the restaurants — are being sued under
California's Invasion of Privacy Act:
- *Taylor v. ConverseNow* (N.D. Cal., ruling 11 Aug 2025): a caller ordering from a pizza
  chain alleged an AI assistant intercepted and recorded the call without consent. The
  court refused to dismiss, noting the vendor allegedly used caller data to improve its
  own services and presented itself as the restaurant [FETCHED]
  <https://www.ebglaw.com/insights/publications/eavesdropping-by-algorithm-how-courts-are-applying-decades-old-privacy-laws-to-ai>.
- *Thompson v. SoundHound* (California state court; no ruling reported): a caller to a
  restaurant chain; the only notice was that the call "will be recorded"; the complaint
  relies on the vendor keeping data to improve its models [FETCHED]
  <https://www.zwillgen.com/litigation/call-coming-from-inside-ai-wiretap-claims-multiply/>.
- Claimed damages in a similar case are $5,000 per call [FETCHED]
  <https://www.fisherphillips.com/en/insights/insights/ai-call-monitoring-lawsuits-are-heating-up>.
- States usually listed as requiring every party's consent to record include California,
  Florida, Illinois, Maryland, Massachusetts, Pennsylvania, Washington, Delaware,
  Montana, Nevada and New Hampshire; lists differ [SNIPPET]
  <https://justia.com/50-state-surveys/recording-phone-calls-and-conversations>.
[INFERENCE] Exposure depends on what is disclosed at the start of a call, whether audio
or transcripts are kept, and whether the product or its AI suppliers reuse them. Those
are product decisions with legal weight, to be made deliberately.

**7d. AI disclosure.** Fifteen states are reported to have chatbot laws, ten signed in
2026; several require telling consumers they are dealing with AI where they might
otherwise be misled (California, New Jersey, Maine named) [SNIPPET]
<https://www.orrick.com/en/Insights/2026/04/2026-State-Chatbot-Laws-Key-Provisions-and-Regulatory-Trends>.
Coverage of ordinary customer-service assistants varies by statute and I did not verify
any statute text. This bears directly on the "human-like" input (section 5, item 6).

**7e. WhatsApp business messaging.** Businesses may only message users who opted in;
charges are per delivered message by category; free replies were capped at 1,000 per
number per month from 1 October 2026; a separate policy applies to "AI Providers"
[FETCHED, Meta pricing page]. **Not established:** what that AI-provider policy permits
for an ordering assistant, and the business-verification steps required.

**7f. Card payments (PCI DSS — the card industry's security standard).** The lightest
compliance tier ("SAQ A") is available only when every element of the payment page comes
directly from a validated payment provider, by redirect or embedded frame [SNIPPET]
<https://blog.pcisecuritystandards.org/faq-clarifies-new-saq-a-eligibility-criteria-for-e-commerce-merchants>.
[INFERENCE] A caller reading a card number aloud to a voice agent would put card data
into call audio and transcripts and greatly widen the compliance burden. Square and
Owner.com avoid this by texting a payment link [FETCHED]. Whether the SaaS or the
restaurant is the merchant also changes who carries the obligation.

**7g. Allergen information.** Restaurants have paid damages where an allergy noted on an
online order was not honoured (one award over $200,000) [SNIPPET]
<https://www.allergicliving.com/?p=125794>. California's SB 68 requires allergen
disclosure by chains of 20 or more locations from 1 July 2026, including on online
ordering platforms [SNIPPET]
<https://www.cdph.ca.gov/Programs/CEH/DFDCS/Pages/FDBPrograms/FoodSafetyProgram/SB68MajorFoodAllergens.aspx>
— above the target segment's size, but a sign of direction. I found no reported case
about an AI assistant giving wrong allergen information. [INFERENCE] An AI that
confidently answers "is this nut-free?" from incomplete menu data is the highest-severity
failure this product could have. Who is liable between restaurant and vendor is a
contract and insurance question.

**7h. Dependence on third parties.** The product would rest on telephony, texting,
payment and AI suppliers. Each can raise prices, change policy, retire a model, or go
down during dinner service. A concrete example from this research: the messaging
platform in 7e withdrew free business replies with effect from October 2026. [INFERENCE]
For a restaurant, an outage on the phone channel is not a degraded feature; it is a dead
phone line on their busiest night.

**7i. Support burden for a solo operator.** Demand peaks on Friday and Saturday evenings
and holidays — when a solo founder is least available and a failure is most costly.
Every channel added multiplies the ways it can fail. [INFERENCE] The MVP should be shaped
so that when it fails, the restaurant falls back to exactly what it does today (the phone
rings, staff answer) rather than to nothing.

**7j. Concentration and reputation.** With one to five customers, one public failure or
one lost customer is a large share of the business and of its references.

## 8. Preliminary MVP options — RECOMMENDATION, not decided

Three candidate shapes. Each is meant to be the smallest thing that could show a
restaurant will pay. None is scope until the owner chooses and approves a brief.

### Option A — Missed-call recovery into a simple pickup order

- **Includes:** the restaurant's phone works exactly as today. When a call goes
  unanswered or the line is busy, the caller receives a text with a link to a simple
  pickup-ordering page for that restaurant; the order reaches the restaurant by one
  agreed route; the customer gets confirmation and ready-for-pickup texts; the owner and
  restaurant can see calls missed, texts sent, orders recovered.
- **Leaves out:** AI voice, conversational SMS, web chatbot, WhatsApp, POS integration,
  multi-tenancy. AI, if any, sits off the critical path.
- **Would prove:** that the first restaurant really misses calls, how many, and what
  share turn into orders — with numbers. Whether a restaurant will pay roughly $50–$150
  a month for recovered orders.
- **Main risk:** it is assembled from commodity parts, sits at the low end of pricing,
  and is easy to copy. It contributes little to the AI learning objective. It depends on
  the consent question in 7a.

### Option B — AI voice order-taker for overflow and after-hours calls

- **Includes:** an automated assistant answers only the calls staff do not pick up (or
  calls outside set hours), identifies itself as automated, takes a pickup order against
  the menu, reads it back, confirms by text, and hands the caller to staff or to a
  texted order link when it cannot cope. Orders reach the restaurant by one agreed route.
- **Leaves out:** answering every call, web chatbot, conversational SMS, WhatsApp,
  taking card numbers by voice, POS integration, multi-tenancy.
- **Would prove:** the problem with the strongest evidence of willingness to pay
  ($150–$500/month market prices), and whether the owner can make voice ordering
  reliable enough for a real kitchen.
- **Main risk:** the hardest thing on the list to make trustworthy; the highest variable
  cost (section 4c); the sharpest legal exposure (7c, 7d); the most crowded category,
  with POS vendors moving in; failures happen live, in front of customers, at rush.

### Option C — Text-first AI ordering (web cart plus one conversational text channel)

- **Includes:** a pickup-ordering page and an AI assistant that takes the same order by
  text conversation, sharing one menu and one order flow; confirmation and status texts.
- **Leaves out:** voice, WhatsApp, missed-call handling, POS integration, multi-tenancy.
- **Would prove:** that conversational ordering works on the more forgiving medium (text
  tolerates delay and can be corrected), and exercises the AI learning objective at
  lower operational risk than voice.
- **Main risk:** the weakest demand evidence of the three. I found no market for
  standalone text ordering, the web cart competes with free, and customers must change
  how they order. It may prove the technology and nothing about the business.

### Which I would pick, and why

**RECOMMENDATION: Option A first, built so that it is the fallback path of Option B, with
B as the second slice if A's numbers justify it.**

Reasoning:
- A is the only option that measures the problem before betting on a solution. Today
  there is no evidence the first restaurant loses orders; A produces that evidence in
  weeks, and the measurement itself is something a restaurant owner will value.
- A fails safe. If it breaks, the restaurant is where it is today.
- Everything A needs — a menu, an order, a route to the kitchen, status texts, texting
  registration — is needed by B and C too. Little is thrown away.
- B is where the money and the differentiation potential are, but starting there means
  doing the hardest, costliest, most legally exposed thing first, for a restaurant whose
  need is unmeasured. Voice also needs a text hand-off for failure cases, which A is.
- C I would not pick first: it best serves the learning goals and least serves the
  commercial question.

**The cut line, stated plainly:** web chatbot, conversational SMS and WhatsApp are
"Later" in all three options because the MVP does not fail to prove its value without
them. Multi-tenancy is "Later" until a second restaurant is in sight.

**This recommendation would change if:** the first restaurant already has working online
ordering and says its only problem is the phone during service (then B, narrowly); the
first restaurant will not look at any second screen (then POS integration becomes the
first problem, ahead of any channel); the owner ranks learning above revenue (then C or
B is a defensible choice, made knowingly); or a lawyer says the missed-call text needs
consent the caller has not given (then A must be reshaped).

**What I need from the owner to be confident:** the answers to the first question group
already asked; then groups A and B below.

## 9. Question backlog for the owner

Groups of at most five, in priority order. The first group (first customer, current
order channels and evidence of missed orders, most painful problem, marketplace
dependency, time/budget/timeline) has already been asked and is not repeated.

### Group A — How an order reaches the kitchen, and how the first restaurant runs

1. If an order from this product does not appear in the restaurant's POS or on its
   kitchen printer, will the first restaurant accept a separate screen, tablet or printed
   ticket — and who would watch it during service?
   *Why: the most likely reason a restaurant abandons the product; decides whether POS
   integration is in the MVP.*
2. Does the restaurant's POS vendor already offer it online ordering or phone answering,
   and if so, why is the restaurant not using it?
   *Why: tells us whether we compete with something free and built in, and what is wrong
   with it.*
3. Who keeps the menu up to date today (prices, options, sold-out items), where is the
   master copy, and how often does it change?
   *Why: menu accuracy decides order accuracy; upkeep is a recurring cost someone must
   own.*
4. Should customers pay in advance, pay at pickup, or either — and how does the
   restaurant handle phone-order no-shows today?
   *Why: sets no-show risk, payment-compliance burden, and who handles refunds.*
5. At the busiest times, what does the restaurant do about incoming orders — stop
   answering, quote longer waits, turn orders away — and who decides?
   *Why: the product must not accept orders the kitchen cannot make.*

### Group B — The commercial test

1. Will the first restaurant pay, and how much per month have you discussed with them —
   or is it a free pilot?
   *Why: a free pilot proves the product works, not that anyone will buy it.*
2. What would make this business "worthwhile" to you — a monthly income figure and a
   date — and is it meant to replace your income or supplement it?
   *Why: converts into the number of paying restaurants needed (section 4d).*
3. How will you reach restaurants two to ten — personal network, a local area, a
   particular cuisine or community, cold outreach — and how many restaurant owners could
   you speak with in the next four weeks?
   *Why: distribution, not technology, is the likely limit; it also picks the segment.*
4. Are you willing to set up each early customer by hand (enter the menu, arrange the
   phone and texting, train staff) and to be reachable during Friday and Saturday dinner
   service?
   *Why: defines the support promise and how many customers one person can carry.*
5. Do you have a view on how restaurants should be charged — flat monthly fee, a fee
   that rises with usage, or a fee per order — and who should bear card-processing fees?
   *Why: voice costs scale with minutes; a flat fee can lose money on busy customers.*

### Group C — Scope, AI, and the learning objectives

1. If the smallest commercially valuable MVP turned out to contain little or no
   conversational AI in its first release, would you build that first — or is building
   the AI part of the reason for doing this at all? How do you rank revenue against
   learning?
   *Why: this single ranking decides between the MVP options in section 8.*
2. Is it acceptable that the assistant always tells customers at the outset that it is
   automated? What did you intend by "natural human-like"?
   *Why: disclosure laws and current lawsuits make undisclosed human-likeness a risk.*
3. Is WhatsApp on the list because the first restaurant's customers already use it to
   contact the restaurant, or as a general idea?
   *Why: without specific demand it is cost and compliance with no evidence behind it.*
4. Which of the six channels, if any, do you consider non-negotiable for the first
   release, and which would you give up first?
   *Why: sets the cut line with your priorities rather than mine.*
5. Which languages do the first restaurant's customers order in?
   *Why: could be a requirement — or the differentiator.*

### Group D — Legal and operational exposure

1. Which state is the first restaurant in, and where do you expect the next few to be?
   *Why: call-recording consent and AI-disclosure rules differ by state.*
2. Do you have access to a lawyer, and a budget, for a review of consent for texts and
   calls, call recording, customer terms and the restaurant contract before going live?
   *Why: several risks in section 7 carry per-message or per-call statutory damages.*
3. Should the product keep call audio, transcripts or message history — and for what
   purpose and how long?
   *Why: retention and reuse of conversations is the core of the current lawsuits.*
4. Should the assistant ever answer allergen or dietary questions, or always refer the
   customer to staff?
   *Why: the highest-severity mistake the product could make.*
5. When the product or one of its suppliers is down during service, what must happen —
   and are you able to commit to being on call?
   *Why: defines the fallback requirement and the support burden.*

### Group E — Segment focus

1. Which kind of restaurant do you believe is the best first market — by cuisine, service
   style and size — and what makes you think so?
   *Why: "independent restaurants" is too broad to build or sell for.*
2. Do you have a personal connection to a particular restaurant community (a cuisine, a
   language, a neighbourhood, an owners' association)?
   *Why: the most credible differentiation available to a solo founder.*
3. Are small chains (2–10 locations) part of the first year, or a later step?
   *Why: multi-location needs change the product and the sale.*
4. Should early customers be restaurants on a modern cloud POS, or those without one?
   *Why: opposite integration strategies and opposite budgets.*
5. Is there a monthly price above which you believe your target restaurants will simply
   say no?
   *Why: bounds which MVP option can ever pay for itself.*

### Group F — Company and money basics

1. Who should be the merchant of record for customer payments — the restaurant through
   its own payment account, or your company?
   *Why: decides who carries payment compliance, refunds, chargebacks and tax handling.*
2. Does the company carry, or plan to carry, professional liability and cyber insurance?
   *Why: relevant to allergen, payment and privacy exposure.*
3. What is the most you are prepared to lose per month on a pilot customer's usage costs?
   *Why: sets usage caps for a voice pilot.*
4. Is there a point — a date or an amount spent — at which you would stop if no
   restaurant is paying?
   *Why: a stop condition keeps the MVP honest.*
5. Is there anything you have already promised the first restaurant?
   *Why: promises already made are constraints the brief must respect.*

---

**Product-manager research round 2 — sections 10 to 17.** Written 2026-12-12 by
`product-manager` after the owner's Round 1 answers. Sources checked 2026-12-12. Nothing
below is a decision and no MVP is proposed as final. Labels are those at the top of this
file; evidence tags [FETCHED] / [SNIPPET] / [INFERENCE] are as defined before section 3.
The owner's learning objectives are not counted as a reason for anything below.

**The limit of this research, stated once.** Nothing here is CUSTOMER-VALIDATED. Desk
research can show what vendors charge and what surveys claim. It cannot show whether a
restaurant in Tracy misses orders, or will pay to stop missing them. Of the owner's nine
questions, only 6 and 8 can be mostly answered from a desk; 1, 2, 4, 5 and 7 need
restaurant owners or their data, and I say so in each.

## 10. The owner's nine questions

### 10.1 Which restaurant segment has the strongest combination of telephone order volume, missed-call problems and willingness to pay?

**Best current answer — ASSUMPTION:** not established. On thin evidence, independent
pizzerias have the best-documented telephone volume, and Indian restaurants look like the
better *local* starting point. Ranking and reasoning are in section 16.

**Evidence (MARKET RESEARCH):**
- Pizza: in a trade-magazine survey of 490 respondents (81% independent operators), 65%
  said they get more orders by phone than online and 68% get over 40% of sales by phone.
  The survey dates from 2020, so it is old [FETCHED] <https://www.pmq.com/pmqsurvey/>.
- All restaurants: 40% of takeout orders by phone or in person in one 2026 survey
  (section 5, item 11) [FETCHED].
- Missed calls: 69% of US adults say they are "likely to give up on a restaurant" if
  nobody answers; 20% say their calls are always or often ignored (Harris Poll, 2,065
  adults, mid-2025) [FETCHED]
  <https://hostie.ai/blogs/missed-connection-over-two-thirds-of-americans-would-ditch-restaurants-that-dont-answer-the-phone>.
  This was commissioned by an AI phone vendor and measures what people *say*, not what
  they do. It does not report how many call back or order another way.
- By cuisine other than pizza: I found nothing. No published figure for Indian, Chinese,
  Thai or Mediterranean phone volume or missed calls.
- Willingness to pay by segment: nothing published.

**What would settle it:** two weeks of call logs and order history from two or three
restaurants in each candidate cuisine (section 13b), and the interview answers on what
they pay for today (section 13a, questions 7–9).

### 10.2 Can we successfully onboard restaurants without direct POS integration?

**Best current answer — ASSUMPTION:** it depends entirely on which option. Under option
A, yes — nothing needs integrating, because the order is placed on a page the restaurant
already runs. Under options B and C, it is the main unanswered risk.

**Evidence (MARKET RESEARCH):**
- Non-integrated fulfilment is an established pattern: marketplaces deliver orders on
  their own tablets, and one ordering vendor sells a dedicated printer for $250–$420
  [FETCHED] <https://get.chownow.com/pricing/>. So restaurants *do* accept orders outside
  the POS when the orders are worth it.
- The direction of the market is the other way: voice and ordering vendors lead with POS
  integration, and Square's agent writes to the kitchen display (section 3e).
- In the local sample (section 16), 6 of 14 restaurants already have an ordering page
  branded by a POS vendor. For those, an order through *our* cart would land outside the
  system their existing online orders already reach.

**What would settle it:** in interviews, look at the counter. Count the tablets and
printers. Ask what happens to orders from each today, and whether anything was abandoned
because it was "one more screen". Then, in a pilot, measure whether staff acknowledge
orders within a few minutes during a rush.

### 10.3 Can existing restaurant ordering pages be used to validate missed-call recovery before building our own checkout system?

**Best current answer — RECOMMENDATION:** yes, for restaurants whose existing page is a
*direct* page (their POS vendor's, their own, or a commission-free storefront), and it is
the right way to run the first test. No, where the only page is a marketplace listing.

**Evidence:** in the local sample almost every restaurant found already has some direct
ordering page (section 16) [mostly SNIPPET]. Limits of using it: we do not control the
page, its mobile experience, or whether it allows pay-at-pickup; we cannot see the order
(section 11, measurement); and the page's owner can change it without notice.

**What would settle it:** the pilot itself. The specific unknown is whether the
restaurant can export its online orders with a time and a customer phone number, because
without that, recovered orders cannot be counted (section 13c).

### 10.4 How can we distinguish genuinely recovered orders from customers who would have ordered anyway?

**Best current answer — RECOMMENDATION:** hold back the text from a random half of missed
callers and compare how many in each half go on to order. The difference is the true
recovery. Every other method overstates it. Detail and weaknesses are in section 13c.

**Evidence:** none published. I found no study of how many unanswered restaurant callers
call back or order another way. Every "lost revenue from missed calls" figure I saw
assumes a missed call is a lost order — the assumption the owner has already rejected.

**What would settle it:** the two-week call audit gives the *baseline* (how many missed
callers get through later or order anyway, with no intervention). The held-back-half
comparison in a pilot gives the uplift.

### 10.5 Would restaurants pay more for conversational SMS ordering than basic text-back automation?

**Best current answer — ASSUMPTION:** unknown, and I would not assume yes. Restaurants pay
more for a product that *takes the order off staff's hands* than for one that sends a
notification. Whether a text conversation earns that premium, as opposed to a phone
answered by an agent, has no evidence either way.

**Evidence (MARKET RESEARCH):** text-back sells for $17–$79/month; AI phone ordering for
$150–$530 (sections 3b, 3d). I found no price for conversational SMS ordering sold by
itself; the one product found sells it as an add-on to voice (section 3c). So there is a
price gap between "notify" and "take the order", but the higher price is attached to
answering the phone. [INFERENCE] A restaurant owner is unlikely to care whether the
customer typed sentences or tapped a cart. They will care about orders, errors and work.

**What would settle it:** (a) in a pilot, compare completion rates — of 100 missed
callers texted a link versus 100 offered a conversation, how many finish an order, and
how many of the conversational orders needed staff correction; (b) when asking a pilot
restaurant to continue, quote both a lower and a higher price and see which they choose.
Asking "would you pay more for…" in an interview will not settle it; people say yes.

### 10.6 What prevents a restaurant from purchasing a cheaper existing solution?

**Best current answer — ASSUMPTION, and uncomfortable:** for basic missed-call text-back,
possibly nothing. It can be bought today for $17–$79/month from general small-business
tools (section 3d), and the restaurant's own POS or marketplace gives it a free direct
ordering page to link to (sections 3a, 3e). A restaurant owner who wanted this and knew
it existed could have it this week without us.

What may be in the way — each a hypothesis, none validated:

1. **They do not know it exists, and nobody has shown them their own numbers.** Generic
   tools are not marketed to restaurants and do not report "orders recovered".
2. **Nobody sets it up for them.** Phone forwarding, texting registration and choosing
   the link are an afternoon's work an owner-operator does not have.
3. **Generic tools are not restaurant-aware.** They do not know opening hours, do not
   stay quiet when the restaurant is closed, and do not measure orders.
4. **Trust and proximity.** A local person who speaks the owner's language and answers
   the phone may be preferred to a website.
5. **For AI ordering:** price ($150–$700), contracts, per-minute fees, and POS coverage
   keep some small restaurants out (section 3b).

[INFERENCE] Items 1–4 are *service* advantages, not product advantages. They can win the
first ten customers. They do not stop a competitor, and they do not scale with one
person. If the honest answer after interviews is "nothing prevents it, they just have
not got round to it", then the text-back step is a paid setup service or a wedge, not a
business — which matches the owner's own position that text-back alone is too limited.
The same question must then be asked of conversational ordering, where the cheaper
existing solution is the POS vendor's own agent (Square today; Toast in early access).

**What would settle it:** interview questions 7–9 (what they pay for, what they tried,
how they bought). Specifically: have they heard of text-back or AI answering; has anyone
tried to sell it to them; what does their POS vendor offer them and why are they not
using it.

### 10.7 What is the most practical method of acquiring the first ten paying restaurants?

**Best current answer — RECOMMENDATION (no published evidence; [INFERENCE] throughout):**
in person, locally, one cuisine community at a time, leading with a free call audit
rather than a product pitch.

1. Pick 30–40 restaurants in the three cities that show the signs (section 16: phone
   number prominent, busy takeout trade, reviews complaining the phone is not answered).
2. Visit between lunch and dinner. Ask for the owner. Ask the interview questions; do
   not pitch.
3. Offer the audit: "let me show you how many calls you miss and what happened to them."
   The report is the sales document, and it screens out restaurants with no problem.
4. Ask the restaurants with a real problem for a paid pilot (section 12).
5. Ask every pilot customer for two introductions. Owners within a cuisine community
   tend to know each other; a reference from a peer is worth more than any demo.
6. Later, not first: people who already sell to these restaurants (local payment and POS
   resellers, food distributors' reps, restaurant associations).

Not practical for one person: paid advertising, cold email, or marketplace listings on
POS app stores (which require the integrations the owner does not have).

**What would settle it:** keep a tally from day one — visits, conversations with an
owner, audits agreed, pilots agreed, pilots paid, and hours spent. That funnel *is* the
answer, and it feeds directly into section 14.

### 10.8 Can this business realistically reach $12,000 MRR with a solo founder?

**Best current answer — ASSUMPTION resting on arithmetic:** not at 15–20 hours a week on
text-back pricing. Plausible only at an average near $249 per location, with low churn
and a faster sales channel than one person on foot, and probably only full-time. The
arithmetic and conditions are in section 14.

### 10.9 What findings would justify abandoning or materially changing this product?

See section 15, where each signal is tied to a number from the interviews or the
experiment.

## 11. Options A, B and C compared

All three start the same way: a call to the restaurant goes unanswered and the caller
receives a text. They differ in what the text leads to. Costs use the unit prices in
section 4b and are ESTIMATES on ASSUMED volumes (300 missed-call texts a month, i.e.
about ten a day; 15% of texted callers completing an order). Effort ratings are my
judgement of relative size, not a plan.

| | A — link to the restaurant's existing ordering page | B — link to our own cart and checkout | C — conversational SMS ordering, optional cart link |
|---|---|---|---|
| **Caller's experience** | Gets a text with a link; orders on whatever page the restaurant already has. Quality varies by page. | Gets a text with a link; orders on a page we build. Consistent, and can be made fast for a returning caller. | Gets a text inviting them to reply with their order; an assistant asks follow-ups, confirms, and gives a pickup time. |
| **Restaurant's experience** | Nothing new to operate. Orders arrive where online orders already arrive. | A new place orders arrive (screen, printer or message), a second menu to keep correct, and — if paying online — a second payment flow. | As B, plus conversations to supervise and occasionally rescue. |
| **Proves** | Whether missed callers exist in number, and whether a text converts them. | The above, plus whether restaurants will operate an order channel outside their POS. | The above, plus whether customers will order by conversation and whether it is accurate enough. |
| **Does not prove** | That anyone will pay more than commodity prices; anything about our own ordering or AI. | That conversation adds anything over a cart. | That restaurants pay more for conversation (10.5). |
| **Could be charged (ASSUMPTION — no option is price-validated)** | Anchored by $17–$79 commodity tools. Perhaps $49–$99 with a recovered-orders report. | Competes with free and POS-bundled carts. Perhaps $99–$149 on the strength of the missed-call hook. | No market price. Nearest anchor is AI phone ordering at $150–$530; perhaps $149–$249 *if* it demonstrably takes orders without staff. |
| **Relative build effort (ASSUMPTION)** | Small — call it 1. | Roughly 4–6 times A. | Roughly 7–10 times A: everything in B, plus the conversation. |
| **What is hard** | Not the software. Detecting an unanswered call on the restaurant's existing phone line (depends on their phone company); registering each restaurant for business texting; the consent question. | Menu with options and combinations kept accurate; tax; payment and refunds; getting the order seen in the kitchen and acknowledged; pausing at rush. | Getting free-text orders right when menus have many options; ambiguity; knowing when to hand over; allergen questions; measuring accuracy; abuse. A wrong order is found at the counter. |
| **Depends on outside parties** | Phone company; texting carriers and registration; whoever runs the ordering page. | As A, less the page owner; plus a payment processor. | As B, plus an AI supplier. |
| **Running cost per restaurant per month (ESTIMATE)** | 300 texts × 1–2 segments × $0.013 = $3.90–$7.80; number $1.15; registration $1.50–$10 → **about $7–$19** | As A, plus status texts for 45 orders × 3 segments × $0.013 = $1.76 → **about $9–$21** (card fees fall on the restaurant) | As A, plus about 90 conversations × $0.30 = $27 and AI cost not established (assumed a few dollars) → **about $35–$50** |
| **Differentiation** | None in the mechanism. Possibly in restaurant-specific setup and the recovered-orders report. | Little: a cart is a commodity, and theirs already reaches the POS. | The only one of the three that is not already a commodity — and the one POS vendors are building toward by voice. |
| **Measuring recovered orders** | Weakest. We see calls, texts and link clicks. Orders are visible only if the restaurant exports them. | Good. We see the order and can tie it to the missed call. | Good, as B. |
| **Consent and compliance exposure** | The missed-call text (7a); texting registration (7b). | As A, plus card payments (7f), tax, refunds. | As B, plus AI disclosure (7d), allergen answers (7g), and keeping conversation records. |

One-time texting registration (about $19.50 per restaurant) and platform fixed costs are
excluded. All three fit inside the provisional $150–$300/month budget for a handful of
restaurants.

### The marketplace problem under option A

The owner observed that the one restaurant examined sends its "order online" button to a
marketplace listing. Where that is the case:

- **Where the order goes:** into the marketplace. The caller lands on a page that also
  offers delivery and shows competing restaurants.
- **Who earns:** the marketplace takes 6% on a pickup order and 15–30% if the caller
  chooses delivery instead [FETCHED, section 3a]. The marketplace also keeps the customer
  relationship.
- **Can it be measured:** barely. We can count clicks on the link. We cannot see the
  order, and the restaurant's marketplace reports will not tie an order to a missed call.
- **Does it fit the owner's objectives:** no. It recovers the sale but works against
  "increase repeat direct orders" and "establish a measurable financial benefit" — the
  benefit cannot be measured and part of it goes to the marketplace. It would have a
  restaurant paying us to send its phone customers to a marketplace.

**RECOMMENDATION:** run option A only where the link can go to a direct page. From the
local sample (section 16) that looks common: most restaurants found have a POS-branded
page or a marketplace-*powered* direct storefront, which the largest marketplace
provides commission-free with no monthly fee [FETCHED, section 3a]. A marketplace-only
restaurant could switch that storefront on; helping it do so is a setup favour, not a
product. If a restaurant will not, or its only page is a listing, it is a poor candidate
for the test.

### What the comparison shows [INFERENCE]

- **A is an experiment, not a product.** It is the cheapest way to learn whether the
  problem exists. Its mechanism is a commodity. A restaurant paying $49 for A says little
  about whether it would pay $199 for C.
- **B is the weakest commercial position of the three.** It costs several times A to
  build, and for most restaurants in the local sample it would replace a page that is
  already free and already connected to their kitchen with one that is neither. Its
  justification is measurement and control, and being the base that C needs.
- **C is where differentiation could exist, and where every hard problem lives.** It
  cannot be had without most of B (an order still has to be priced, recorded and sent to
  the kitchen). Its premium is unproven (10.5).
- The options are stages, not rivals: A's evidence decides whether B and C are worth
  building; B is C's foundation. The decision that matters is not "which option" but
  "what must A show before anything else is built" — section 12.

## 12. The smallest commercial experiment

**RECOMMENDATION.** Three steps, each cheaper than the next and each able to stop the
project. No product is built until the third, and even that needs almost none.

### Step 1 — Interviews (weeks 1–3, no software)

- **What:** 12–15 conversations with owner-operators across the three cities, using the
  guide in section 13a. No pitch.
- **By whom:** the owner, in person, mid-afternoon.
- **Measured:** how many raise phone or missed-order problems unprompted; what they pay
  for today; how many agree to share call logs.
- **Cost:** about 15–20 hours. No money.

### Step 2 — Call audit (weeks 3–6, no texts sent)

- **What:** for two to four willing restaurants, obtain two weeks of call records and
  order history and produce a one-page report: calls by hour, how many went unanswered,
  how many of those callers got through later or ordered anyway, and how many did not.
- **By whom:** the owner, with a spreadsheet.
- **Measured:** unrecovered missed callers per day during opening hours; the share of
  missed callers who recover by themselves (the baseline for 10.4).
- **Cost:** about 4–6 hours per restaurant. No money, unless a restaurant's phone service
  keeps no record of unanswered calls — then logging has to be arranged with its phone
  company, which is the first real onboarding obstacle and worth discovering now.
- **Why it matters commercially:** the report is the sales tool. An owner shown "you
  missed 61 order-hour calls last fortnight and 38 never came back" does not need a demo.
  An owner shown "you missed 9 and 7 came back" should not be sold anything.

### Step 3 — Paid concierge pilot (weeks 6–12, option A run by hand)

"Concierge" means delivering the service manually before building it. Here: missed-call
texting set up with an off-the-shelf tool of the commodity kind in section 3d, pointing
at the restaurant's existing direct ordering page, with the owner doing the setup and the
weekly counting by hand.

- **What:** one or two restaurants whose audit showed a real problem. Text a random half
  of missed callers; hold back the other half (section 13c). Run for four to six weeks.
- **The commercial test:** the restaurant pays something up front — RECOMMENDATION: $99
  for the pilot period — and signs a one-paragraph statement that it will continue at a
  stated monthly price if a stated number of orders is recovered. Money before results
  is the signal; enthusiasm is not.
- **By whom:** the owner; about 3–4 hours a week.
- **Measured:** missed calls; texts sent; orders placed by texted callers versus held-back
  callers; average order value; whether the restaurant pays and continues.
- **Cost (ESTIMATE):** tool $17–$79/month; texts a few dollars; a lawyer's review before
  any text is sent (cost not established — get a quote); the owner's time.

### Pass and fail — RECOMMENDATION, for the owner to adjust

The thresholds come from this arithmetic (all inputs ASSUMPTIONS to be replaced by
audit data): an average pickup order of $30; about $20 of that left after food and
packaging; a restaurant needing to earn back at least three times a $149 fee, so about
$450 a month, so about 23 truly recovered orders a month. If 10–20% of texted callers
order who otherwise would not have, that needs 115–230 unrecovered missed callers a
month — **roughly four to eight a day.** At a $99 fee earned back twice, about 10
recovered orders a month, so two to three unrecovered missed callers a day.

| Step | Pass | Fail |
|---|---|---|
| Interviews | At least 4 of 12 owners raise phone or missed-order problems before being asked, and at least 3 share call data | Fewer than 2 raise it; or none will share data |
| Call audit | At least 2 audited restaurants show 4 or more unrecovered missed callers a day in opening hours | No audited restaurant reaches 2 a day; or more than about 75% of missed callers recover unaided |
| Paid pilot | At least 1 restaurant pays up front; texted callers order measurably more often than held-back callers; at least 10 incremental orders a month; the restaurant continues at $99 or more without a discount | Of about 10 restaurants asked, none pays anything; or fewer than 5 incremental orders a month; or the restaurant declines to continue |

A pass at step 3 establishes willingness to pay for *recovered orders*. It does not
establish willingness to pay conversational-ordering prices. That needs the second test
in 10.5 and should be decided after step 3's numbers exist.

### To clear with a lawyer before any automated text is sent

1. Whether one automated text to a caller who was not answered requires that caller's
   prior consent under federal law and California law, and whether a text containing an
   ordering link counts as marketing. My research did not settle this (7a); the only
   commentary found was not from a law firm, and federal district courts are reported to
   be split on how the rules apply to texts [SNIPPET, law-firm litigation trackers].
2. If consent is needed, whether a caller-requested text is acceptable — for example the
   caller hears a short greeting and presses a key to be sent the link. This changes the
   experiment's design and its conversion rate, so it must be known first.
3. Required content and limits: naming the restaurant, opt-out wording, hours of sending,
   honouring opt-outs.
4. Who is legally the sender — the restaurant or the owner's company — and how the pilot
   agreement divides responsibility.
5. How the pilot is described for carrier texting registration. Each restaurant must be
   registered as its own brand [FETCHED] <https://support.telnyx.com/en/articles/5593977>,
   and registration is reported to take from days to about three weeks [SNIPPET]. Whether
   "the customer called us" satisfies the carriers' opt-in expectations is not
   established.
6. Whether the owner may receive a restaurant's call records and order history
   containing customers' phone numbers, and what must be done first (for example
   replacing numbers with codes before the data leaves the restaurant).

Steps 1 and 2 send no messages and can begin before the lawyer's answer.

## 13. Customer discovery kit

**Moved on 2026-12-12.** The kit now lives in one place:
[customer-discovery-kit.md](customer-discovery-kit.md) (status `Draft`). It was broadened
from missed-call recovery to the whole multichannel vision, and the earlier text here was
removed so that two copies cannot drift apart.

Where earlier sections of these notes cite section 13, read:

| Earlier reference | Now in the kit |
|---|---|
| 13a, interview guide (and "questions 7–9" on what restaurants pay for, tried, and how they buy) | Section 2; those topics are now questions 10–13 |
| 13b, data to ask for and how to read it | Section 3 |
| 13c, telling a recovered order from one that would have happened anyway | Section 4, "Counting what a pilot caused" |
| Qualification criteria (new) | Section 1 |
| Pilot terms outline and recording sheet (new) | Sections 4 and 5 |

## 14. Can this reach $12,000 monthly recurring revenue with one founder?

**Note, 2026-12-12:** the owner removed the $12,000 target on 2026-12-12; this section is retained as research history only and is not a criterion for any decision.

**Locations needed:** $12,000 ÷ $99 = 122; ÷ $149 = 81; ÷ $249 = 49.

**Churn.** The only figure found is 18–40% a year for small-restaurant software, from a
single vendor blog [SNIPPET, section 4e]. As monthly rates: about 1.6% to 4.2%.

**The ceiling.** With steady sales, the customer count stops growing when monthly losses
equal monthly sign-ups. That ceiling is sign-ups per month ÷ monthly churn:

| New paying locations per month | Ceiling at 18%/yr churn | Ceiling at 40%/yr churn |
|---|---|---|
| 1 | 61 | 24 |
| 2 | 122 | 48 |
| 3 | 183 | 72 |
| 4 | 244 | 96 |

**Months to reach the target** (count after t months = ceiling × (1 − (1 − churn)^t)):

| Price → locations | 2 a month | 3 a month | 4 a month |
|---|---|---|---|
| $249 → 49 | 31 months at low churn; never quite at high (ceiling 48) | 19 / 27 months | faster |
| $149 → 81 | 66 months at low churn; never at high | 35 months; never at high (ceiling 72) | 24 / 44 months |
| $99 → 122 | never at either | 66 months at low; never at high | 42 months at low; never at high |

**A plausible sign-up rate — ASSUMPTION, no published evidence.** The owner's provisional
target of 5–10 paying customers in six months is 1 to 1.7 a month. For one person
selling on foot in 15–20 hours a week that also cover building and support, I would
treat 1–2 a month as the realistic range and 3 or more as needing a second channel
(referrals at scale, a reseller, or multi-location owners, where one sale is two or
three locations). At 1.5 a month the ceiling is 91 locations at low churn and 36 at
high.

**Support load — ASSUMPTION.** At half an hour to an hour per restaurant per month in
steady state (menu changes, questions, incidents), 50–80 restaurants is 25–80 hours a
month, or 6–20 hours a week. At the upper end that is the whole of the available time,
before any selling or building, and it peaks on the same evenings for every customer.

**Gross margin** is not the constraint for options A–C: variable cost is $7–$50 per
restaurant (section 11). Voice would change that (section 4c).

**Verdict — ASSUMPTION resting on the arithmetic above.**

*Not realistic:* at 15–20 hours a week, at text-back prices ($99–$149), selling one or
two restaurants a month. The ceiling sits below the target or takes five years or more
to approach, and support alone absorbs the hours.

*Realistic only if most of these hold:*
1. The average price is near $249 per location — which commodity text-back cannot
   command, so it requires the conversational or order-taking product to be both built
   and proven to earn its price.
2. Churn is at the low end. That means selling to established restaurants, not new ones.
3. Sign-ups reach three or more a month through a channel that does not consume the
   founder's hours one visit at a time.
4. Onboarding and support are close to hands-off — which argues for linking to what the
   restaurant already has, and against maintaining a menu for every customer by hand.
5. The founder goes full-time at some point between about 20 and 40 customers.

*The owner's six-month target* of $500–$2,000 MRR from 5–10 customers is consistent with
this arithmetic and is the right thing to aim at. It is 4–17% of the long-term goal. The
honest framing is that the six-month test is whether the *first* condition for $12,000
— a product restaurants pay $149 or more for and keep — can be shown at all.

## 15. Stop or change signals

Each is tied to something the interviews or the experiment will measure. Thresholds are
RECOMMENDATIONS for the owner to adjust before starting, not afterwards.

| # | Finding | Measured by | Implication |
|---|---|---|---|
| 1 | Fewer than 2 of 12 owners raise phone or missed-order problems unprompted | Interviews | The problem ranking is wrong. Re-rank from what they *did* raise before building anything. |
| 2 | Most missed callers recover unaided — more than about 75% get through later or order anyway | Call audit | Little is being lost. Stop the missed-call wedge. |
| 3 | No audited restaurant has 2 or more unrecovered missed callers a day | Call audit | Not enough value to support even $99. Change segment (busier restaurants) or stop. |
| 4 | Texted callers order no more often than held-back callers after about 300 missed calls | Pilot | The text does not work. Stop this mechanism. |
| 5 | Of about 10 restaurants with a demonstrated problem, none pays anything up front | Pilot recruitment | No willingness to pay. This is the owner's own central test; treat as stop. |
| 6 | A pilot restaurant sees the recovered orders and still declines to continue at $99 | End of pilot | Value is real but not worth paying for, or they will do it themselves cheaper (10.6). |
| 7 | Most target restaurants cannot supply call data, or their phone service cannot pass on unanswered calls | Audit recruitment | Onboarding is not feasible for this segment without a phone change. Material change. |
| 8 | Half or more of the restaurants interviewed are already offered text-back or AI answering by their POS vendor at little or no cost | Interview question 7 | The cheaper existing solution is already in the building. Change segment, or change to something the POS does not do. |
| 9 | The lawyer says prior consent is required, and the caller-requested variant cuts conversion to a point where signal 3 or 4 fails | Legal review, then pilot | The wedge as conceived is not available. Material change. |
| 10 | Winning a paying customer takes more than about 10 hours of the founder's time, or fewer than 1 a month is signed after three months of trying | Sales tally (10.7) | Selling costs more than one founder can sustain. Change the price, the channel, or the goal. _(Edited by the main session 2026-12-12: the original wording cited the $12,000 target, which the owner has removed.)_ |
| 11 | Steady-state support exceeds about an hour per restaurant per month | Time log during pilots | The business does not fit one part-time person beyond about 15–20 customers. |
| 12 | For conversational ordering, when tested: more than about 1 order in 10 needs staff correction, or fewer callers finish an order by conversation than by link | A later C test | Conversation is costing accuracy or sales. Keep it out of the ordering path. |
| 13 | Pilot restaurants stop looking at orders from a second screen within 60 days | A later B or C pilot | Confirms section 5, item 4. POS integration becomes the first requirement or the product stays link-only. |

Signals 1–6 can all be reached within about twelve weeks and before substantial
development.

## 16. Segment ranking and a small local check

### 16a. Ranking — ASSUMPTION; mostly [INFERENCE]

| Rank | Segment | Telephone order volume | Likely missed-call pain | Willingness to pay | Notes |
|---|---|---|---|---|---|
| 1 | Indian (independent, takeout and catering) | Unknown. No published figure. | Plausible: complicated orders (spice levels, breads, family meals) make calls long, and catering enquiries compete for the same phone. | Moderate: larger orders, and catering makes a single lost call expensive. | Most numerous independents in the local sample. Several already on a modern POS. Rank rests on local density and order size, not on evidence of phone volume. |
| 2 | Independent pizza | Best documented: 65% of surveyed operators get more orders by phone than online (2020) [FETCHED] | Plausible at peak: orders bunch tightly on weekend evenings. | Proven that pizzerias buy ordering technology — which is also the problem. | The most heavily served segment: specialist ordering platforms and most AI phone vendors target it. Few true independents in the local sample; mostly chains and franchises. |
| 3 | Chinese takeout | Probably high (takeout-led); no figure found. | Plausible. | Probably lowest: low prices, thin margins. | Several in the sample already use a free commission-free storefront. |
| 4 | Thai | Unknown. | One public review in the sample area says staff "do not answer the phone during dinner time" [SNIPPET] — an anecdote, not data. | Unknown. | Smaller number of restaurants. |
| 5 | Mediterranean | Unknown. | Unknown. | Unknown. | Locally the sample found chains and franchises; I found no independent with its own site. Weakest candidate here. |

**A stronger way to choose than cuisine — RECOMMENDATION:** select by behaviour. The best
prospects are restaurants of any cuisine that (a) show a phone number as the way to
order, (b) have public reviews complaining the phone is not answered, (c) are visibly
busy for takeout on weekend evenings, and (d) have been open several years. All four can
be checked for free before a visit. Whether the owner has a personal tie to one cuisine
community matters more than any row in the table and is asked in section 17.

### 16b. Local desk check — public web pages only, nobody contacted

**Read this as a small, biased sample.** I could open only three restaurants' own
websites; marketplace and POS-hosted pages refused automated access. For the rest, the
entry records which ordering pages a web search surfaced — not what the restaurant's own
"order online" button does. "No own site found" means a search did not find one, not
that none exists. Restaurants with no web presence cannot appear at all. Fourteen
restaurants are listed because several turned out to be franchises.

| # | Restaurant, city | Cuisine | Where direct online ordering leads | Phone for orders | Evidence |
|---|---|---|---|---|---|
| 1 | Thai Cafe, Tracy | Thai | Own domain, with its own cart and online checkout | Number listed; site steers to online ordering | [FETCHED] <https://www.thaicafetracy.com> |
| 2 | Himalayan Kitchen, Tracy | Indian / Nepalese | Own site → an ordering page hosted by what appears to be its POS vendor; also has a marketplace-powered direct storefront | Number listed, plus a WhatsApp number for catering | [FETCHED] <https://www.himalayankitchentracy.com> |
| 3 | Tandoori Pizza, Mountain House | Indian-style pizza (franchise) | Own site → an ordering page hosted by a POS vendor | "Call Now" button | [FETCHED] <https://tandooripizza.com/mountain-house> |
| 4 | Dhaba Indian Cuisine, Tracy | Indian | POS-vendor ordering page; no own site found | Not seen | [SNIPPET] |
| 5 | Sansar Indian Cuisine, Tracy | Indian | POS-vendor ordering page, plus several marketplaces; no own site found | Number on listings | [SNIPPET] |
| 6 | The restaurant the owner examined, Tracy | Indian | Marketplace listing (owner's observation); my search found no own site, only directory and marketplace entries | Number on listings | CONFIRMED observation + [SNIPPET] |
| 7 | T Hub Cafe, Mountain House | Indian | POS-vendor ordering page | Not seen | [SNIPPET] |
| 8 | Fortune Garden, Tracy | Chinese | Marketplace listing only; no own site found | Listing says call ahead for pickup | [SNIPPET] |
| 9 | Mei Mei Chinese Food, Tracy | Chinese | Marketplace-powered direct storefront | Not seen | [SNIPPET] |
| 10 | Hong Kong Restaurant, Manteca | Chinese | Marketplace-powered direct storefront | Not seen | [SNIPPET] |
| 11 | Taiwan Delight, Manteca | Chinese / Taiwanese | POS-vendor ordering page | Not seen | [SNIPPET] |
| 12 | Mani Thai Cuisine, Manteca | Thai | Marketplace-powered direct storefront, plus marketplaces; no own site found | Not seen | [SNIPPET] |
| 13 | Milano Pizza, Tracy | Pizza | Page on a pizza-specialist ordering platform; no own site found | Number on listing | [SNIPPET] |
| 14 | Ferroni's Pizza, Manteca | Pizza | Own branded ordering app, plus marketplaces | Not seen | [SNIPPET] |

"Marketplace-powered direct storefront" means a page on the marketplace's separate
direct-ordering domain. [INFERENCE] I identify these as the commission-free product of
section 3a because their store numbers match the same restaurants' marketplace listings;
I could not open the pages to confirm.

**What the sample suggests — ASSUMPTION, from 14 restaurants:**

1. **Almost every restaurant found already has a direct online ordering page.** Six run
   on a POS vendor's page (one of them also has a storefront), three on a
   marketplace-powered storefront, one on a specialist platform, two on their own cart or
   app. Only two (rows 6 and 8) appear to have a
   marketplace listing and nothing else. "Lack of direct online ordering", fifth in the
   owner's ranking, may be rare here — which weakens option B and helps option A.
2. **The restaurant the owner examined may be the exception, not the rule.**
3. **Several of these restaurants run a modern POS whose vendor sells, or is about to
   sell, phone answering** (section 3e). Question 10.6 is live for them.
4. **Few have a website of their own.** The ordering page often *is* their web presence.
5. One Indian restaurant publishes a WhatsApp number for catering. One data point; it
   says the channel exists in this community for enquiries, not that customers want to
   order on it.

**For the owner — a better check than mine, about an hour:** for 30 restaurants, open
the map listing on a phone, tap the website and "order" buttons, and record where each
leads, whether a phone number is offered for orders, and any review mentioning the
phone. It will be more accurate than this table and doubles as the prospect list.

## 17. Question backlog (revised 2026-12-12, after Round 2 and research round 3)

This replaces section 9 and the earlier version of this section. Groups of at most five
related questions, most important first.

**Removed as answered.** In Round 1: whether a first customer exists (none), marketplace
dependency (secondary). In Round 2: personal connections (none confirmed; the owner
handles outreach); interviewing before building (the two now run in parallel); asking
for money before a product exists (demonstration first; a free or discounted pilot is
acceptable); the lawyer, and what happens if consent is required (legal later;
customer-initiated routes, section 21; the legal questions are logged as Q-002 to Q-007);
the provisional figures (retained as flexible assumptions); and every question that
rested on the $12,000 target (removed). In Round 3: whether learning may shape the
prototype (yes — the prototype and tie-breaks only); whether the website-chat engine is
already adopted as the prototype (no — one candidate, to be weighed against this
research; that weighing is section 20, and the choice is now question 1 below); and
which menu the prototype uses (a fictional restaurant with a realistic menu).

**Provisional from Round 3:** that the brief defines a prototype scope now and leaves the
commercial MVP undecided (taken as yes; the main session has put it back to the owner).

Questions only a restaurant can answer are in
[customer-discovery-kit.md](customer-discovery-kit.md).

### Group 1 — What is built first and what is sold first (needed before a brief can be written)

1. Having seen the assessment in section 20, do you adopt "a shared conversational
   ordering engine with website chat as its first interface" as the prototype — and
   should a spoken interface, used only in controlled demonstrations, be the second
   thing built on it before you show it widely, or do you want to stay with text?
   *Why: you said the candidate was to be weighed against this research; it now has
   been. The spoken interface is recommended for a commercial reason: the only evidence
   of restaurants paying is for the phone.*
2. Which cuisine should the fictional prototype menu imitate?
   *Why: a demonstration lands best when the order looks like the owner's own, so the
   menu should match the restaurants you intend to visit first, and be as awkward as
   theirs (options, spice levels, family meals).*
3. Should the first thing you sell **replace** a restaurant's ordering (your menu, your
   cart, your staff screen — orders arrive outside its POS) or **add to** what it has
   (orders arrive in the system the kitchen already watches, or on its existing ordering
   page)? Adding is open to a one-person company today on only one of the three common
   POS systems, and there only for orders paid in advance (section 19).
   *Why: it decides the segment, the sales pitch, and most of the build. Research cannot
   choose; it is a bet about what restaurants will tolerate.*
4. Which problem do you want to lead with when you sell: the phone (calls unanswered,
   staff tied up taking orders) or a new way for customers to order (typed
   conversation)? And if the phone: may AI voice be in the first product you sell —
   accepting that it needs the legal review first (Q-003) and someone reachable on
   Friday and Saturday evenings — or must the first sold product avoid voice?
   *Why: the phone has the only evidence of payment and the worst fit for one person.
   The prototype may be website chat; what is sold first need not be.*
5. After a demonstration, what must a restaurant do for you to count its interest as
   real: share two weeks of data, sign the pilot outline, or pay something?
   *Why: a favourable reaction to a demo is not willingness to pay; the bar has to be
   set before the first demo, not after.*

### Group 2 — How the assistant behaves (needed for the prototype's requirements too)

1. Should the assistant always say at the outset that it is automated? What did "natural
   human-like" mean to you?
   *Why: disclosure rules and current lawsuits (7c, 7d; Q-003).*
2. Should the assistant ever answer allergen or dietary questions, or always refer the
   customer to staff?
   *Why: the highest-severity error available (7g; Q-007).*
3. Should conversations be kept — for what purpose, and for how long?
   *Why: retention and reuse are at the centre of the lawsuits in 7c, and the prototype
   needs transcripts to measure accuracy.*
4. Which languages matter for the restaurants you expect to serve?
   *Why: a requirement, and possibly the differentiator (section 3f).*
5. When the assistant cannot cope, or the customer asks for a person, and no member of
   staff is free — what should happen?
   *Why: "human staff intervention" is on the capability list, and the rush is exactly
   when nobody is free.*

### Group 3 — The commercial test and when to stop

1. What pilot price and what regular price should the pilot outline state (kit,
   section 4)? Free, or discounted and credited against the first month?
   *Why: the price afterwards has to be said before the pilot starts.*
2. Which of the stop signals in section 15 would actually make you stop, and which would
   make you change course instead? (Signal 10 referred to the removed revenue target and
   needs restating by you.)
   *Why: separates the product from the commitment to it.*
3. Is there a date or an amount spent at which you would stop if no restaurant is paying?
   *Why: a limit set in advance.*
4. If the evidence supports only a small, service-heavy local business, is that worth
   having?
   *Why: with the revenue target removed, "long-term commercial potential" needs a floor
   only you can set.*
5. By what date do you want to decide what the MVP is?
   *Why: fixes the length of commercial discovery while the prototype proceeds.*

### Group 4 — Pricing and the commercial model

1. Would you consider charging by result or by usage — a fee per order, or a fee that
   rises with call minutes — rather than a flat subscription?
   *Why: voice cost scales with minutes (section 4c); "pay for measurable profit" fits a
   result fee but only where orders can be counted.*
2. Is hands-on setup something you would charge for separately?
   *Why: much of the early advantage is service (10.6); unpaid, it limits how many
   customers one person can take.*
3. Is there a monthly price above which you believe these restaurants will say no?
   *Why: bounds which strategies can ever pay for themselves.*
4. Would you sell to two- and three-location owners in the first year?
   *Why: one sale, several locations; it also changes what the product must do.*
5. Who should take customers' payments if checkout is built — the restaurant's own
   payment account, or your company? And is pay-at-pickup essential in the first thing
   sold, or may it accept only orders paid in advance?
   *Why: decides who carries payment compliance, refunds and tax (7f; Q-006). The one
   open route into a POS shows the kitchen only paid orders (section 19), and
   pay-at-pickup carries the no-show risk (section 5, item 9).*

### Group 5 — Company basics, and enquiries only you can make

1. Will you ask, in your own name, what a one-person company can obtain from the POS
   vendors that gate access and from one middleware vendor (section 19f)? Accepting any
   developer or partner terms is a commitment only you can authorise.
   *Why: it is the largest unknown that a few emails could reduce.*
2. Will you commit to being reachable on Friday and Saturday evenings during a pilot?
   You have said this is unconfirmed.
   *Why: sets the support promise in the pilot outline.*
3. When the service or a supplier is down during dinner, what must the restaurant fall
   back to?
   *Why: defines the minimum safe behaviour of anything built.*
4. Does the company carry, or plan to carry, professional liability and cyber insurance?
   *Why: privacy, payment and allergen exposure.*
5. Is there anything you have already said or promised to any restaurant?
   *Why: promises are constraints.*

---

**Product-manager research round 3 — sections 18 to 22.** Written 2026-12-12 by
`product-manager` after the owner's Round 2 response and strategic correction. Sources
checked 2026-12-12. Labels are those at the top of this file; evidence tags [FETCHED] /
[SNIPPET] / [INFERENCE] are as defined before section 3. Evidence from sections 3–16 is
reused and cited by section number, not repeated.

Ground rules for this round:

- **Nothing below is CUSTOMER-VALIDATED.** Market research says what vendors sell and
  what platforms permit. It does not say what a restaurant in Tracy will pay for.
- The $12,000 revenue target is not used anywhere below. Strategies are judged on demand,
  willingness to pay, unit economics, retention, differentiation, operational scalability
  and long-term potential, as the owner directed.
- **Learning value is rated in its own table and is never added to a commercial rating.**
  The owner confirmed in Round 3 that learning may decide what the prototype is and break
  ties, while production investment and launch are decided on commercial evidence alone.
  Where a strategy is attractive mainly because it is interesting to build, I say so.
- No MVP is proposed and no technology or supplier is chosen. Companies are named in
  section 19 because restaurants already run their systems; what those systems permit is
  a market fact, not a design.
- I am not a lawyer. Legal points are questions, logged as Q-002 to Q-007 in
  [open-questions.md](open-questions.md).

**Sources new in this round**

| Ref | What it is | Tag | URL |
|---|---|---|---|
| T1 | Toast, integration partnership process | [FETCHED] | <https://doc.toasttab.com/doc/devguide/integrationDevProcess.html> |
| T2 | Toast, API overview (which integration types may write) | [FETCHED] | <https://doc.toasttab.com/doc/devguide/apiOverview.html> |
| T3 | Toast, integration types | [FETCHED] | <https://doc.toasttab.com/doc/devguide/apiIntegrationTypes.html> |
| T4 | Toast support, standard API access | [FETCHED] | <https://support.toasttab.com/en/article/Standard-API-Access> |
| S1 | Square, Orders API: what it does | [FETCHED] | <https://developer.squareup.com/docs/orders-api/what-it-does> |
| S2 | Square, paying for orders | [FETCHED] | <https://developer.squareup.com/docs/orders-api/pay-for-orders> |
| S3 | Square developer forum, unpaid orders not shown on the POS | [SNIPPET] | <https://developer.squareup.com/forums/t/unpaid-orders-to-appear-on-square-pos/18775> |
| S4 | Square developer forum, no approval needed for an unlisted production app | [SNIPPET] | <https://developer.squareup.com/forums/t/do-we-need-to-get-approved-to-use-our-square-integration-in-production/8413> |
| S5 | Trade press, Square's ordering apps inside two general-purpose AI assistants (1 July 2026) | [FETCHED] | <https://venturebeat.com/technology/restaurants-can-now-accept-orders-placed-directly-from-chatgpt-and-claude-thanks-to-squares-new-low-fee-no-setup-integration> |
| C1 | Clover, app approval process | [FETCHED] | <https://docs.clover.com/docs/developer-app-approval> |
| C2 | Clover, developer account approval | [FETCHED] | <https://docs.clover.com/dev/docs/developer-account-approval> |
| C3 | Clover, app approval FAQ | [FETCHED] | <https://docs.clover.com/dev/docs/app-approval-and-app-market-faqs> |
| C4 | Clover, developer page (70% royalty to developers) | [SNIPPET] | <https://clover.com/developers> |
| M1 | Checkmate, developer marketplace | [FETCHED] | <https://itsacheckmate.com/marketplace/developers> |
| M2 | Deliverect, becoming an integration partner | [SNIPPET] | <https://developers.deliverect.com/docs/become-an-integration-partner> |
| M3 | Olo, Omnivore POS API | [FETCHED] | <https://www.olo.com/omnivoreapi> |
| M4 | A middleware set-up form listing per-location fees and "3–6 weeks" | [SNIPPET] | <https://form.jotform.com/93005564956160> |
| N1 | Ordering vendors' non-integrated delivery of orders (app, printer, email, SMS, fax) | [SNIPPET] | <https://allsetnow.com/help/for-restaurants/setup/what-order-protocol-can-i-choose-to-receive-orders-posprinter-integration-tablet-email-sms-or-fax>, <https://merchants.doordash.com/en-us/blog/online-ordering-pos-integration> |
| W1 | An ordering platform's AI chat feature | [FETCHED] | <https://www.restajet.com/ai-support> |
| W2 | Usability study of chatbots, 8 participants, 2018 | [FETCHED] | <https://www.nngroup.com/articles/chatbots/> |
| W3 | Academic studies of chat against menu or graphical interfaces (2021–2023) | [SNIPPET] | <https://eld.bl.uk/catalog/100148539178_0x000001>, <https://umtl.cs.uni-saarland.de/paper_preprints/Flohr-Kalinke-Krueger-Wallach_2021_Chat-or-Tap_MobileHCI.pdf>, <https://arxiv.org/pdf/2306.09649> |
| U1 | Trade press, a funded voice-and-text vendor's expansion (Aug 2026) | [FETCHED] | <https://restauranttechnologynews.com/2026/08/palona-ai-expands-beyond-voice-ordering-with-new-restaurant-operations-platform-and-20-million-in-funding/> |
| U2 | Review site, voice-plus-text product at about $450 a month | [SNIPPET] | <https://www.perfectvenue.com/post/kea-ai-review> |
| D1 | Vendor survey of 1,000 consumers on ordering technology (Dec 2022) | [FETCHED] | <https://www.restaurantdive.com/news/Survey-79-percent-diners-expect-technology-ordering-from-casual-restaurants/638589/> |
| D2 | Trade press on automated phone ordering (Oct 2022) | [FETCHED] | <https://restaurantdive.com/news/automated-phone-tech-may-ease-restaurant-labor-boost-consistency/633446> |
| D3 | A phone-menu product that texts an ordering link at the caller's request | [FETCHED] | <https://hazlnut.com/hazlvoice-lite> |
| G1 | Toast, ordering through a maps assistant (Aug 2026) | [SNIPPET] | <https://pos.toasttab.com/news/toast-google-ask-maps-integration> |

Could not open (access refused): Toast's partner application page and a Toast community
thread on connecting a custom ordering site. What Toast's partner terms cost is therefore
not established.

## 18. Six product strategies, evaluated independently

### 18.0 How to read this section

The six strategies are not six things of the same kind, and that shapes what a
comparison can say [INFERENCE]:

- **A, B, C and D** are each a way an order *starts*: a missed call, an answered call, a
  text conversation, a web page.
- **E** is all of them together on one platform that the restaurant adopts as its
  ordering system. It is the owner's long-term vision.
- **F** is a choice about where an order *lands* — in the system the restaurant already
  runs, instead of in ours. It can be combined with any of A–D.

Each is assessed on its own merits below, as asked. Each table gives a rating, a short
judgement, and its label and evidence. **Ratings run in one direction: Strong means
favourable to a one-person company on that criterion.** So "Existing competition: Weak"
means the field is crowded, and "Regulatory exposure: Weak" means the exposure is high.
Learning value is the last row of each table, set apart, and is not part of the
commercial picture.

### 18.1 Strategy A — Missed-call recovery

An unanswered caller is offered a way to order. Value proposition: recover potentially
lost orders.

| Criterion | Rating | Judgement | Label and evidence |
|---|---|---|---|
| Customer pain severity | Unknown | Plausible and unmeasured. People say they give up on a restaurant that does not answer, but nobody has measured how many call back or order another way, and there is no local call data. | ASSUMPTION. Vendor-commissioned survey [FETCHED, 10.1]; no evidence of actual loss (10.4). |
| Existing competition | Weak | A commodity: generic tools at $17–$79 a month, and bundled into voice and messaging suites. | MARKET RESEARCH [SNIPPET, 3d]. |
| Willingness to pay | Weak | The anchor is $17–$79. Perhaps $49–$99 with a report of orders recovered. | MARKET RESEARCH for the anchor; ASSUMPTION for any premium (section 11). |
| Development complexity | Strong | The smallest of the six. What is hard is not software: knowing that a call went unanswered on the restaurant's existing line. | ASSUMPTION [INFERENCE, section 11]. |
| Integration requirements | Moderate | The restaurant's phone company; business-texting registration for each restaurant; nothing with the POS when the link goes to an existing page. | MARKET RESEARCH [FETCHED, 7b; section 12]. |
| Regulatory exposure | Weak | Consent for the text is unresolved, and damages are per message. By the owner's rule it cannot be switched on until resolved (Q-002). A version where the caller asks for the text (21, row 5) may avoid the question — for a lawyer. | CONFIRMED (the rule); MARKET RESEARCH [SNIPPET, 7a]. |
| Operating costs and gross margins | Strong | About $7–$19 per restaurant per month. A high percentage margin on a small price. | ESTIMATE: fetched unit prices, assumed volumes (section 11). |
| Customer acquisition difficulty | Moderate | Easy to explain. Hard to prove without the restaurant's own call data. Easy for the restaurant to buy elsewhere. | ASSUMPTION [INFERENCE, 10.6, 10.7]. |
| Competitive defensibility | Weak | None in the mechanism. | ASSUMPTION [INFERENCE, 3d, 10.6]. |
| Suitability for a solo founder | Strong, but blocked | Small, cheap, and when it fails the restaurant is where it is today. Not launchable until Q-002 is answered. | ASSUMPTION [INFERENCE]. |
| Long-term expansion potential | Moderate | A trigger inside a larger product, not a business. This is the owner's own position. | CONFIRMED (owner, Round 1) + ASSUMPTION. |
| *Learning value — separate* | *Weak* | *Little AI. Some telephony and messaging experience.* | *ASSUMPTION.* |

### 18.2 Strategy B — AI telephone ordering

An automated assistant answers the phone and takes the order. Value proposition: reduce
staff workload and handle calls that arrive together.

| Criterion | Rating | Judgement | Label and evidence |
|---|---|---|---|
| Customer pain severity | Moderate | The best-evidenced pain of the six, and still indirect: the phone remains a large ordering channel, and many vendors sell against it. No local data. | MARKET RESEARCH: 40% of takeout orders by phone or in person in one survey [FETCHED, section 5 item 11]; pizza survey [FETCHED, 10.1]. Not validated with any restaurant. |
| Existing competition | Weak | The most crowded category found: funded specialists, many small entrants, and POS vendors adding it to their plans. | MARKET RESEARCH [FETCHED, 3b, 3e]. |
| Willingness to pay | Strong | The only strategy with published prices that restaurants demonstrably pay: about $150–$530 per location per month. That is willingness to pay *those vendors*, not a newcomer. | MARKET RESEARCH [FETCHED, 3b]. |
| Development complexity | Weak | The hardest. Speech must be understood over kitchen and street noise, in real time, with interruptions, and a mistake is made live in front of a customer. | ASSUMPTION [INFERENCE]; consistent with 2022 reports that only a minority of callers completed orders with a phone bot [FETCHED, D2 — old, before current AI]. |
| Integration requirements | Weak | The restaurant's phone line; a text channel for payment links and confirmations; and the market expects orders to arrive in the POS (competitors lead with it). | MARKET RESEARCH [FETCHED, 3b, 3e; section 19]. |
| Regulatory exposure | Weak | The sharpest of the six: vendors of AI phone ordering are being sued under a state recording law; AI-disclosure laws are spreading (Q-003). | MARKET RESEARCH [FETCHED, 7c; SNIPPET, 7d]. |
| Operating costs and gross margins | Weak | About $0.10–$0.30 a minute. A flat price can lose money on a busy restaurant, and calls that are not orders cost the same. | ESTIMATE: partly fetched unit prices, assumed volumes (4b, 4c). |
| Customer acquisition difficulty | Moderate | Owners recognise the problem without explanation. But the competition has sales teams and listings in POS marketplaces. | ASSUMPTION [INFERENCE, 4e]. |
| Competitive defensibility | Weak | None against generalists or the POS vendors. Possibly some in a narrow cuisine or language the generalists serve badly — a hypothesis. | ASSUMPTION [INFERENCE, 3f]. |
| Suitability for a solo founder | Weak | It fails at 7pm on a Friday, on the restaurant's main line, when one person is least available. | ASSUMPTION [INFERENCE, 7i]; the owner's weekend availability is unconfirmed (Round 2). |
| Long-term expansion potential | Strong | The phone is where the orders and the staff cost are; a product that holds the phone can add the other channels. | ASSUMPTION [INFERENCE], against the trend in 3e. |
| *Learning value — separate* | *Strong* | *The widest of the six: real-time AI, telephony, evaluation, reliability under load.* | *ASSUMPTION.* |

### 18.3 Strategy C — Conversational text ordering (SMS, WhatsApp)

A customer orders by exchanging messages with an assistant. Value proposition: order
through natural conversation.

| Criterion | Rating | Judgement | Label and evidence |
|---|---|---|---|
| Customer pain severity | Unknown | It is not clear whose pain this is. No restaurant is known to complain that customers cannot text an order, and a diner who wants to avoid a call already has a web page. | ASSUMPTION. I found no evidence of the pain. In one vendor survey 8% of 18–29-year-olds and about 18% of people in their thirties said they would use text ordering [FETCHED, D1 — 2022, stated intent]. |
| Existing competition | Moderate | Thin, which is ambiguous. No standalone product for independents was found; it is sold as an addition to voice by funded vendors. | MARKET RESEARCH [SNIPPET, 3c; U2; FETCHED, U1]. |
| Willingness to pay | Unknown | No price exists for it alone. The one figure found bundles it with voice at about $450 a month. | MARKET RESEARCH [SNIPPET, U2]; nothing else. |
| Development complexity | Moderate | The conversation must get complicated orders right, but text forgives delay and allows correction. No real-time speech. | ASSUMPTION [INFERENCE, section 11]. |
| Integration requirements | Moderate | Business-texting registration for each restaurant, with a wait; verification for WhatsApp; and a route for the order to the kitchen. | MARKET RESEARCH [FETCHED, 7b, 7e; section 12]. |
| Regulatory exposure | Moderate | If the customer writes first, the consent problem of strategy A may not arise — to be confirmed (Q-002, Q-004). Registration, WhatsApp policy, disclosure and record-keeping remain (Q-003, Q-005). | ASSUMPTION [INFERENCE]; questions logged. |
| Operating costs and gross margins | Strong | About $0.30 an order by SMS; WhatsApp replies free up to a monthly cap. | ESTIMATE on fetched unit prices (4b). |
| Customer acquisition difficulty | Weak | Two sales, not one: the restaurant must buy it, and then the restaurant's customers must learn there is a number to text (section 21). | ASSUMPTION [INFERENCE]. |
| Competitive defensibility | Weak | Voice vendors add it as a feature on the same phone number. | MARKET RESEARCH [SNIPPET, 3c] + [INFERENCE]. |
| Suitability for a solo founder | Moderate | Buildable and cheap to run, and failures are slower and quieter than on the phone. The difficulty is demand, not delivery. | ASSUMPTION [INFERENCE]. |
| Long-term expansion potential | Moderate | The same ordering logic can later speak. As a channel by itself, its size is unknown. | ASSUMPTION [INFERENCE]. |
| *Learning value — separate* | *Strong* | *Conversational and agentic AI and its evaluation, without telephony. This is the strategy whose attraction is mainly that it is interesting to build.* | *ASSUMPTION.* |

### 18.4 Strategy D — AI-powered website ordering

A cart and checkout, with a conversational assistant alongside. Value proposition:
traditional ordering plus conversational help.

| Criterion | Rating | Judgement | Label and evidence |
|---|---|---|---|
| Customer pain severity | Weak | Almost every restaurant in the local sample already has a direct ordering page. Nothing found says diners or restaurants are dissatisfied with carts. | MARKET RESEARCH [mostly SNIPPET, 16b] — a small, biased sample. |
| Existing competition | Weak | The cart is saturated and free. Chat appears as a feature inside ordering platforms, not as a product. And POS vendors now connect their restaurants to general-purpose AI assistants, which is conversational ordering supplied at no setup (section 19e). | MARKET RESEARCH [FETCHED, 3a, W1, S5]. |
| Willingness to pay | Weak | The price anchor for a cart is zero. Paid ordering products ($229–$499) justify the price with marketing, apps and integrations, not the cart. No price found for chat. | MARKET RESEARCH [FETCHED, 3a]. |
| Development complexity | Moderate | A menu with options, tax, payment, an order record and the conversation. No telephony, no messaging registration. | ASSUMPTION [INFERENCE, section 11]. |
| Integration requirements | Moderate | Nobody's permission is needed to build it. But the order still has to reach the kitchen, and the restaurant has to change where its "order" button points. | ASSUMPTION [INFERENCE]; section 19. |
| Regulatory exposure | Strong | The fewest regimes: no calling or texting consent. Disclosure, allergens, payments, and transcripts still apply (Q-003, Q-006, Q-007). Web accessibility law was not researched. | ASSUMPTION [INFERENCE]. |
| Operating costs and gross margins | Strong | A few cents an order. | ESTIMATE (4b); AI text cost not established. |
| Customer acquisition difficulty | Weak | The pitch asks a restaurant to move from a free page that already reaches its kitchen to a paid one that does not. Few in the sample have a website of their own for a chat to live on. | ASSUMPTION [INFERENCE, 16b, 11]. |
| Competitive defensibility | Weak | None found. | ASSUMPTION [INFERENCE]. |
| Suitability for a solo founder | Moderate | The easiest of the six to build and run. The hardest to sell. | ASSUMPTION [INFERENCE]. |
| Long-term expansion potential | Moderate | Strong as the base for other channels; weak as a business in itself. | ASSUMPTION [INFERENCE]. |
| *Learning value — separate* | *Strong* | *AI engineering, agentic ordering logic and evaluation. No telephony; reliability work would be against simulated load only.* | *ASSUMPTION.* |

### 18.5 Strategy E — Unified multichannel ordering

One platform the restaurant adopts as its ordering system, with every channel in front
of one menu, cart and order list. Value proposition: manage several ordering channels in
one place.

| Criterion | Rating | Judgement | Label and evidence |
|---|---|---|---|
| Customer pain severity | Unknown | The "too many channels" pain the market sells against is marketplace tablets — delivery, which is out of scope. The channels in this vision are mostly ones the restaurant does not yet have, so for a single independent there is nothing yet to unify. The pain is the sum of A–D's. | ASSUMPTION [INFERENCE]. Middleware exists for the delivery case [SNIPPET, M4]. |
| Existing competition | Weak | All-in-one suites from funded vendors and from the POS vendors themselves. | MARKET RESEARCH [FETCHED, 3a, 3b, 3e, U1]. |
| Willingness to pay | Moderate | Bundles sell at $249–$699 a month — but they include a website, marketing, or the POS. That shows bundles sell. It does not show a restaurant would buy one from a one-person company. | MARKET RESEARCH for the prices [FETCHED, 3a, 3b]; ASSUMPTION that any of it transfers. |
| Development complexity | Weak | The sum of all the others. | ASSUMPTION [INFERENCE]. |
| Integration requirements | Weak | Every outside party of A–D at once. It needs no POS permission, because it brings its own order management — at the cost of orders arriving outside the POS (section 19f). | ASSUMPTION [INFERENCE]; section 19. |
| Regulatory exposure | Weak | The union of all of them. | ASSUMPTION [INFERENCE, section 7]. |
| Operating costs and gross margins | Moderate | Text and web are cheap; the total is set by how much voice is in it. | ESTIMATE (4c). |
| Customer acquisition difficulty | Weak | A replacement sale against what the restaurant already runs, which is the hardest kind. | ASSUMPTION [INFERENCE, 10.2]. |
| Competitive defensibility | Moderate | A restaurant whose whole ordering runs on one system is slow to leave. The same fact is what makes it slow to join. | ASSUMPTION [INFERENCE]. |
| Suitability for a solo founder | Weak | As a first product. As a destination reached one channel at a time, it is the plan. | ASSUMPTION [INFERENCE, section 5 item 1]. |
| Long-term expansion potential | Strong | By definition: it is the long-term vision. | CONFIRMED as the vision; ASSUMPTION that it is reachable. |
| *Learning value — separate* | *Strong* | *Everything on the owner's list, spread thinly if attempted at once.* | *ASSUMPTION.* |

### 18.6 Strategy F — AI ordering integration layer

Conversational ordering added to what the restaurant already runs: the order arrives in
its existing POS or ordering system. Value proposition: add conversation without
replacing anything.

| Criterion | Rating | Judgement | Label and evidence |
|---|---|---|---|
| Customer pain severity | Moderate | It removes the objection most likely to end a sale or a pilot — one more screen, and orders outside the POS. The pain it solves in the dining room is that of whichever channel it carries. | ASSUMPTION [INFERENCE, section 5 item 4, 10.2]; that vendors lead with POS integration is MARKET RESEARCH [FETCHED, 3b]. |
| Existing competition | Weak | This is what the existing AI phone vendors already are, and what the POS vendors are building into their own plans and into general-purpose AI assistants. | MARKET RESEARCH [FETCHED, 3b, 3e, S5]. |
| Willingness to pay | Moderate | The same $150–$530 as B when it carries the phone, since those products *are* integration layers. Unknown for text or web chat. | MARKET RESEARCH [FETCHED, 3b] + [INFERENCE]. |
| Development complexity | Moderate | Each POS models menus and orders differently, so each is separate work. The harder part is not engineering (next row). | ASSUMPTION [INFERENCE]. |
| Integration requirements | Weak | The defining difficulty. One common system is open; one is gated by a selective partner programme; one requires approval of unknown length (section 19). | MARKET RESEARCH [FETCHED, T1–T4, S1, C1–C3]. |
| Regulatory exposure | Moderate | That of the channel carried, plus partner agreements whose terms are not public. | ASSUMPTION [INFERENCE]. |
| Operating costs and gross margins | Moderate | The channel's cost, plus whatever the platform or a middleman takes: a share of app revenue, a per-order fee, or a per-location fee. | MARKET RESEARCH [SNIPPET, C4, M4; FETCHED, M1, S1]. |
| Customer acquisition difficulty | Moderate | "Nothing changes in your kitchen" is the easiest pitch of the six — but only to restaurants on a system that lets the order in. | ASSUMPTION [INFERENCE]. |
| Competitive defensibility | Weak | The party that grants access sells, or is about to sell, the same thing, and can change the terms. | MARKET RESEARCH [FETCHED, 3e, S5] + [INFERENCE]. |
| Suitability for a solo founder | Moderate | For one open system. Weak across several. | ASSUMPTION [INFERENCE, section 19f]. |
| Long-term expansion potential | Moderate | Bounded by what platform owners tolerate. | ASSUMPTION [INFERENCE]. |
| *Learning value — separate* | *Moderate* | *Integration engineering and working inside another company's platform rules; the AI content depends on the channel carried.* | *ASSUMPTION.* |

### 18.7 Summary

Strong = favourable to a one-person company. **(E)** = the rating rests mainly on
published evidence cited above. **(J)** = my judgement, with little or no evidence. No
rating rests on anything a restaurant has told this project.

| Commercial criterion | A. Missed-call recovery | B. AI telephone | C. Text conversation | D. AI website | E. Unified platform | F. Integration layer |
|---|---|---|---|---|---|---|
| Customer pain severity | Unknown (J) | Moderate (E) | Unknown (J) | Weak (E) | Unknown (J) | Moderate (J) |
| Existing competition | Weak (E) | Weak (E) | Moderate (E) | Weak (E) | Weak (E) | Weak (E) |
| Willingness to pay | Weak (E) | Strong (E) | Unknown (E: none found) | Weak (E) | Moderate (J) | Moderate (J) |
| Development complexity | Strong (J) | Weak (J) | Moderate (J) | Moderate (J) | Weak (J) | Moderate (J) |
| Integration requirements | Moderate (E) | Weak (E) | Moderate (E) | Moderate (J) | Weak (J) | Weak (E) |
| Regulatory exposure | Weak (E) | Weak (E) | Moderate (J) | Strong (J) | Weak (J) | Moderate (J) |
| Operating costs and margins | Strong (E) | Weak (E) | Strong (E) | Strong (E) | Moderate (J) | Moderate (E) |
| Customer acquisition | Moderate (J) | Moderate (J) | Weak (J) | Weak (J) | Weak (J) | Moderate (J) |
| Competitive defensibility | Weak (J) | Weak (J) | Weak (J) | Weak (J) | Moderate (J) | Weak (J) |
| Suitability for a solo founder | Strong, blocked (J) | Weak (J) | Moderate (J) | Moderate (J) | Weak (J) | Moderate (J) |
| Long-term expansion | Moderate (J) | Strong (J) | Moderate (J) | Moderate (J) | Strong (J) | Moderate (J) |

**Learning value — rated separately; not to be read into the table above**

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Educational and technical learning value (J) | Weak | Strong | Strong | Strong | Strong | Moderate |

Of the 66 commercial ratings, 23 rest on published evidence and 43 are judgement. The
evidence-based ones cluster in four rows — competition, willingness to pay, integration
requirements and running cost — because those are what vendors and platforms publish. The rows that decide whether a solo
founder succeeds (pain, acquisition, defensibility, fit) are almost all judgement. The
ratings must not be added up: the criteria are not equally important, and a total would
turn guesses into a number.

### 18.8 What the comparison does and does not show

**It does show** [INFERENCE from the tables]:

1. **No strategy is strong both on evidence of demand and on fit for one person.** B has
   the only real evidence of payment and the worst fit. D and C are the most buildable
   and have no evidence of demand. This is the central trade-off, and research cannot
   remove it.
2. **Defensibility is weak everywhere.** Nothing here protects itself by being built. As
   in section 3f, any advantage comes from who is served and how well.
3. **The money follows the phone.** Every published price above commodity level is for
   taking an order by phone (B, and F when it carries the phone). C and D have no price.
4. **E is a destination, not a starting strategy.** Assessed as a first product it is
   the sum of every difficulty. The useful question about E is which part comes first.
5. **F is not a rival to A–D but a property of them** — where the order lands — and its
   availability depends on which POS the restaurant runs (section 19).
6. **C and D are the strategies that learning value most flatters.** Their learning
   rating is Strong and their commercial evidence is the thinnest. That is a reason to
   prototype them. It is not a reason to expect them to sell.

**It does not show:**

- **Whether A's and B's underlying problem exists locally.** Both rest on the same
  unmeasured claim that calls go unanswered or tie up staff. The evidence cannot separate
  A from B on pain; only call data can.
- **Which of C and D customers would prefer**, or whether they want either. There is no
  demand evidence for either, so the evidence cannot rank them against each other.
- **Whether willingness to pay established vendors transfers to a newcomer**, at any
  price.
- **Whether restaurants will accept orders outside their POS.** This decides between the
  E path and the F path, and it is a question for restaurants (kit, questions 3, 4, 11).
- **A ranking.** I have not forced one. On evidence of payment the order is B, then F,
  then the rest. On fit for one person it is close to the reverse. Which matters more is
  the owner's decision.

## 19. Working with existing restaurant ordering infrastructure

The owner asked whether the product can connect to what restaurants already have instead
of replacing it. This is the most consequential unknown for whether an order can reach a
kitchen. Everything in this section is MARKET RESEARCH unless marked otherwise.

### 19a. What independents actually run

- Nationally, among small restaurants: Clover about 20%, Toast about 17%, Square 13%,
  Global Payments 11% [FETCHED, 3e].
- In the local desk sample of 14 (16b): six on an ordering page branded by a POS vendor,
  three on a marketplace-powered direct storefront, one on a pizza-specialist platform,
  two on their own cart or app, two with a marketplace listing only [mostly SNIPPET].
- **A gap in the earlier research:** section 16 did not record *which* POS vendor each
  of the six uses. The rest of this section shows that the brand decides almost
  everything. The kit now records it (section 1b).

### 19b. The three common POS systems

| | Square | Toast | Clover |
|---|---|---|---|
| **Read the menu** | Yes. A public developer platform; the restaurant authorises the application to its account [FETCHED, S1]. | Yes, read-only, through "standard API access": credentials the restaurant creates in its own account, included in a named subscription tier for US customers [FETCHED, T3, T4]. Whether a restaurant may pass these to an outside company is not established. | Open in the test environment without approval [FETCHED, C2]. In production, as for orders. |
| **Submit an order the kitchen sees** | Yes, for pickup, with a condition: "Orders with fulfillment that have been fully paid are pushed to the Square Point of Sale" [FETCHED, S1]. Unpaid orders are not shown on the POS, according to repeated answers on Square's developer forum [SNIPPET, S3]. One unresolved forum report says an order created this way did not reach the kitchen display [SNIPPET] — to be tested, not assumed. | Only "partner" and "custom" integrations may write orders [FETCHED, T2]. | Requires an approved developer account and an approved application [FETCHED, C1, C2]. Whether such an order prints in the kitchen was not established this round. |
| **Approval required** | None to operate with a consenting restaurant, according to forum answers [SNIPPET, S4]. Listing in Square's marketplace is a separate review with partnership terms [SNIPPET]. | *Partner:* application; vetting; approval by Toast's compliance, privacy, security and legal teams; a signed partner agreement before development starts; a certification demonstration; one "alpha" restaurant; then three to five "beta" restaurants or groups using it in production for several weeks [FETCHED, T1]. "Toast receives a high volume of applications for partnership and is not able to integrate with all interested integration partners" [FETCHED, T1]. *Custom:* for one Toast customer, "typically developed and maintained by in-house software developers or trusted technology partners", requested through the restaurant's Toast representative [FETCHED, T3, T4]. | Developer account: identity, tax number, and a sanctions check. Application: a business-case questionnaire, a functional review, a privacy policy and terms of service, and a listing review [FETCHED, C1, C2]. |
| **Fees** | No fee when the order is paid through Square; "a 1% fee per transaction" when another payment provider is used [FETCHED, S1]. | Not published [FETCHED: absent from T1–T4]. Third parties report a monthly connection fee of about $15–$25 charged to the restaurant [SNIPPET]. | Clover keeps 30% of application revenue billed through its market [SNIPPET, C4]. |
| **How long** | Days [INFERENCE — no approval step]. | Not stated. The stages imply months, at Toast's discretion [INFERENCE]. | "App approval timelines can vary" [FETCHED, C3]. A freeze on new approvals ran from November 2025 to January 2026 [SNIPPET]. Weeks to months [INFERENCE]. |
| **Realistic for an unknown one-person company** | Obtainable now. Limits: orders must be paid in advance, in practice through the restaurant's own Square account. | Partner route: unlikely before the company has restaurants, and it needs four to six Toast restaurants willing to trial — access needs customers and customers need access. Custom route for one restaurant: possible in principle; terms unknown. Menu reading: plausibly obtainable. | A one-person company can apply. Time and outcome not established. |

Marketplace-powered direct storefronts, the pizza-specialist platform, and restaurants'
own carts: I did not investigate these in depth and know of no public way for a third
party to submit an order into them. ASSUMPTION: treat them as link-only — a customer can
be sent to the page, and nothing more.

### 19c. Middleware and aggregators

These services sit between ordering channels and POS systems. They exist mainly to put
marketplace delivery orders into the POS without a tablet, and they hold the POS
partnerships a newcomer lacks.

| Service | What was found | Tag |
|---|---|---|
| Checkmate | Advertises a self-service start for developers, "two-way APIs", "integrated with over 50 POS systems" including the three above, "end-to-end testing and certification", "No upfront costs or development fees", and a per-transaction fee. The page prints the fee as "$0.12 per transaction, capped at $0.15 a month per location"; the cap looks like a misprint and should not be relied on. | [FETCHED, M1] |
| Deliverect | A partner application, a test account, certification calls (two on average), then production access. | [SNIPPET, M2] |
| Chowly and similar | Charged to the restaurant: one form lists a $50 set-up fee and $0.39 an order with a $39 monthly minimum per location, a competitor at $35 a month per location, and "All POS integrations typically take 3 - 6 weeks". | [SNIPPET, M4 — a form, possibly dated] |
| Olo's Omnivore | Twelve older, mostly on-premises systems. None of the three above. Not relevant to this segment. | [FETCHED, M3] |

**Not established:** whether any of these accepts a company with no restaurants; whether
the restaurant must separately subscribe and pay; who bears the per-order fee; and how
long certification takes for a newcomer. [INFERENCE] If one does accept a solo developer,
it turns "ask three POS vendors" into "ask one middleman" — at the price of a recurring
cost per restaurant, a set-up wait of weeks for each, and one more company whose terms
can change. One enquiry would settle most of this (section 17, group 5).

### 19d. Routes that need no integration

| Route | What happens | Permission needed | Weakness | Evidence that restaurants accept it |
|---|---|---|---|---|
| Hand the customer to the restaurant's existing ordering page | The conversation ends with a link. The customer builds the order again in the cart. | None | The conversation cannot fill the cart, so the customer does the work twice. We cannot see the order. If the page is a marketplace listing, the marketplace takes its commission (section 11). | It is the restaurant's own page. Phone products already text such links [FETCHED, 3c, D2, D3]. |
| A ticket sent to the restaurant | The order arrives by email, on a printer, or as a message to staff. | None | Staff re-key it into the POS to take payment and for the day's reports. No acknowledgement unless someone gives one. | Established: ordering vendors offer delivery by application, printer, email, text or fax, and one sells a printer for $250–$420 [SNIPPET, N1; FETCHED, 10.2]. |
| A screen or tablet of our own | The order appears on a staff screen. | None | One more screen. One guide lists the results as "more manual entry, missed alerts, and duplicate tickets" [SNIPPET]. | Marketplaces work this way; restaurants tolerate it when the orders are worth it (10.2). |

### 19e. The POS vendors are becoming the integration layer themselves

- In July 2026 Square launched ordering applications inside two general-purpose AI
  assistants. Eligible sellers are "opted in automatically with no additional setup";
  the assistant reads the live menu, including options and stock; the order arrives in
  the restaurant's POS and kitchen display; there is no marketplace commission, only the
  usual processing fee [FETCHED, S5].
- In August 2026 Toast announced ordering from its restaurants through a maps assistant
  [SNIPPET, G1].
- Square's voice ordering is included in its paid plans (3e).

[INFERENCE] On the one system that is open to a one-person company, the vendor already
gives restaurants conversational ordering through assistants that diners already use,
with no setup, and sells voice ordering inside its plans. Openness and bundling arrive
together: the platform that lets a newcomer in is the one where the newcomer's feature
is closest to free.

### 19f. Conclusion

**Open to a solo founder today**

- Reading a menu from, and submitting a prepaid pickup order to, a restaurant on Square.
- Every route in 19d, for any restaurant.
- Probably, reading a Toast restaurant's menu with credentials the restaurant creates.
- Building and testing against Clover's test environment.

**Gated**

- Submitting orders to Toast: a selective partner programme that expects restaurants
  before it grants access, or a per-restaurant arrangement through Toast whose terms are
  not public.
- Operating on Clover in production: an approval of unstated length.
- Middleware: an application and certification, with acceptance of a newcomer unknown.

**What this means for strategy E.** E needs nobody's permission, because it brings its
own menu and order list. Its cost is in the kitchen: orders arrive by ticket or screen,
outside the POS, and for the restaurants in the sample that already have a POS-connected
page it replaces something free and connected with something paid and unconnected. E's
viability therefore turns on a *customer* question — will they watch another screen and
re-key orders — not on an access question. Only restaurants can answer it.

**What this means for strategy F.** As a layer across several POS systems, F is not
available to a solo founder today. As "one system first" it is available now on Square:
about one small restaurant in eight nationally, prepaid orders only, and the system where
the vendor competes most directly (19e). Starting with Toast would need restaurants
before access and access before restaurants. Middleware might break that circle; it is
unverified.

**A conflict with a stated capability, for the owner.** The owner's vision includes "pay
at pickup" (section 1). The one open route into a POS shows the kitchen only orders that
are already paid. Both cannot hold on that route. It is put to the owner as question 5
of group 4 in section 17; it is not a conflict between approved documents, since neither
is approved.

**What would settle the unknowns**

1. The owner's 30-restaurant phone check (16b) should record the POS brand. If few local
   restaurants are on the open system, F has no local starting point.
2. Three enquiries in the owner's name: to Toast, through a restaurant's representative
   if one is willing; to Clover's developer relations; to one middleware vendor. Under
   the approved workflow, accepting any developer or partner terms is a commitment that
   needs the owner's explicit authorisation.
3. Kit questions 3, 4, 11 and 12 — what restaurants do with orders outside the POS today.

## 20. The candidate prototype

**RECOMMENDATION throughout.** The candidate, as received by the owner: "a shared
conversational ordering engine with website chat as its first interface", reusable later
for SMS, WhatsApp and voice. The owner has said it is one candidate, to be weighed
against this research, and that the prototype is not yet decided (Round 3, question 2).
It is assessed against the two project objectives separately.

### 20a. As a learning and demonstration vehicle

**What it exercises that every later channel needs:**

- A menu with options, sizes, required and optional choices, and prices.
- Turning free language into a correct, priced order; holding the order through changes
  ("make that two"); asking when something is ambiguous.
- Availability, opening hours and pickup-time rules; tax and totals.
- Reading the order back and getting explicit confirmation before it is placed.
- Knowing what to refuse or hand over (allergens, complaints, anything off the menu).
- An order record, and a view of it for staff.
- **Measuring accuracy** — a fixed set of test orders that says, as a number, how often
  the system gets it right. This is the most reusable asset of all: it is what makes it
  safe to change anything later, on any channel.

**What it leaves untested:**

- Everything specific to the phone: speech over noise, speed, interruptions, callers
  who talk over the assistant. Website chat is the most forgiving channel; the hardest
  lessons are not in it.
- Everything specific to messaging: registration, message length, identifying a
  returning customer by number, conversations that pause for an hour.
- The kitchen: whether staff see, acknowledge and trust an order at a rush.
- Real menus kept current by real restaurants, and how long one takes to load —
  onboarding labour is the likely limit on the business (4e).
- Live payments, and any connection to a POS.
- Real traffic. Reliability and operations work would be against simulated load, so the
  cloud, platform and SRE learning will be thinner than the AI learning.

**Verdict on objective (a):** sound. It is the right first interface for the shared
engine because it has the fewest outside dependencies, and the owner has confirmed that
learning may decide what the prototype is.

### 20b. As commercial evidence

**What showing it to restaurant owners can establish:**

- That they understand what conversational ordering is — which a description cannot.
- Their objections, in their own words: the kitchen, the POS, who looks after it, price.
- Whether they will commit something that costs them afterwards — data, an
  introduction, a signed pilot outline (kit, 2c).

**What it cannot establish:**

- Willingness to pay. A favourable reaction to a demonstration is not a purchase, and
  people are polite to visitors.
- That diners would use it, or that it brings an order the restaurant would not have had.
- That it is accurate on *their* menu during *their* rush.
- Anything about the phone, where the only evidence of payment lies (18.8).

**A specific weakness.** The thing being shown — ordering on a website — is the one
restaurants already get free (3a, 16b), and on at least one POS they now also get
conversational ordering through general-purpose assistants free (19e). An owner may say
"nice" and mean "I have that". The demonstration is therefore most useful as a way of
showing what the *engine* can do, and least useful as an offer.

### 20c. Is typed chat better for a diner than a normal cart?

**For a routine order, probably not; as an addition to a cart, plausibly yes.** ASSUMPTION
on thin evidence:

- A small usability study found people were frustrated when made to type instead of
  choosing, that chatbots coped with simple linear tasks and failed when people left the
  script, and concluded that improving a website usually returns more than building a
  bot [FETCHED, W2 — 8 participants, 2018].
- An experiment found chat interfaces gave users less sense of control and more mental
  effort than menus, and lower satisfaction [SNIPPET, W3].
- Another found people preferred chat when plans changed and the graphical interface for
  the straightforward path [SNIPPET, W3]; and one found that adding language input *to*
  a graphical food-ordering interface was faster than the graphical interface alone
  [SNIPPET, W3].

All of this predates or barely overlaps current AI, which fails less often when people
leave the script, so the older findings may overstate the problem. They do not suggest
that people *want* to type an order. [INFERENCE] The cases where typing plausibly wins
are the ones in the owner's example: a long order said in one breath, a correction, a
question ("what is mild?"), "the same as last time". Chat instead of a cart has no
support in what I found. Chat beside a cart, changing a cart the customer can see, has
some.

### 20d. What would have to be true for a restaurant to pay for it

All ASSUMPTION; each is testable in a pilot.

1. It produces orders the restaurant would not otherwise have had, or larger ones, and
   this is measured against a comparison (kit, section 4).
2. Or it takes work off staff. Website chat does this only if it draws orders away from
   the phone — which is a claim about the phone, not the website.
3. The order reaches the kitchen without anyone re-keying it, or by a route the
   restaurant has already accepted.
4. It costs less than what the restaurant could get from its POS vendor, including what
   it now gets free.

[INFERENCE] Conditions 1 and 2 are far more likely to be met when the same engine answers
a call or a text than when it sits on a web page. That is the case for the engine, and
against treating website chat as the thing to sell.

### 20e. Alternatives, briefly

| First prototype | For learning | For commercial evidence | Cost |
|---|---|---|---|
| **The candidate:** engine with website chat | Strong on AI and ordering logic; nothing on voice | Weak: demonstrates the engine on the channel with the least demand evidence | Lowest; no outside party needed |
| Same engine, with a **spoken** interface used only in controlled demonstrations (the owner speaks to it; no real callers, no restaurant line) | Stronger: adds real-time speech | Stronger: it is the problem owners already pay to solve, and they recognise it at once | Higher, slower to a first working demonstration, and a live demonstration that fails is worse than none |
| Same engine, with a simulated text-message interface | Almost identical to the candidate | Almost identical to the candidate | Similar; adds little |

### 20f. Recommendation

Adopt the candidate as the **prototype**, with these conditions. None of them makes it
the MVP.

1. **Treat the engine and its accuracy measurement as the product of the prototype, and
   website chat as its test bench.** That is what carries to every channel.
2. **Make a spoken demonstration interface the second thing built on it, before showing
   it widely to restaurants.** The reason is commercial, not that voice is interesting:
   the only evidence of payment is for the phone, so a demonstration that speaks tests
   the reaction that matters. If the owner prefers to stay with text, the demonstrations
   should be read as evidence about the engine only.
3. **Show the restaurant's side too** — what staff would see when the order arrives —
   because that is where owners' objections will be (section 5, item 4).
4. **Do not offer website chat for sale.** Use the demonstration to open the commitment
   asks in the kit, and keep the reactions apart from the problem evidence.
5. **Have the prototype answer three questions with numbers:** how often it gets a
   complicated order exactly right; what one conversation costs to run; and how many
   hours it takes to load one realistic menu. The third is a business number, not a
   technical one.
6. **Make the fictional menu as awkward as a real one.** The owner has decided the
   prototype uses a fictional restaurant with a realistic menu (Round 3, question 4).
   Choose its cuisine to match the restaurants to be visited first, with the options,
   spice levels and family meals that make real orders hard.

**This recommendation would change if** the first interviews show that owners do not
raise the phone at all (then condition 2 falls away), or if the owner decides the first
thing sold must avoid voice (then the spoken interface is a learning choice only, and
should be labelled as one).

How the prototype is specified under the approved process is covered in section 22.

## 21. Customer-initiated workflows

The owner listed six routes that do not depend on sending anyone an unsolicited message.
"Discovery" below means how a customer comes to know the route exists — the cost that
decides whether a channel gets used. Compliance entries are questions, not conclusions.

| # | Route | What the customer needs and does | How a customer would discover it | Evidence of demand | Open compliance questions |
|---|---|---|---|---|---|
| 1 | Customer starts an SMS conversation | A mobile phone; knows a number to text; writes the order | Only if the restaurant tells them: on bags, receipts, menus, the door, its listing, its voicemail greeting. Whether a restaurant's existing main number can receive texts was not researched. | Thin. Stated intent only: 8% of 18–29s and about 18% of people in their thirties "would use" text ordering [FETCHED, D1 — vendor survey, 2022]. Voice vendors are adding it [SNIPPET, 3c, U2]. No usage figures found. | Registration and who is the sender (Q-004); whether replying to a customer who wrote first needs anything more (Q-002). |
| 2 | Customer starts a WhatsApp conversation | The application installed; a number, link or code to open the chat | As route 1. The owner should confirm that a code which only *opens a chat* is not the "QR code ordering" excluded in section 1. | Thin. About 32% of US adults use the application [SNIPPET, section 5 item 5]; one local restaurant publishes a number for catering enquiries (16b). No US ordering product or usage found. | Business verification, opt-in, the platform's policy on AI providers (Q-005). |
| 3 | Website conversational ordering | A browser; nothing else | Wherever the restaurant's "order" button points. In the local sample that is usually a page we would not control, and few restaurants have a site of their own (16b) — so the restaurant must change its links. | None found for chat on restaurant sites. General-purpose AI assistants now offer conversational ordering upstream of the restaurant's site (19e). | Disclosure and transcripts (Q-003); allergens (Q-007); payments (Q-006). |
| 4 | Voice ordering, with explicit opt-in to a text | Nothing new: the customer calls as they do today. The assistant asks before texting a confirmation or payment link. | None needed. **The only conversational route that asks the customer to change nothing.** | The strongest of the six, from the supply side: restaurants pay $150–$530 a month for it (3b). From callers: in 2022, "a minority of callers order through the bot, but that number is rising", and many chose to speak to staff [FETCHED, D2 — old]. | Recording, disclosure, retention (Q-003); the opt-in text (Q-002, Q-004). |
| 5 | A telephone menu that offers to text an ordering link | Calls as today; hears a short menu; presses a key to be sent the link | None needed. But every caller now meets a menu before a person, unless it is used only when nobody answers. | Some, and modest. Products exist [FETCHED, D3, D2]. One vendor's founder said "only between 10% and 20% of callers shift from ordering by phone to ordering digitally" [FETCHED, D2 — 2022, one person's estimate]. | Whether a key-press is adequate consent for the text (Q-002); registration (Q-004). |
| 6 | Website cart | A browser | As route 3. | Proven use — 34% of takeout orders through a restaurant's own site or application in one survey [FETCHED, section 5 item 11] — and supplied free (3a). | Payments (Q-006). |

**What the table shows** [INFERENCE]:

- **Discovery is the dividing line.** Routes 4 and 5 sit on the call the customer is
  already making and need no new habit. Routes 1, 2 and 3 need the restaurant to
  advertise a new way to order, which is marketing work nobody has offered to do.
  Route 6 is used already but is free.
- **Route 5, used only when a call would otherwise go unanswered, is the
  consent-friendlier form of missed-call recovery:** the caller asks for the text. It
  keeps strategy A's value without resting on an unsolicited message — if a lawyer
  agrees (Q-002). It does require the restaurant's calls to pass through a system first,
  which strategy A as first conceived did not.
- **No customer-initiated text route has evidence of demand.** That does not make them
  wrong; it makes them experiments. The platform's viability should not rest on them any
  more than on unsolicited texting.

## 22. Where this leaves the MVP question — RECOMMENDATION, not decided

Two different things are being built, for two different reasons, and this section keeps
them apart.

| | The prototype | The MVP |
|---|---|---|
| What it is | Built for learning and demonstration | The first thing sold to a restaurant |
| Decided on | Learning value and reusability (owner, Round 3) | Commercial evidence only (owner, Round 2 and Round 3) |
| When | Proceeding now | Not decided; not to be decided from this research alone |
| Evidence needed | None from customers | Interviews, data, and at least one restaurant committing something that costs it |

### 22a. Which strategies look most able to produce a paying customer

No single strategy does on the evidence. Three sequences are plausible; each starts from
the same engine and differs in what is sold first.

| Sequence | First thing sold | For it | Against it |
|---|---|---|---|
| **Phone-led** (B, landing by F or by ticket) | An assistant that takes orders on calls staff cannot answer — overflow and after hours only | The only strategy with evidence of payment; no new customer habit (21, route 4) | Hardest to make reliable; highest running cost; sharpest legal exposure (Q-003); fails live at the rush; most crowded |
| **Deflection-led** (A in its caller-requested form, landing on the existing page) | A short phone menu, used when nobody answers, that texts the restaurant's own ordering link on request | Smallest and safest; needs no POS access and no second screen; measures the missed-call problem as it runs | Commodity pricing; little AI; depends on Q-002; only a modest share of callers switch |
| **Text- or web-led** (C or D first) | Conversational ordering by text or on a website | Most buildable; lowest cost; closest to the prototype | No evidence of demand or of any price; customers must discover it; the most likely to produce a working product and no customer |

**What I can and cannot say.** The evidence cannot choose between the phone-led and the
deflection-led sequence: both rest on the unmeasured claim that calls go unanswered, and
they trade payment evidence against risk. Only call data and interviews separate them.
The evidence *does* support one negative: selling C or D on its own first is the least
likely route to a paying customer. That conclusion is uncomfortable, because C and D are
what the prototype most resembles — which is exactly why the prototype and the MVP must
be kept as separate decisions.

Where the order lands is a second choice inside any sequence: the restaurant's existing
page (always possible), its POS (Square today, others gated), or a ticket or screen
(always possible; acceptance unknown). Section 19.

### 22b. What each workstream should be trying to learn

| The prototype should establish | Commercial discovery should establish |
|---|---|
| How often a complicated order is taken exactly right, as a measured rate | Which channel each restaurant's orders actually arrive on, from its own records |
| What one conversation costs to run | How many calls go unanswered and never come back |
| How many hours it takes to load one realistic menu | What restaurants pay today for ordering and phone tools, and what they gave up on |
| What the assistant does when it cannot cope | Which POS each runs, and what they do with orders outside it |
| Whether the same engine can serve a second interface without being rebuilt | Whether anyone, after a demonstration, commits data, an introduction, or a signature |

Neither column can stand in for the other. A prototype that takes perfect orders says
nothing about whether a restaurant will pay; an interview says nothing about whether the
engine works.

### 22c. Decisions the owner must make before a brief can state an MVP

1. **Replace or add.** Whether the first thing sold is the restaurant's ordering system
   (the E path: our menu, our order list, orders outside the POS) or an addition to what
   it has (the F path: orders land in the existing system — in practice Square
   restaurants first, prepaid only — or on its existing page). It fixes the segment, the
   pitch and most of the build.
2. **Which problem leads the sale.** The phone, where the payment evidence is, or a new
   way to order, where the prototype is. If the phone: whether AI voice may be in the
   first product sold, given Q-003 and weekend support.
3. **What counts as enough commercial evidence to commit.** What a restaurant must do
   after a demonstration for its interest to count, and the date by which the MVP is to
   be decided. Without this, the prototype becomes the MVP by default, because it will
   be the thing that exists.

These are group 1 and group 3 of section 17.

### 22d. How the prototype gets specified

The approved workflow says: "technical design and implementation for a capability do not
begin until its product requirements are approved, and nothing is implemented without a
`Ready` task." The owner has directed that prototype development should not wait for
customer validation. These are compatible — the workflow requires approved requirements,
not validated customers — provided the prototype has a brief and requirements of its own.
The main session put this to the owner as Round 3, question 3 (a brief that defines a
prototype scope now and leaves the commercial MVP undecided); the answer is recorded as
a provisional yes, awaiting correction. I have therefore not logged it as a conflict. If
the owner's answer changes, it should be logged as one. I have not drafted
`docs/product-brief.md`, as instructed for this round.

When that brief is written, RECOMMENDATION: it should state in its own words that the
prototype's scope is not the MVP, name the three numbers in 20f as the prototype's
success measures, and carry the open legal questions as constraints on *activation with
real customers*, not on development with simulated ones.

## 23. Voice feasibility experiment — working figures for D-19

Written 2026-12-12 by `product-manager`, after the brief was approved, for the proposal
in section 16 of [product-brief.md](product-brief.md). **Nothing here is decided, and
nothing is MEASURED.** Every figure is an ESTIMATE built from the benchmark prices in 4b
and the assumed call lengths in 4b–4c. No new research was done, and the prices are a
benchmark, not a choice of supplier. The hours are my judgement and have no source.

**Why an experiment at all [INFERENCE].** Section 4b ends: "I could not establish a
reliable all-in cost per minute for AI voice." The planning range of $0.10–$0.30 a
minute is three-fold wide, and section 12 of the brief rests on it. Recognition of Indian
dish names under differing pronunciations (P-24) has no figure of any kind.

**Step 1 — listening and timing.**

| Item | Arithmetic | Estimate |
|---|---|---|
| Founder hours | Scripts and volunteers 3; recording 3; passing 60 recordings through two or three services and scoring about 180 results by hand 4; ten timed role-play orders 2; desk model 3; write-up 1 | 12–16 hours |
| Spending | 60 recordings of about 10 seconds × 3 services = 30 minutes of audio. No price for speech recognition alone is in these notes; even at the top all-in rate in 4b, 30 × $0.30 = $9. Recordings over a phone call are made between two personal phones | Under $15; possibly nothing, if trial allowances cover it — not verified |

**Step 2 — spoken trial on the Stage A ordering engine.**

| Item | Arithmetic | Estimate |
|---|---|---|
| Minutes of spoken conversation | 60 order calls × 3 minutes + 10 other calls × 1.5 minutes = 195; plus about half as much again for trial runs and one round of adjustment | About 300 minutes |
| Voice AI cost | 300 × ($0.10 to $0.30) | $30–$90 |
| Telephony | About 23 calls made over a phone line ≈ 65 minutes × $0.0085 = $0.55; one test number at $1.15 a month for one or two months | Under $5 |
| Founder hours | Requirements, decision record and task approvals 4–6; directing and checking the connection of speech to the ordering engine 10–14; scripts and volunteers 3–4; running 70 calls 5–6; scoring 4–5; one adjustment round 3–4; write-up 1–2 | 30–40 hours; the connection work is the least certain part |

Total: 45–55 founder hours — about three weeks at 15–20 hours a week — and about
$35–$110. The proposed spending cap is $120.

**Where the provisional success criteria come from.**

- *Cost per order call ≤ $0.90* is G-4's existing bar: three minutes at $0.30.
- *Cost per minute ≤ about $0.17* is G-8's existing bar ("usage costs ≤ 40% of the
  price") applied to the overflow sketch in 4c: 40% × $149 = $59.60; $59.60 ÷ 360 minutes
  = $0.166. **The two existing bars are not the same bar** [INFERENCE]: at $0.30 a minute
  an order call meets G-4 ($0.90), while 360 minutes cost $108, which is 72% of $149 and
  misses G-8. Only the lower half of the planning range satisfies both. The experiment's
  most useful single number is therefore the cost per minute, and the second is how
  many minutes a month a restaurant's unanswered and after-hours calls add up to — which
  only call data shows (kit, section 3).
- *Item recognition ≥ 90% overall, ≥ 80% for every accent; spoken E-1 ≥ 75% in quiet*
  are set below Stage B's demonstration bar (E-1 ≥ 85% spoken in quiet) on purpose: this
  is one round of work, not a finished capability. They are judgement, with no source.
- *A typical pause of 2 seconds or less; over 4 seconds fails* — judgement, with no
  source. What the volunteers say about the pauses outranks the stopwatch.

**How much the numbers can bear [INFERENCE].** A rate measured on 60 calls is uncertain
by roughly ten percentage points either way (at 80%, the standard error is about 5
points). A rate for one accent rests on 15 to 30 calls and is uncertain by 15 to 20
points. The experiment can show that something is badly wrong, or roughly right. It
cannot rank two services that differ by a few points, and it cannot show that G-4 is met.

**What it leaves untouched.** Real callers; a restaurant's own line; real kitchen noise;
the real share of non-order calls; several calls at once; Q-003. A good result is not
demand evidence and is on no rung of the ladder.
