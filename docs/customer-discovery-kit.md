# Customer discovery kit

| | |
|---|---|
| **Status** | Draft |
| **Owner** | product-manager |
| **Approved by / on** | — |
| **Last changed** | 2026-12-12 |

What the product owner takes into restaurants: how to choose whom to talk to, what to
ask, what data to request, what a pilot could look like, and how to record each
conversation the same way. It replaces section 13 of
[discovery-notes.md](discovery-notes.md) and covers the whole multichannel vision
(website cart, website chat, SMS, WhatsApp, AI voice, missed-call recovery), not one
channel.

**Read this first.**

- This is a working tool, not a specification. Nothing here is a requirement.
- Every criterion, threshold and number in it is an **ASSUMPTION** to be tested, and is
  expected to change after the first five interviews. Labels are those defined at the
  top of the discovery notes.
- As of 2026-12-12 nothing in the project is CUSTOMER-VALIDATED. This kit is how that
  changes. An interview answer about what happened is evidence. A reaction to a demo is
  not, unless it comes with something that costs the restaurant (see 2c).
- The product direction is approved ([product-brief.md](product-brief.md), 2026-12-12):
  the positioning, four stages, and two pilot paths. Which pilot runs is not decided
  (D-17 in the brief), and no restaurant has confirmed any of it. The questions in 2b
  still name no product, so that the answers can support the approved direction or
  contradict it.
- **Discovery is not pilot recruitment** (the owner's direction, 2026-12-12; brief,
  section 11). Interviews, demonstrations of the prototype, and requests for data made
  anonymous at the restaurant are discovery: they go ahead now and commit nobody. Asking
  a restaurant to take part in a pilot, handing over section 4 as terms, or stating a
  price is pilot recruitment. It waits until Q-007 is answered and the owner has
  explicitly authorised recruitment, because it is an external commitment. Section 2c
  marks where the line falls.
- Call records and order history from a real restaurant are real customer data. Keep
  them out of this repository and out of any development or test environment. See
  section 3 and Q-007 in [open-questions.md](open-questions.md).

## 1. Customer qualification

Two decisions, made at different moments: is this restaurant worth an interview (decided
from the pavement and a phone screen, in five minutes), and is it worth a pilot (decided
after the interview).

### 1a. Worth an interview — scorecard

Score each line 0, 1 or 2 from what can be seen without asking anyone. Every line is an
ASSUMPTION about what predicts a useful customer; the last column says what the
assumption is, so it can be checked against what the interviews show.

| # | Observable | Where to look | 0 | 1 | 2 | The assumption being tested |
|---|---|---|---|---|---|---|
| 1 | Takeout is a large part of the trade | Bags waiting at the counter, a pickup shelf, review photos, the map listing | Mostly dine-in | Some takeout | Takeout visibly dominates at peak | Restaurants with more pickup orders have more to gain from any ordering channel |
| 2 | The phone is an ordering route | Listing or site says "call to order"; the phone rings while you stand there | Phone not offered for orders | Number listed | Phone promoted as the way to order, or rings repeatedly | Phone-order volume is where the unmet demand and the staff cost are |
| 3 | Visible strain | Public reviews that mention an unanswered phone, long holds, wrong orders, or a wait to order; staff answering the phone while serving | None | One mention or sign | Repeated | Owners who can already see the problem will talk about it, and pay to fix it |
| 4 | Complicated orders | Menu with many options, spice levels, sizes, family meals, catering | Short, fixed menu | Some options | Heavy customisation or catering | Complicated orders make calls long, and are where conversation could beat a cart — or fail worst |
| 5 | The owner is present and decides | Independent, one to three locations, owner on site | Franchise or absent owner | Manager on site, owner reachable | Owner-operator at the counter | One person who can say yes shortens the sale; franchises buy centrally |
| 6 | Established | Years open, from the listing or reviews | Under one year | One to three years | Over three years | New restaurants close more often, which is most of the churn in this market |

**Interview if the total is 6 or more out of 12.** The threshold is a starting guess.
After five interviews, compare the scores with which conversations were actually useful,
and change the lines or the threshold.

### 1b. Facts to record for every restaurant (not scored)

These do not decide whether to talk to a restaurant. They decide *which* product
strategy it could ever test, so they are recorded as facts, not points.

| Fact | How to find it | Why it is recorded |
|---|---|---|
| Where "order online" leads | Tap the order button on the map listing and on the website | None, a marketplace listing only, a marketplace-powered direct page, a POS vendor's page, a paid ordering platform, or the restaurant's own cart are six different starting points |
| The POS in use | Look at the counter terminal; ask in the interview | Whether an order can ever arrive in the system the kitchen already watches depends almost entirely on this (notes, section 19) |
| Screens and printers on the counter | Count tablets, printers, phones | Each is an order source staff already watch; shows tolerance for one more |
| Phone service | Ask: landline, internet phone, or through the POS? | Whether call records exist at all, and whether unanswered and after-hours calls can be passed on — the first form of a telephone pilot (D-16) — depends on it |
| Phone, text or answering tools already in use | Ask (question 10) | Shows whether the POS vendor or a competitor is already in the building |
| Languages customers order in | Listen; ask | The prototype and the voice demonstration are English only (D-5, decided); this is the evidence for revisiting languages later. Note accents and how dish names are said, too |
| Pay-in-advance or pay-at-pickup | Ask how phone orders are paid | Some routes into a POS accept only orders that are already paid (notes, section 19) |

### 1c. Worth a pilot — all must hold

Decided after the interview. Each line is an ASSUMPTION about what makes a pilot able to
produce a clear result. The check is part of discovery and commits nobody: a restaurant
that passes is a *candidate*. Asking it to take part is pilot recruitment, and waits for
Q-007 and the owner's authorisation (2c).

1. The person who decides on purchases took part in the conversation.
2. They described, before any product was mentioned, a problem the pilot would address.
3. They have given, or agreed in writing to give, something that costs them: two weeks
   of data, or an introduction to another owner. (A signed pilot outline also counts,
   once pilot recruitment has begun.)
4. There is an agreed way for a pilot order to reach the kitchen that the restaurant
   accepts, and a named person who will watch it during service.
5. There is enough volume for a four-to-six-week pilot to produce a countable result.
   Starting guess: fifteen or more pickup orders on a typical day. For a pilot that
   includes telephone ordering, the phone problem must show in the restaurant's own call
   data (brief, section 11): unanswered and after-hours calls. No starting guess exists
   for how many until one restaurant's records have been read.
6. They are not in a term contract for a competing product on the same channel, and are
   not already using their POS vendor's version of it.
7. If the pilot fails mid-service, the restaurant falls back to exactly what it does
   today, and has agreed that this is acceptable.

A restaurant that is friendly, interested and fails line 3 is not a pilot candidate. It
is a contact to return to.

## 2. Interview guide

### 2a. Rules

- Ask about what happened, not what they would do. "Tell me about the last time" beats
  "would you ever".
- Do not describe, name or hint at a product during 2b. If asked what you are building,
  say you are trying to understand how ordering works before deciding, and that you will
  show them something at the end if they want.
- After each question, wait. The second thing they say is usually the useful one.
- Do not suggest answers, and do not finish their sentences. If they do not mention the
  phone, the phone is not their problem; write that down.
- Visit between lunch and dinner. Ask for twenty minutes. Take thirty only if offered.
- Write the notes within ten minutes of leaving, on the sheet in section 5.

### 2b. Open questions (no product, no demo)

**How orders arrive**

1. Walk me through last Friday's dinner service. How did the takeout orders come in?
2. Out of every ten takeout orders, roughly how many come by phone, at the counter,
   through your own online ordering, through the delivery apps, and any other way —
   text, messaging apps, social media, email? How do you know?
3. When an online order comes in, where does it show up, and what does someone do next?
   Could you show me?
4. And a phone order — who takes it, what do they write it on or type it into, and how
   does it get to the kitchen? What else is that person doing at that moment?

   4a. Does anyone type a phone or online order into the till? Think of the last one:
   about how long did that take — and the last really big one? Have you ever timed it?

5. Do customers ever message you to order or to ask something — by text, a messaging
   app, or social media? What happens to those messages?

**What goes wrong and what it costs**

6. Tell me about the last time an order went wrong. What happened, and what did it cost
   you?

   6a. Tell me about the last time a customer changed or cancelled an order after
   placing it. How did they reach you, and what did you do? How often does that happen
   in a week?

7. When nobody can get to the phone, what happens to that call? Have you ever looked at
   how often that is?
8. Apart from placing an order, what do people contact you about most?
9. If you had one extra person for two hours on a Friday night, where would you put
   them?

**What they pay for, and what they have given up on**

10. What do you pay for today to take orders, handle the phone, or run your website —
    and what does each cost a month? Which would you cancel tomorrow, and which could
    you not do without?
11. What have you tried for ordering or the phone and stopped using? What made you stop?
12. What does your point-of-sale company offer for online ordering or for the phone? Do
    you use it — and what led to that?

**How they decide and what an order is worth**

13. Think of the last software or service you signed up for. How did you hear of it, who
    decided, how long did it take, and was there a contract?
14. What does a typical pickup order come to? On a busy night, what is one more order
    worth to you after the food cost?
15. Who else should I be talking to?

Questions 1–5 cover every channel without naming one as the interesting one. Questions
6–9 find the problem they feel, which may not be the one this project expects. Questions
10–12 are the willingness-to-pay evidence: what a restaurant already spends is worth more
than anything it says it would spend. Question 12 tests whether a cheaper version is
already available to them and why it has or has not been taken up.

Questions 4a and 6a were added on 2026-12-12 and are lettered so that no other question
changes its number. 4a gives a first figure for the time staff spend keying orders into
the till, which a dashboard outside the POS would add to or leave unchanged (V-2 and S-9
in the brief). 6a answers how often customers change an order they have placed, which
only restaurants can say (brief, section 17; D-14). Both ask what happens today. Neither
names a product.

### 2c. Only after 2b is finished — showing a prototype, and asking for commitment

**Why this is kept apart.** Everything in 2b is evidence about a problem: things that
happened, money already spent. Everything in 2c is a reaction to a solution, and
reactions are generous — people are polite to a visitor, a working demo is impressive,
and agreeing costs nothing. If the two are mixed, the demo colours the answers about the
problem and the notes cannot be untangled afterwards. So: finish 2b, draw a line on the
recording sheet, and record 2c below the line. A favourable reaction counts as evidence
only when it comes with something that costs the restaurant.

Skip 2c entirely if 2b surfaced no problem a prototype could bear on. Showing a demo to
someone with no problem teaches nothing and uses up the visit.

**Showing it (three minutes at most)**

- Say: "I am building something and I would value your criticism more than your
  approval."
- Show one order, of the kind they described in question 1, placed from start to finish.
  The prototype is the Stage A product in the brief (section 6a): website ordering with
  a cart, ordering by typed conversation, and the staff dashboard, on a fictional North
  and South Indian restaurant with a realistic menu. Show the order being placed and
  then arriving on the dashboard. No real restaurant's name or menu is shown without its
  agreement.
- Telephone ordering can be shown only once Stage B exists, and then as a controlled
  demonstration. Until then say plainly that it is not built, and do not describe what
  it will do as though it were.
- Interviews under 2b need no prototype and can start now. Before the *first*
  demonstration to a restaurant, two things fall due: D-10 in the brief (the launch
  decision date, and which signals mean stop) and step 2 of the proposed timeline for
  Q-007.
- Then ask, and wait after each:
  1. What would stop this from working here?
  2. Where would this order have to appear for your kitchen to make it?
  3. Who here would look after it, and when would they have time?
  4. What would you need to see before you let your own customers use it?
- Do not defend the product. Write down the objections in their words.

**Asking for commitment (in rising order of cost to them — stop at the first no)**

*Discovery — these two may be asked now.*

1. "Could I look at two weeks of your call records and orders, and show you what they
   say?" (section 3). This is rung 1 of the evidence ladder in the brief.
2. "Is there another owner you would introduce me to?"

*Pilot recruitment — not yet.* Asks 3 and 4 wait until Q-007 is answered and the owner
has explicitly authorised pilot recruitment (brief, section 11; proposed timeline in
[open-questions.md](open-questions.md)). Until then, stop after ask 2.

3. "If I ran this here for [four to six] weeks with success measures we agree in
   advance, would you take part?" Hand over the outline in section 4.
4. Only if 3 is a yes: state the pilot price and the price afterwards, then stop talking.
   The owner's stated preference (2026-12-12) is to demonstrate before asking for
   payment, with a free or discounted pilot leading to a regular subscription; the
   figures and the pricing model are the owner's to set and are not decided (D-7 in the
   brief).

**If a restaurant asks about a pilot before recruitment is authorised.** The owner may
say, truthfully: "I am not taking on pilot restaurants yet — I want the terms checked
properly before I ask anyone to rely on them. If you would like to be first, I will come
back to you. The most useful thing meanwhile is two weeks of your call and order
records." Then make ask 1 or 2. Do not name a start date, a length or a price; do not
hand over section 4; and do not treat a spoken yes as agreement. Record it on the sheet
as interest, with the date you will return. It is not rung 2 of the ladder — but it is
the trigger, in the proposed timeline, for bringing the Q-007 consultation forward.

Never ask "would you pay for this?" or "how much would you pay?". The answers do not
predict behaviour. What they pay for today (question 10), and whether they sign the
outline, do.

Record for each ask: yes with a date, no, or a hedge ("send me something", "maybe after
the holidays"). A hedge is a no until it becomes a date.

## 3. Data request

### 3a. What to ask for

At least two weeks, covering two weekends.

| Data | Fields | Where it usually comes from |
|---|---|---|
| Call records | For each call: date and time, caller's number, duration, and whether it was answered, went to voicemail, was engaged, or rang out | The phone company's online account or the bill. Plain landlines often keep no record of unanswered or engaged calls — find this out first |
| Order history | For each order: date and time, channel (phone, counter, own online ordering, each marketplace), total, number of items, whether paid in advance, and the customer's phone number where one was taken | The POS export, the online-ordering export, marketplace reports |
| Corrections | Voids, refunds and remakes with dates, if the POS records them | The POS |
| Context | Opening hours, and who was on shift | The owner |

### 3b. How to ask

- Ask at the end of the interview, never at the start, and offer something back: "I will
  give you a one-page summary of what your own numbers say, whatever they say."
- Offer to sit with them while they download it. Most owners have never opened these
  reports; ten minutes together gets further than a promise to email.
- **Before the data leaves the restaurant**, replace each phone number with a consistent
  code (the same number always becomes the same code), so one caller can be followed
  across calls and orders without anyone being identifiable. Do this on the owner's
  computer, with them watching. Whether more than this is required before receiving such
  data is an open legal question (Q-007). Until it is answered, take away only data made
  anonymous in this way, or a hand tally — never records that identify customers.
- Keep the files outside this repository. Destroy them when the summary has been
  delivered, unless the owner agrees otherwise in writing.
- If they will not share data but will talk, ask them to tally by hand for three
  evenings: calls answered, calls they could not get to, and how many answered calls
  were orders. Weaker, but better than a guess.

### 3c. How to read it

Call records:

1. Plot calls by hour against opening hours. Set aside calls outside opening hours and
   calls under about five seconds (misdials, automated calls).
2. Count unanswered and engaged calls in opening hours, by hour. This is the gross
   number vendors quote. It is not the opportunity.
3. For each unanswered call, check whether the same caller (a) rang again and was
   answered within 30 minutes, or (b) appears in the order history within two hours on
   any channel. These recovered without help.
4. What remains is the **unrecovered missed callers** — the upper limit of what any
   missed-call or call-answering product could add.
5. Not every caller wanted to order. Have staff tally, for a few shifts, how many
   answered calls were orders. Apply that share to the unrecovered callers.
6. Read off the average length of an ordering call, how many calls overlap at peak (two
   callers at once), and the hours when answering collapses. These size the staff-time
   argument separately from the lost-order argument.

Order history:

7. Share of orders and of revenue by channel, and by hour. This replaces the owner's
   estimate in question 2 — note how far apart the two are.
8. Average order value by channel, and items per order. Large, many-item orders are
   where order-taking takes longest.
9. Repeat customers by channel (same code appearing again). A phone-loyal repeat base
   behaves differently from one-off marketplace customers.
10. Voids, refunds and remakes by channel, if recorded: where orders go wrong.

Value of what is being lost = unrecovered callers × share who wanted to order × share a
product might convert × average order × what an extra order earns. Only the first two
terms come from the data. The third comes only from a pilot.

The one-page summary returned to the owner states the gross number, the unrecovered
number, and the channel mix, with no recommendation attached.

## 4. Pilot terms outline

**An outline for discussion, not a contract. It needs review by a lawyer before it is
shown to a restaurant as terms or signed by anyone** (Q-007). Handing it over is pilot
recruitment, which also needs the owner's explicit authorisation (2c). Bracketed items
are blank because the product owner has not decided them, and every number is
provisional. What is piloted is one of the two approved pilot paths, or both in two
phases; which one is not decided (D-17 in the brief). References such as D-7, G-4 and
V-1 are to [product-brief.md](product-brief.md).

| Term | Outline |
|---|---|
| **Purpose** | To find out, with numbers both sides agreed beforehand, whether [the capability being piloted] is worth paying for at this restaurant. |
| **What is piloted** | [One of three, at one location. **Pilot A:** website ordering, website chat with an AI assistant, and the staff dashboard. **Pilot B:** AI telephone ordering, website ordering, and the staff dashboard; at first the assistant answers only calls staff do not answer and calls outside opening hours (D-16, decided), and only once the bar for real callers is met (G-4). **Two phases:** website ordering and the dashboard first, telephone answering added when G-4 is met.] Everything else at the restaurant stays as it is. |
| **Length** | [Four to six] weeks from the first real order, with one check-in each week. [Longer for the two-phase option.] |
| **Price during the pilot** | [Free] or [a reduced fee of $__, credited against the first regular month]. The owner is open to either (2026-12-12). |
| **Price afterwards** | $[__] per month for one location, stated before the pilot starts. [For a pilot with telephone ordering: how many calls or minutes the price includes, and what happens beyond that — unlimited voice use is not assumed to be viable.] [Proposed for discussion: month to month, no setup fee, cancel at any time. The pricing model is not decided (D-7).] |
| **What the restaurant provides** | Its menu, prices, options and opening hours; one named person who watches pilot orders during service; access to the call and order records needed to count results; prompt word when an item sells out or a price changes. |
| **What the provider does** | Sets everything up, including the menu; shows the staff how it works; is reachable [hours to be stated — weekend-evening availability is not yet confirmed by the owner]; reports the agreed numbers each week. |
| **How orders reach the kitchen** | On the staff dashboard, with an audible alert. Staff accept or reject each order, and that is the acknowledgement (D-15, decided). The dashboard is not connected to the POS: if the restaurant wants pilot orders in its till, staff key them in, and the time that takes is measured (V-2). If an order is not acknowledged within [__] minutes, [what happens — D-4, agreed with the restaurant]. |
| **Changing an order** | A customer can change an order until confirming it. After that, changes and cancellations go through the restaurant's staff (D-14, decided). |
| **Success measures, fixed before the start** | Three or four, each a number. For example: at least [__] orders completed through the pilot; no more than [1 in __] needing correction by staff; orders acknowledged within [__] minutes at peak; no more than [__] minutes of staff time a day spent on the pilot. The restaurant chooses at least one of them. They include the four dashboard measures: staff adoption (V-1), time spent keying orders into the till (V-2), missed alerts (V-3) and time to acknowledge (V-4). Every count is reported by channel — website, chat, telephone (M-14) — so that website orders are not taken as evidence about telephone ordering. All thresholds are provisional until agreed with the restaurant. |
| **What happens at the end** | If the measures are met, the restaurant chooses whether to continue at the stated price; nothing renews automatically. If they are not met, the pilot ends, or is extended once by agreement with the changes written down. |
| **Stopping early** | Either side may stop at any time, for any reason, the same day. |
| **If it fails during service** | The restaurant's phone and existing ordering continue to work exactly as before. The pilot is never the only way a customer can order. |
| **Messages to customers** | No automated text or other outbound message is sent to customers until the consent questions are answered (Q-002, Q-004; the owner's rule). [Proposed for the first pilot, not decided (D-3): a website order's status is shown on screen, and a telephone order is confirmed in speech only. Whether the rule also covers email is not decided.] |
| **Telling customers it is automated** | The assistant says it is automated at the beginning of every conversation and call, in natural, concise wording (D-6a, decided). [What else the law requires — for example about recording a call — is subject to Q-003.] |
| **Allergens and dietary questions** | The assistant repeats only the dietary labels the restaurant has approved on its menu, exactly as approved. It never infers that a dish suits a diet, gives no allergy assurance, and refers every allergy question to the restaurant's staff (D-6b, decided). [A recommendation, not yet decided: with real customers the assistant says nothing dietary at all until Q-007 is answered.] Responsibility for menu and allergen information is a legal question (Q-007). |
| **Payments** | [Proposed for discussion: pay at pickup in the first pilot (D-1). If online payment is added, customer payments go to the restaurant's own payment account; the provider never holds the restaurant's money.] (Q-006) |
| **Data** | The restaurant's customer and order data remain the restaurant's. It is used only to run and measure the pilot, is not sold or shared, and is deleted on request when the pilot ends. [Retention of conversations subject to Q-003.] |
| **Reference** | If the pilot succeeds, the restaurant agrees to take a call from one other owner. Optional. |

### Counting what a pilot caused

An order that arrives through a new channel is not necessarily a new order: the customer
might have phoned, walked in, or used the existing page anyway. Which method applies
depends on what is piloted.

| Method | How | Weakness |
|---|---|---|
| **Held-back half** | Each eligible customer contact is randomly either offered the new route or not. Compare how many in each half go on to order. The difference is the true effect. | Needs volume: with 150 in each group, a rise from 30% to 40% ordering is only borderline detectable in a month — expect to need two. The restaurant must accept not offering it to half. Needs order records that can be matched to the contact. |
| Alternate days or weeks | On one day, off the next; compare. | Days differ (weather, events, paydays). Needs more weeks to even out. |
| Before and after | Compare the data-request fortnight with the pilot. | Anything else that changed gets the credit or the blame. |
| Matching alone | Count orders placed through the new route. | Counts everyone who would have ordered anyway. This is what vendors report, and it overstates. Marketplace orders hide the customer's number. |
| Link-click tracking | Where the route is a link, count clicks and, if the order is placed on a page the provider controls, the orders that follow. | Shows the path, not the cause. On someone else's ordering page it shows clicks only. |
| Asking the customer | "Would you have called instead?" | People do not know, and answer kindly. |
| Total sales | Did takings rise? | A handful of orders is invisible in weekly sales. |

Report the most conservative comparison available as the headline and the matched count
beside it, labelled as an upper bound. For a pilot whose claim is saved staff time rather
than extra orders, count instead the staff minutes spent on order-taking before and
during, from a tally the staff keep for three shifts each.

## 5. Recording sheet

One per conversation, filled in within ten minutes of leaving. Their words, not a
summary of them.

```text
RESTAURANT ______________________  City __________  Date ________  Start/end ____/____
Spoke with ______________________  Role ____________  Decides purchases?  Y / N / shared
Cuisine __________  Locations ___  Years open ___  Franchise?  Y / N

SCORECARD (section 1a, 0-2 each)
Takeout share __  Phone as order route __  Visible strain __
Complicated orders __  Owner decides __  Established __          TOTAL __ / 12

FACTS (section 1b)
"Order online" leads to: none / marketplace only / marketplace direct page /
                         POS page / paid platform / own cart     Name: ____________
POS in use ____________   Screens on counter ___   Printers ___
Phone service: landline / internet phone / through POS / unknown   Call records exist? Y / N / ?
Phone, text or answering tools in use ______________________________________
Languages customers order in ______________   Phone orders paid: in advance / at pickup

--- PROBLEM EVIDENCE (section 2b) -------------------------------------------------
Channel mix, their estimate (out of 10):
  phone __  counter __  own online __  delivery apps __  messages __  other __
  How they know: ___________________________________________________________
How an online order reaches the kitchen: ______________________________________
How a phone order reaches the kitchen:   ______________________________________
Keyed into the till?  Y / N   By whom ________   Time: typical ____  large ____   Timed? Y / N
Customer messages (text, apps, social): what happens to them ___________________

Problems raised BEFORE any prompt (exact words):
  1. _______________________________________________________________________
  2. _______________________________________________________________________
Last order that went wrong, and its cost: _____________________________________
Order changed or cancelled after placing: how / what staff did / per week ________
Unanswered calls: what happens / ever measured? ______________________________
Where the extra Friday person would go: ______________________________________

Paid for today (tool - monthly cost - keep or cancel):
  ___________________ $____  K / C     ___________________ $____  K / C
  ___________________ $____  K / C     ___________________ $____  K / C
Tried and stopped (what - why): ______________________________________________
What the POS vendor offers; used? why / why not: ______________________________
Last purchase: heard via ________  decided by ________  took ________  contract? Y / N
Typical pickup order $_____   One more order worth, after food cost $_____

=== LINE: everything below is reaction to a solution, not problem evidence =========
Prototype shown?  Y / N     If N, why not: __________________________________
What would stop it working here (exact words): ________________________________
Where the order must appear: _________________________________________________
Who would look after it: _____________________________________________________
What they would need to see first: ___________________________________________

COMMITMENTS (yes + date / no / hedge)
  Data (two weeks of calls and orders)  ______________
  Introduction to another owner         ______________  Name: ______________
  They asked about a pilot?  Y / N      Return by: ______________
  -- the next two only after Q-007 is answered and recruitment is authorised (2c) --
  Pilot outline accepted                ______________
  Pilot price stated $____ / after $____   Response: ______________

PILOT CHECK (section 1c)  1__ 2__ 3__ 4__ 5__ 6__ 7__   All seven?  Y / N
Surprises - anything that contradicts what the project assumes: ________________
Follow-up promised, and by when: _____________________________________________
```

After every five sheets, read them together and write down: which problems were raised
unprompted and how often; the range of monthly spend on ordering and phone tools; which
POS systems appeared; how many reached each level of commitment; and which lines of the
scorecard did and did not predict a useful conversation.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-12 | Initial draft. Replaces and broadens section 13 of the discovery notes: qualification scorecard, interview guide for all channels with a separated demo and commitment section, data request, pilot terms outline, recording sheet. | — |
| 2026-12-12 | Aligned with the product brief approved on 2026-12-12; still Draft. **Discovery and pilot recruitment separated** (the owner's direction): "Read this first", 1c, the commitment asks in 2c and the recording sheet now mark the data request and the introduction as discovery, and the pilot ask, the outline and any price as recruitment that waits for Q-007 and the owner's authorisation; wording added for a restaurant that asks about a pilot meanwhile. **Stale statements removed:** "no product has been chosen" and "no MVP has been chosen" replaced by the approved direction, with the choice of pilot undecided (D-17). **Interview guide:** questions 4a (time to key an order into the till) and 6a (orders changed or cancelled after placing) added without renumbering. **Demonstration:** the prototype is the Stage A product on the fictional Indian restaurant. **Pilot outline:** what is piloted names Pilot A, Pilot B and the two-phase option, with Pilot B starting on unanswered and after-hours calls (D-16); the route to the kitchen is the dashboard (D-15); a row on changing an order (D-14); success measures include V-1…V-4 and counts by channel (M-14); disclosure follows D-6(a) and dietary information D-6(b); the price afterwards no longer presents "month to month, no setup fee" as settled (D-7); messages and payments follow D-3 and D-1 as proposals. **Smaller:** 1b notes on phone service and languages (D-16, D-5); 1c line 5 on call data for a telephone pilot; 3b limits what may be taken away until Q-007 is answered. | — |
