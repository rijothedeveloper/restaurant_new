# Voice feasibility experiment — plan for Step 1 (D-19)

| | |
|---|---|
| **Status** | Draft |
| **Owner** | ai-architect |
| **Approved by / on** | — |
| **Last changed** | 2026-12-13 |

The plan the owner asked for before Step 1 of the voice feasibility experiment is run: "Define the test dataset, scoring method, success criteria, failure criteria and limitations before execution" (owner, 2026-12-13; [discovery-notes.md](discovery-notes.md) §2). It covers Step 1 only — "listening and timing tests that need no part of the product" ([product-brief.md](product-brief.md) §16, D-19). Step 2, a spoken trial on the Stage A ordering engine, "remains pending separate approval after the real-model typed conversation evaluation has passed" and is not planned here.

**This plan authorises nothing.** It chooses no supplier and no architecture, so it has no decision record. No account is opened, no terms are accepted, no money is spent, no recording is collected and no audio is sent anywhere until the owner has (1) approved this plan, (2) settled the questions in section 11, and (3) authorised each named service in section 10, one by one. "The proposed Step 1 budget is not spending authorization" (owner).

**How to read it.** Everything here is a RECOMMENDATION by `ai-architect` unless labelled otherwise. **OC** = OWNER-CONFIRMED. **ASSUMPTION** = believed, not confirmed; all are listed in section 14. Prices are **published prices** with their source, read on 2026-12-13: **[FETCHED]** = the provider's page was opened through an automated page reader; **[SNIPPET]** = seen only in a search summary, a lead and not a fact; **not verified** = I could not establish it. Costs are **ESTIMATE** unless **MEASURED** — nothing is MEASURED yet. Every number is provisional. Prices and terms change: the founder should open each cited page again on the day a service is authorised.

## 1. What Step 1 is, and what it is not

Step 1 has three parts (brief §16, as proposed), none of which needs any part of the product:

1. **Listening test.** Short recordings of spoken orders from the fictional menu are passed through speech services' own trial tools and scored by hand.
2. **Timed role-play.** The founder reads the assistant's part aloud while a volunteer orders; a stopwatch gives the length of an order call. Nothing is recorded.
3. **Desk cost model.** Published prices × the timed durations × an assumed mix of calls.

It contains no conversation with an AI, no ordering engine, no telephone number and no code. "Do not implement production voice infrastructure" (owner). What it can tell the owner is narrow and worth having early: whether Indian dish names survive being spoken in different accents and over telephone-quality sound at the *listening* stage, how long an order call is likely to be, and whether published prices leave room under the two cost bars. What it cannot tell is set out in section 8, result by result.

**Separate from the architecture decisions.** The owner (2026-12-13): "Keep the existing Step 1 experiment separate from these architecture decisions." No result or choice in this plan is an input to ADR-0002 to ADR-0011, and no architecture decision waits on it. A choice of voice approach or voice supplier would be a later decision record of its own, after approved Stage B requirements.

## 2. Terms used

| Term | Meaning, in one sentence |
|---|---|
| Speech-to-text (STT) | A service that turns audio into written words — a **transcript**. Also called speech recognition. |
| Text-to-speech (TTS) | The reverse: a service that speaks written text aloud. |
| Word error rate (WER) | The words a transcript got wrong (substituted, dropped or added) divided by the words actually spoken; 10 wrong in 100 is 10%. Lower is better. |
| Batch and streaming recognition | *Batch* hears a whole recording before answering; *streaming* transcribes while the caller is still speaking, as a live call requires, and is usually a little less accurate. Trial tools that take an uploaded file work in batch. |
| Vocabulary hints | A list of unusual words (here, dish names) given to an STT service so that it expects them. Providers call them keyterms or keywords. |
| Speech-to-speech model | One AI model that listens to audio and replies in audio directly, with no written transcript in between. |
| Function calling | The model does not act itself: it emits a structured request such as `add_item("Garlic Naan", quantity 2)`, the product's own code carries it out under the ordering rules, and the result is handed back to the model to speak. |
| Turn-taking; end-of-turn detection | Deciding when the caller has finished speaking. Too eager, and "two garlic naan and… um…" is cut off; too slow, and there is dead air. |
| Barge-in | The caller starts talking while the assistant is still speaking, and the assistant must stop and listen. |
| Latency | The pause between the caller finishing and the assistant starting to reply. |
| Telephone-quality (narrowband) audio | Ordinary phone lines carry a narrow band of sound, sampled 8,000 times a second and compressed (the "G.711 μ-law" format); a phone's voice-memo recording carries several times more detail. Consonants such as *s*, *f* and *th* suffer most. |
| Signal-to-noise ratio | How much louder the speech is than the background noise. |
| "Consistent with" range | The range of true rates that could plausibly have produced a measured rate from a small sample (a 95% confidence interval). Section 8 gives them in plain numbers. |

## 3. Three levels of accuracy, kept apart

The owner: "Distinguish between transcription accuracy, menu-item recognition accuracy and complete-order accuracy."

| Level | Unit counted | Counted correct when | Denominator | Scored by | Typed counterpart (requirements §6) |
|---|---|---|---|---|---|
| **L1 Transcription accuracy** | A word | The transcript has the word that was spoken, after the normalisation in section 6. Reported as WER. | Words actually spoken in the utterance (the "as spoken" reference, 5.6) | The founder, by counting | None. Typed input needs no transcription — this is the stage voice adds in front of everything else |
| **L2 Menu-item recognition accuracy** | One requested dish in one utterance (an **item mention**) | The right dish can be identified from the transcript. Two figures: **strict** — the name, or an accepted spelling of it, is there; **lenient** — strict, plus garbled names that a reader holding only the transcript and the menu still names correctly (6, steps 4–5). Wrong-dish confusions are counted separately. | Every item mention in the final intended orders | The founder, with a blind second reader for the lenient cases | E-5 (EVAL-011) — but E-5 is taken from the assistant's read-back after a conversation; L2 is taken from a transcript before any assistant exists. Quantities (E-6) and modifiers (E-7) are scored beside it the same way |
| **L3 Complete-order accuracy** | One whole order | Every item, quantity, option and correction is right, with nothing added. No partial credit. | Orders attempted | In Step 2 and Stage B: mechanically, from the cart behind the read-back | E-1 (EVAL-010) |

**Why they differ, and why one does not imply the next.**

- *Good L1, bad L2.* "Can I get one panic tikka masala and a mango lassi" has one wrong word in eleven — a WER of 9%, which sounds fine — and the wrong word is the dish. Errors gather in the rare words, and on this menu the rare words are the order.
- *Bad L1, good L2.* "I would like to get uh two garlic naans" for "I'd like two garlic naan" scores several word errors, and the order is intact.
- *Good L2, bad L3.* Every dish can be right while the order is wrong: "fifteen samosas" heard as "fifty", "extra hot" attached to the wrong curry, or a correction ("actually make that three") not applied. And L3 depends on things no recording contains: the assistant's clarifying questions, its read-back, and the ordering rules.
- *Compounding (an illustration, not a prediction).* If 92% of item mentions were recoverable from the transcript and the assistant then handled 98% of those correctly (typed E-5's provisional target), about 90% of items would survive; an order of 2.5 items would have all its dishes right about 0.90^2.5 ≈ 77% of the time, before quantities, options and corrections. Mistakes are not independent, so this only shows the direction — the same caution as requirements §6.2 — and it is why "do not assume component accuracy targets mathematically guarantee complete-order accuracy" (owner, 2026-12-12) applies with more force to speech.

**What Step 1 can measure with each kind of test.**

| Test | L1 | L2 | L3 |
|---|---|---|---|
| Listening test: recordings → STT trial tool → hand scoring | Yes | Yes, at transcript stage, strict and lenient | **No.** A stand-in is reported — *whole-utterance accuracy*: every item, quantity and option of one utterance recoverable from its transcript. It is not spoken E-1 and is never called complete-order accuracy |
| Optional extension E1 (section 9): the same utterances spoken live to a speech-to-speech or managed assistant that only repeats back what it heard | No. OpenAI documents that the transcript such a session can return is made by a separate transcription model, so scoring it would measure that other model; for Gemini Live the source of the transcript is not verified (section 9) | Roughly, from what it repeats back, for one live speaker | No |
| Timed role-play | No | No | No — a person is listening, not a system |
| Step 2 (not approved) | Yes | Yes | Yes — the first place complete-order accuracy can be measured |

**Three kinds of evaluation, kept apart.** The owner (2026-12-13): "Distinguish traditional transcription evaluation from native audio understanding and end-to-end voice ordering." The levels above say *what* is counted; these say *what is being tested*. The three approaches are those of section 9.

| Kind | What goes in, and what comes out | Scored at | Speaks to | Can support | Cannot support | Where it happens |
|---|---|---|---|---|---|---|
| **1. Traditional transcription evaluation** | A recording in; a transcript out | L1; and L2 *through the transcript*, strict and lenient | Approach 3's first stage directly; approach 1 through the STT engines it rents; approach 2 hardly at all | "This transcription service, on these recordings, keeps or loses the dish names" | Anything about a model that understands audio directly; anything about a conversation | **Step 1's listening test** |
| **2. Native audio understanding** | A recording in, with the menu and one instruction; the model's own structured understanding out — items, quantities, options and the final state after a self-correction, as a function call or a structured reply. No transcript in between. One utterance at a time; no dialogue | L2 and whole-utterance accuracy, read from the structured answer. Not L1: there is no transcript to score | Approach 2 directly — the live models accept recorded audio (9.1). Approaches 1 and 3 work through a transcript, so this kind does not test them; 9.1 sets a transcript-based comparison arm beside it | "Given this audio and this menu, this model does, or does not, name the right dishes, quantities and options" — on identical audio across models | Turn-taking, end-of-turn detection, barge-in, repair by asking, read-back, confirmation, the pause a caller hears; complete-order accuracy | **Not in Step 1.** Extension E1 is a live, one-voice, no-code approximation of it; the optional future benchmark of 9.1 would do it on the recordings |
| **3. End-to-end voice ordering** | A live, multi-turn spoken conversation with the ordering engine attached | L3 (spoken E-1), with E-4 and the reply pause | Whichever approach is actually connected for the trial | "Spoken orders come out right, or do not, under these conditions" | Real callers; a restaurant's line | **Step 2 and Stage B only** |

A result of one kind is never reported as a result of another. That is the standing instruction — "Avoid drawing conclusions about end-to-end voice ordering from isolated speech recognition tests" — applied one level further down: a transcription result is not a native-audio result, and neither is an ordering result.

## 4. The owner's ten topics

| # | Topic | What Step 1 measures, and how | What it cannot measure, and where that waits |
|---|---|---|---|
| 1 | Indian dish-name recognition | L2 on all 17 menu items and 10 further test names (5.3), each spoken by every speaker, with and without vocabulary hints; the list of what each name was heard as. | Per-dish rates — each dish is heard only 4 to 8 times, which is anecdote. How a real restaurant's callers say its dishes: Stage C, on the real menu. |
| 2 | Similar-sounding menu items | Ten confusable sets found in the menu (5.4), each placed in at least one utterance; wrong-dish confusions counted as their own class. | Whether an assistant would ask "naan or garlic naan?" instead of guessing (I-5). That needs a conversation: Step 2. |
| 3 | English accents, including Indian accents | Every measure reported per speaker: at least two varieties of Indian-accented English and one American (D-5). | Accent as such. With one speaker per accent, a poor result may be the person, the phone or the room (section 8). |
| 4 | Quantities and modifiers | Quantity and option slots scored in the M utterances, including traps: "fifteen/fifty", "thirteen/thirty", "Family Dinner for four", "four garlic naan", "hot/extra hot". | Whether an option lands on the right cart line, whether required choices are asked for, whether the cart is valid — the assistant and the ordering rules: Step 2. |
| 5 | Customer corrections | Self-corrections inside one utterance ("two garlic naan — actually make that three"): is the *final* intent recoverable from the transcript? Counts only. | Corrections across turns, after the assistant's read-back — which is what E-8 measures. Step 2. |
| 6 | Background noise | The same recordings with noise mixed in at one fixed, written-down level, then converted to telephone quality (5.5). | Real callers' surroundings; the way people speak differently over noise; other voices in the room; any noise suppression a live platform applies. Step 2 in part; real callers only in a pilot. |
| 7 | Natural speech, hesitation and interruptions | Scripted hesitations, restarts and a two-second mid-sentence pause (H utterances); unscripted orders from goal cards (F utterances). The role-play counts how often a caller talks over the read-back. | **Turn-taking, end-of-turn detection, barge-in and latency: nothing.** A recording has no other party to interrupt. Step 2. |
| 8 | Telephone-quality audio | Half of each speaker's recordings converted to 8 kHz μ-law, so the loss from quiet to telephone is measured on identical speech; a small real-call check in the founder's voice. | Weak signal, dropped packets, speakerphone, car kits, and the actual path from a carrier to a provider. Step 2 (a test number) and Stage B. |
| 9 | Estimated conversation duration | Ten role-played orders timed by phase, plus a stated allowance for an AI's pauses and repeats (12.1). | An AI's actual pauses, wordiness and repair turns; real callers. Step 2, then a pilot. |
| 10 | Estimated cost per minute and per completed order | Desk model for each of the three approaches (12.2–12.4), every figure labelled. | Any MEASURED cost; what silence, retries and failed calls do to a bill; the real share of non-order calls, which only a restaurant's call data shows. Step 2, Stage B, pilot. |

## 5. Test dataset

Version **VF-1**. Changing the script or the vocabulary makes a new version; results from different versions are not pooled (the rule of EVAL-001).

### 5.1 Speakers

Four adults: **S1** the founder; **S2** and **S3**, two different varieties of Indian-accented English (for example one speaker whose first language is South Indian and one whose first language is North Indian); **S4**, American-accented English, ideally someone who does not normally say these dish names. A fifth speaker is optional and is the first thing cut if time runs short. Speakers appear in every file and report as codes only. S2 to S4 take part only after the gate in section 11.

### 5.2 Script — 16 utterances per speaker

Read naturally, once, at ordinary speed, into a phone's voice-memo app in a quiet room, the phone held as for a call. An utterance is recorded again only if the speaker is interrupted, and what was actually said, slips included, becomes the reference (5.6). Each utterance is saved as its own file, and the file the phone produced is kept unaltered beside any converted copy (VA-8); Step 1 does not need this, but it keeps a later re-test possible at no cost (9.1, R-12). `*` marks test vocabulary; `†` an off-menu name. **T** marks the eight utterances that are also made into the telephone and noise conditions.

| ID | T | Type | Say |
|---|---|---|---|
| N1 | T | Names | "Hi, I'd like a masala dosa, a plain dosa and two medu vada." |
| N2 | T | Names | "Can I get one chicken tikka masala, one paneer tikka masala and a paneer tikka." |
| N3 | T | Names | "Two naan, two garlic naan and a butter naan* please." |
| N4 | | Names | "A samosa, a chana masala, and a rava dosa* with extra sambar." |
| N5 | | Names | "One vegetable biryani, one chicken biryani with raita, three tandoori roti and a gobi manchurian*." |
| M1 | T | Quantities, modifiers | "One butter chicken, medium, large, with extra sauce and basmati rice, and four garlic naan." |
| M2 | | Quantities, modifiers | "Two masala dosas, one ghee roast and one Mysore, both with extra coconut chutney." |
| M3 | T | Quantities | "Fifteen samosas, thirteen mango lassis and six gulab jamun*, for a party." |
| M4 | T | Quantities, modifiers | "The family dinner for four, with lamb rogan josh and chana masala, vegetable biryani, four tandoori roti, mild." |
| C1 | T | Self-correction | "Two garlic naan — actually make that three — and one chicken biryani with a boiled egg, hot, no sorry, extra hot." |
| C2 | | Self-correction | "A paneer tikka masala, medium, regular… no wait, not the masala, just the paneer tikka, medium." |
| C3 | | Self-correction | "One lamb rogan josh, large, mild, and a mango lassi. Oh — scratch the lassi, make it a tandoori chicken* instead." |
| H1 | T | Hesitation | "Um, can I get, uh, the… the palak paneer*, and, hmm, [pause two seconds] two chicken sixty-five*, and, yeah, a dal makhani*." |
| H2 | | Hesitation, off-menu | "So, like, an uttapam* and an idli*, and, um, do you have chicken chettinad†… or malai kofta†? And a masala chai†." |
| F1 | | Free-form | Goal card: "Order dinner for two from the menu sheet, in your own words." Not read from a script. |
| F2 | | Free-form | Goal card: "Order lunch for yourself, then change your mind about one thing before you finish." |

Per speaker this gives about 40 item mentions (34 scripted, about 6 free-form), about 20 options, 4 self-corrections, and 3 off-menu names. Over four speakers: 64 recordings, about 160 item mentions, about 80 options, 16 corrections. The T utterances carry 20 item mentions per speaker, 80 in all, in each of the telephone conditions. Every one of the 17 menu items is said at least once by every speaker.

### 5.3 Test vocabulary — not a change to the approved menu

The fictional menu (requirements §5.1) has 17 items, too few to test dish-name recognition broadly. These names are **test vocabulary for this experiment only**. They are not added to the menu, the example data or any requirement.

- **Extended test names (10), included in the vocabulary hints:** Butter Naan, Rava Dosa, Gobi Manchurian, Gulab Jamun, Tandoori Chicken, Palak Paneer, Chicken 65, Dal Makhani, Uttapam, Idli. Chosen for sounds English recognisers find hard, for a number inside a name (Chicken 65 beside a quantity), and to sit beside real menu items (Butter Naan beside Butter Chicken and Garlic Naan; Tandoori Chicken beside Tandoori Roti).
- **Off-menu names (3), deliberately left out of the hints:** Chicken Chettinad, Malai Kofta, Masala Chai. They test the opposite failure: a recogniser primed with the menu turning something that is *not* on it into something that is. Counted separately as **false menu matches**.

### 5.4 Similar-sounding sets identified in the menu

A confusion *inside* the menu is the dangerous kind: it produces a valid order for the wrong dish, which only the read-back can catch (I-4).

| Set | Members | Where tested |
|---|---|---|
| 1 | Naan · Garlic Naan · Butter Naan* — one dropped word changes the dish | N3, M1, C1 |
| 2 | Chicken Tikka Masala · Paneer Tikka Masala · Paneer Tikka · Chana Masala — the pair REQ-042.2 already treats as ambiguous in typing | N2, N4, C2, M4 |
| 3 | Masala Dosa · Plain Dosa · Rava Dosa* · "Mysore" (a dosa style) | N1, N4, M2 |
| 4 | Chicken Biryani · Vegetable Biryani (also a Family Dinner rice choice) | N5, C1, M4 |
| 5 | Samosa · "extra sambar" | N4, M3 |
| 6 | Tandoori Roti · Tandoori Chicken* · Raita | N5, M4, C3 |
| 7 | Butter Chicken · Butter Naan* · Chicken 65* | M1, N3, H1 |
| 8 | Hot · Extra hot; Extra sauce · Extra sambar; "regular" as a size and as a dosa style | C1, M1, N4, C2 |
| 9 | Numbers: fifteen/fifty, thirteen/thirty, "for four", "four garlic naan", "two/to", "sixty-five" in a name | M3, M4, M1, H1 |
| 10 | Medu Vada (unavailable — it must still be *heard*, so that an assistant could say so) · Masala Dosa | N1 |

### 5.5 Conditions, and how they are produced without building anything

| Code | Condition | Files | How it is made |
|---|---|---|---|
| **Q** | Quiet, full quality | All 16 per speaker (64) | The recording as made. |
| **T** | Telephone quality | The 8 T utterances per speaker (32) | The Q file converted in a free audio editor to one channel, 8,000 samples a second, μ-law encoding — the format an ordinary phone line delivers. The Audacity editor lists this export [SNIPPET, Audacity manual]; whether its batch feature can convert all files in one pass is not verified. |
| **TN** | Telephone quality with noise | The same 8 per speaker (32) | One noise recording mixed under the Q file at one fixed level — clearly audible, every word still easy for a person to follow — and then converted as for T. Same noise file and level for every speaker; the level is written down. The noise is the founder's own recording of household or car noise containing **no other person's intelligible speech**. |
| **RC** | Real phone call (a check on T) | The 8 T utterances, founder's voice only (8) | Spoken over an ordinary call between two of the founder's own phones and captured at the far end (the phone's own call recording, or a voicemail left on the second phone). It shows whether the conversion in T resembles a real line. |

This is a change from the proposal's split ("half in quiet, a quarter with background noise, a quarter recorded over an ordinary phone call"). **Why:** if different recordings are used for each condition, a difference between conditions is mixed up with differences between sentences and speakers. Re-using the *same* speech in Q, T and TN means the only thing that changed is the sound quality, so a smaller sample shows a real loss. It also means volunteers record once, in quiet, and no volunteer is recorded on a phone call. Noise is put on top of telephone audio, not full-quality audio, because that is the only form in which an assistant on a phone line would ever meet it. Totals: 128 derived and original files plus 8 RC = **136 files, about 27 minutes of audio** at roughly 12 seconds each (ESTIMATE).

### 5.6 Reference format — "what was said and meant"

One entry per recording, written by the founder from the Q recording before any service is run, and confirmed by the speaker for the free-form utterances:

```
ID: S2-C1                     Speaker: S2    Type: self-correction    Dataset: VF-1
Script:      "Two garlic naan — actually make that three — and one chicken biryani
              with a boiled egg, hot, no sorry, extra hot."
As spoken:   two garlic naan actually make that three and one chicken biryani with a
             boiled egg hot no sorry extra hot                         (20 words)
Intended order (final):
  1. Garlic Naan      | qty 3 | —
  2. Chicken Biryani  | qty 1 | Spice level: Extra hot; Biryani extras: Boiled egg
Superseded:  Garlic Naan qty 2; Spice level: Hot
Off-menu names: none
```

"As spoken" is the L1 reference (what was actually said, with fillers such as "um" removed). "Intended order (final)" is the L2 reference and the reference for quantities, options and corrections. The T, TN and RC files share the reference of the Q file they came from.

## 6. Scoring method

1. **Freeze before running.** The references (5.6), the vocabulary-hint list (the 17 menu names, the 10 extended test names and the option names — not the off-menu names) and the **accepted-spellings list** are written down first. The spellings list starts from the variants the typed assistant is already required to accept (REQ-042.1: "biriyani", "panneer", "nan", "dhosa", "lassie"), plus plurals and numerals ("2" = "two").
2. **Run.** Each file goes through each authorised configuration (a service, a model, hints on or off). The transcript is pasted into the scoring sheet unedited, with the date and the model name the tool shows.
3. **L1.** Lower-case both texts, drop punctuation and fillers, apply the accepted spellings, then count substituted, dropped and added words. WER = that count ÷ words in "as spoken".
4. **L2, per item mention — one of four classes.** **A** — the name or an accepted spelling is present. **B** — garbled, but sounds like the dish and fits no other name on the menu-and-test list better ("panic tikka", "my sore dosa"). **X** — reads as a *different* name on the list ("naan" for "garlic naan"): a wrong-dish confusion. **M** — missing or unrecoverable. A transcript that spells "dosa" differently is therefore not a failure: an accepted spelling is A, and an unlisted one is B, not X.
5. **Blind reader for every B.** The founder knows what was said and will tend to be generous. So each B is shown to a second reader who has only the transcript and the menu-and-test list — not the reference — and who writes down what they would take the order to be. B stands only if the blind reader names the right dish; otherwise it becomes M. The reader may be a volunteer, or Claude in a session given only that text (no audio and no personal data are involved; it is a stand-in reader, not an evaluation of a model).
6. **Quantities, options, corrections.** For each item in class A or confirmed B: quantity right or wrong. Each requested option: recoverable or not. Each self-correction: is the final state — not the superseded one — recoverable? Off-menu names: heard as off-menu, or turned into a menu name (a false menu match).
7. **Whole utterance.** Yes only if every item, quantity, option and correction is right and nothing was added; given strict (A only) and lenient.
8. **Ambiguity and disagreement.** A new spelling met during scoring is added to the accepted list with the date and applied to every transcript of every service alike. Anything the founder cannot classify is marked "unclear", listed in the report, and counted as M in the headline figure.
9. **Recorded per transcript:** file ID, speaker code, condition, configuration, date, transcript, word count and errors, the class of each item mention, each quantity and option, each correction, false menu matches, whole-utterance strict and lenient, the blind reader's answer, notes.
10. **Reported** as counts with percentages — "131 of 160, 82%" — never a percentage alone (the owner's rule, requirements §6), by speaker, condition and configuration, with the full list of what each dish name was heard as. That list is the most useful output: it is what a later design would act on.

**One round of adjustment** (the proposal's limit) means exactly one thing in Step 1: turning the vocabulary hints on. Results are given without and with them.

## 7. Success criteria, failure criteria, and the band between

Every number is **provisional**. They are applied to the best single configuration after the one adjustment round, pooled over speakers unless stated. Because Step 1 cannot show that voice ordering is feasible (section 8), the verdicts are named for what they are: *no obstacle found at the listening stage*, or *obstacle found*.

| # | Measure | No obstacle found | Obstacle found | Where the number comes from |
|---|---|---|---|---|
| K1 | Item recognition, lenient, Q | ≥ 90% pooled **and** ≥ 80% for every speaker | < 70% for any speaker | The proposal's figures (E-5 ≥ 90% overall, ≥ 80% for every accent; under 70% for any accent). Changed from "accent" to "speaker": one speaker per accent cannot tell the two apart |
| K2 | Item recognition, lenient, T | ≥ 85% pooled, and no more than 8 points below the same utterances in Q | < 75% pooled | New; judgement, no source. Every real call is telephone audio; the proposal named this risk and gave it no number |
| K3 | Item recognition, lenient, TN | ≥ 75% pooled | < 60% pooled | New; judgement. G-4's eventual bar includes noisy calls |
| K4 | Wrong-dish confusions (class X), Q | ≤ 3% of item mentions | > 10% | New; judgement. The read-back catches them, at the price of a correction turn each |
| K5 | Quantities right, of items recognised | ≥ 95% | < 85% | Judgement; set below typed E-6's 99% on purpose |
| K6 | Options recoverable | ≥ 85% | < 70% | Judgement; typed E-7 is 97% |
| K7 | Self-corrections | Counts only — 16 corrections is under the 30 that EVAL-014 requires before any verdict | — | Requirements §6.2 |
| K8 | Whole utterance, lenient, Q | Reported beside a 75% orientation mark; not a pass mark | — | Borrowed from the proposal's "spoken E-1 ≥ 75% in quiet", which Step 1 cannot measure |
| K9 | WER (L1) | Reported; no threshold | — | It decides nothing by itself (section 3) |
| K10 | Desk cost per minute, at the timed durations | At or under the G-8 bar (12.4; $0.17 if order calls take 3 minutes) for at least one approach | Over $0.30 a minute, or over $1.50 per order call, for every approach | The proposal; G-4; G-8; notes §23 |
| K11 | Length of a typical order call (12.1) | ≤ 4 minutes | > 6 minutes | Judgement. The brief assumes 3; at 6, G-4's $0.90 allows only $0.15 a minute |

**In between: the owner decides with the numbers.**

**What a verdict triggers.** *No obstacle found* on K1 to K6, K10 and K11 supports asking for Step 2 when its own condition is met; it is not evidence that voice ordering works. *Obstacle found* on any line stops the path to Step 2 and brings S-7's question to the owner early, as proposed — with one caution: K1 to K6 are evidence about recognition by transcript only, so before concluding anything the owner may first want extension E1 (section 9).

**Not assessable in Step 1,** and carried unchanged to a Step 2 plan: spoken E-1 ≥ 75% in quiet, E-4 at 100%, and a typical pause of 2 seconds or less (over 4 fails).

## 8. Limitations — what each result can and cannot support

The owner: "Avoid drawing conclusions about end-to-end voice ordering from isolated speech recognition tests." The Step 1 report repeats this table beside its figures.

| Result | Supports the claim | Does not support the claim |
|---|---|---|
| L1 (WER) | "This service, on these recordings, wrote down about this share of words wrongly." | Anything about orders. |
| L2 high in Q | "At the listening stage, recognition of these dish names in these four voices is not an obvious obstacle for a design that works from a transcript." | "The assistant will take orders correctly" — no assistant was involved. Nor "streaming on a live call will do as well": the trial tools hear the whole file first. Nor "the pipeline is the better approach": the other approaches were not measured. |
| L2 low | "A design that relies on this service's transcript has a problem with these names or voices, even with hints." | "Voice ordering is not feasible." Models that understand audio directly are not scored by a transcript and are not tested in Step 1 — the same recordings could be put through them later (9.1) — and a conversation can repair a mis-hearing by asking. |
| Per-speaker differences | "This speaker was recognised worse." | "This accent is recognised worse" — one person per accent. |
| Q → T → TN losses | "Narrow-band conversion and this noise, at this level, cost about this much on identical speech." | How real lines, real rooms and real callers behave. |
| Self-corrections | A list of what happened to 16 corrections. | Any rate; anything about corrections made in reply to a read-back. |
| Whole-utterance accuracy | "This share of single utterances came through with every element recoverable." | Spoken E-1 or complete-order accuracy. No conversation, read-back or ordering rule was exercised. |
| Role-play timings | "A person reading the assistant's part took this long for these orders." | How long an AI takes. The model in 12.1 is an ESTIMATE. |
| Desk cost model | "At published prices and these durations, the estimate is under, or over, the bars." | That G-4 or G-8 is met. Nothing is MEASURED until a real bill exists. |

**Sample sizes, in plain numbers.** Ranges are 95% "consistent with" ranges. They assume every item is an independent trial, which is not true — items from one speaker and one sentence succeed or fail together — so the real uncertainty is somewhat wider than shown.

| Figure | Rests on | If the measured rate is… | …the true rate is plausibly anywhere from |
|---|---|---|---|
| Item recognition, pooled, Q | about 160 item mentions | 90% | 84% to 94% |
| Item recognition, one speaker, Q | about 40 | 80% | 65% to 90% |
| Item recognition, T or TN, pooled | 80 | 85% | 76% to 91% |
| Whole utterance, pooled, Q | 64 utterances | 75% | 63% to 84% |
| Whole utterance, one speaker | 16 | 75% | about 51% to 90% |
| Self-corrections | 16 | 13 of 16 (81%) | 57% to 93% — hence counts only |
| One dish | 4 to 8 mentions | — | No rate is given |

So the experiment can show that something is badly wrong, or roughly right. It cannot rank two services that differ by less than about 8 points, and a drop of less than about 8 points between Q and T may be chance.

**Also outside Step 1:** spoken names, phone numbers and pickup times; allergy statements (P-26) and dietary questions (I-7); abandoned and non-order calls (C-5, C-6); several calls at once; real callers; a restaurant's line; anything legal about real calls (Q-003); demand. A good result is on no rung of the commercial ladder.

## 9. Three architectural approaches — relevance to this experiment

The owner: "Evaluate the relevance of three architectural approaches… Consider Telnyx, OpenAI Realtime and Gemini Live among the candidates." This is an evaluation of what Step 1 can learn about each. **It is not a choice of architecture**; that needs approved Stage B requirements and a decision record.

In all three, the ordering engine sits in the same place — behind function calling. The assistant proposes "add two Garlic Naan"; the product's own rules decide, price it and hold the cart (brief §7; BR-055). What differs is who does the listening, thinking and speaking, and who owns the turn-taking.

| | 1. Managed voice AI assistant | 2. Native speech-to-speech model with function calling | 3. Separate STT, LLM and TTS pipeline |
|---|---|---|---|
| What it is | A hosted platform that bundles the phone number, STT, a language model, TTS and turn-taking. You configure instructions and "tools" in a portal. Usually approach 3, run by someone else. | One model hears audio and answers in audio. The product keeps a live session open with it, gives it the menu and the list of functions, and connects the phone line separately. | Three services chained by the product's own code: audio → transcript → the language model → reply text → spoken audio. |
| A spoken order, step by step | Caller → the platform's number → its STT → its language model, with our instructions → a tool call over the internet to our ordering engine → result → its TTS → caller. | Caller → phone line → our session code → the model, which emits a function call → our code → ordering engine → result back to the model → the model speaks. | Caller → phone line → STT → transcript → the same kind of assistant as Stage A's typed chat, with function calling → ordering engine → reply text → TTS → caller. |
| Where the ordering engine sits | Behind the platform's tool calls, which the product must expose to the platform securely. | Behind function calls handled in the product's own session code. | Behind the typed assistant's function calls; closest to "typed chat with ears and a mouth". |
| What the product must build | Least: the tool endpoints and the configuration. | The session handling and the phone connection. | Most: streaming, turn-taking, barge-in and the latency of three hops. |
| Named candidates | Telnyx Voice AI assistants | OpenAI Realtime (`gpt-realtime-2.1`); Gemini Live (`gemini-4-live`) | Any STT + any language model + any TTS; for example Deepgram or a provider's transcription model for the STT stage |
| What the listening test says about it | Indirectly useful: Telnyx's assistant offers Telnyx (Whisper), Deepgram and Azure as its STT [FETCHED], so a file test of those engines approximates what it would hear — but not its streaming mode, turn-taking or line handling. | **Little, and only indirectly.** Step 1 scores transcripts, and these models do not understand speech by way of one. OpenAI's reference: "Input audio transcription is not native to the model, since the model consumes audio directly"; the transcript a session can return comes from the separate transcription service and "should be treated as guidance of input audio content rather than precisely what the model heard" [FETCHED]. Google's pages do not say which model produces a Live session's transcript — not verified. Scoring a transcript therefore measures a transcription model, not what the speech-to-speech model understood — and that model would also have the menu in front of it. **This is a limit of the scoring method, not of recorded audio:** recordings can be sent to both models and their structured answers scored (9.1). Step 1 does not do that. | Directly: it measures this approach's first stage — but in batch, with unlimited time and tidy endings, so it flatters what a streaming pipeline would hear on a live call. |
| What the role-play and desk model say | Duration applies equally to all three. Cost is the simplest of the three: one per-minute price plus the language model and the line. | Duration applies. Cost can only be *structured*: these models bill by tokens, and each reply is charged again for the whole conversation so far, so a minute late in a call costs more than a minute early in it (12.3). | Duration applies. Cost is a sum of three published prices plus the product's own hosting and engineering. |

**What Step 1 cannot say about any of the three:** latency, turn-taking, barge-in and order integrity (E-4) — these need a live conversation with the ordering engine attached, which is Step 2 — and how reliably a model turns what it hears into the right function call with the right arguments. That last one can be measured on single recordings (section 3, kind 2; 9.1), but Step 1 as approved does not include it.

**Does Step 1 as proposed under-represent an approach? Yes — approach 2, and partly approach 1 — because of how it scores, not because of what it records.** "Recordings passed through speech services' own trial tools" and scored from the transcript is a transcription evaluation (section 3, kind 1). OpenAI Realtime and Gemini Live are not transcription services: what they understood shows in their answer, not in a transcript.

**Correction (2026-12-13).** The owner: "Reconsider the statement that OpenAI Realtime and Gemini Live cannot be evaluated using prerecorded audio." They can be. Both providers document sending recorded audio into a live session and getting back an answer that can be scored (9.1). The first draft of this plan listed that route as option C and then set it aside as needing "the very thing Step 2 builds". That was wrong: with turn detection switched off it is a short measuring script for single utterances, not a voice integration. What remains true is narrower. Step 1's transcript scoring does not evaluate these models; no provider tool was found that takes a file for them without code; and no test of single recordings, of any kind, evaluates a conversation.

Two reading errors are still to be avoided: a poor transcription result read as "voice does not work", and a good one read as a point in favour of the pipeline. Neither would be supported.

**Options for the owner** (a decision this plan needs):

| Option | What it is | Cost of it |
|---|---|---|
| **A. Core Step 1 only** (the simplest) | Run the listening test as proposed. Report it as evidence about recognition by transcript only. Approaches 1 and 2 are not measured until B, C or Step 2. | Nothing beyond the core. The result cannot compare the approaches. |
| **B. Add extension E1 — a listening check through the providers' own test screens, no code** | Each speech-to-speech and managed candidate is set up, in the provider's portal or playground, as a *listener*: it is given the menu-and-test list and one instruction — repeat back the items, quantities and options you heard, and do nothing else. The founder speaks the 16 script utterances live. What it repeats back is scored as L2. No cart, no prices, no order: it stays a listening test. Founder's voice only. | About 2 founder hours and $5–$15 (ESTIMATE, 10.3), with terms and a payment card accepted at up to three providers. Live speech is not repeatable, one speaker only, and the founder both speaks and scores. It is a first look, not a comparison; the repeatable form of the same check is C. Whether each test screen can be set up this way is not verified. |
| **C. Put the recorded files through the speech-to-speech models — the optional native-audio benchmark of 9.1** | The same recordings, every speaker and every condition, sent to each model with the menu and one instruction; its structured answer is scored. Repeatable, on identical audio for approaches 2 and 3, with approach 1 covered only by proxy. Single utterances only: it is native audio understanding (section 3, kind 2), not voice ordering. | **Outside Step 1, with its own authorisation.** A short throw-away measuring script, API accounts at the providers, and about $10–$18 of use, $15–$20 paid out (ESTIMATE, 9.1). Who may write the script is the owner's decision: in this project Claude does not write application code, Codex implements only from approved `Ready` tasks, and no requirement exists for it. |

**Recommendation:** A now — Step 1 stays exactly as approved. Keep C open, which costs nothing now beyond the consent wording and the file handling set out in 9.1. Decide on C when the Step 1 report is in, as a separate authorisation. B only if the owner wants a first look with no script at all and accepts that it is one voice, live and not repeatable; where a script is acceptable, C answers the same question better. (The first draft recommended against C on the ground that it needed the connection Step 2 builds. That reason was mistaken and is withdrawn.)

A related point: the trial tools take one file at a time. About 260 uploads by hand is the largest block of founder time in the plan (13.3). A small batch script would reduce it to minutes, and is the same kind of decision as C.

### 9.1 An optional future native-audio benchmark on the same recordings — an evaluation, not part of Step 1

The owner (2026-12-13): "Evaluate whether the same consented recordings could support an optional future native audio benchmark. Do not expand the approved experiment scope, collect recordings or incur expenditure without authorization." This subsection is that evaluation. **It adds nothing to Step 1 and authorises nothing. Running it would need its own approval, its own named services and its own spending authorisation.**

**What the providers' documentation establishes** (read 2026-12-13).

| Question | OpenAI Realtime (`gpt-realtime-2.1`) | Gemini Live (`gemini-4-live`) |
|---|---|---|
| Can a recorded file be sent in? | Yes — as one whole clip ("Use the `conversation.item.create` client event to create messages with `input_audio` content") or in chunks. The guide's own examples read audio files [FETCHED] | Yes — the capability page's own samples read `.pcm` and `.wav` files into a session [FETCHED] |
| What comes back? | Text only, or audio, as chosen ("`text` produces text only"). A function call arrives as an item with a `name` and its `arguments` in JSON [FETCHED] | Audio only ("The native audio models only support `AUDIO` response modality"), with an optional written transcript of the reply. Function calls arrive as tool calls, by name [FETCHED] |
| Turn detection | Can be switched off ("VAD can be disabled by setting `turn_detection` to `null`"); the script then marks the end of the utterance and asks for the reply [FETCHED] | Automatic detection "can be disabled"; the client then sends start and end markers [FETCHED] |
| Audio format accepted | PCM at 24 kHz, or G.711 μ-law and A-law — the telephone format itself (`audio/pcmu`) [FETCHED] | Raw 16-bit PCM: "natively 16kHz, but… will resample if needed so any sample rate can be sent" [FETCHED]. A μ-law file is decoded first; the narrow-band loss is already in it |
| The session's "transcript" of the caller | Made by a separate transcription service — "guidance… rather than precisely what the model heard" [FETCHED]. Scoring it is kind 1, applied to that other model | Which model produces it is not stated in the pages read — not verified |
| Without code? | No tool that accepts a file for the live model was found — not verified. The playground takes a microphone [SNIPPET] | Not verified |

**Non-live models that take audio.** Each provider also has ordinary, non-live models that accept an audio file and return text: OpenAI's audio models in Chat Completions (`gpt-audio-1.5` in the guide; WAV input; function calling is listed as supported on the page for the earlier `gpt-audio`, and the page for `gpt-audio-1.5` was not read) and Gemini's `generateContent` ("Gemini can analyze audio input and generate text responses"; WAV, MP3, μ-law and other formats; a reply in a fixed JSON shape is shown) [FETCHED]. They are simpler to drive — one request per file. But they are **different models from the live ones**, on different endpoints, and neither provider's pages say they behave alike. A result from them is a proxy for approach 2, to be labelled as one, not a measurement of the model that would take a call. Whether Google AI Studio's screen accepts an audio file for such a model without code is not verified.

**What differs between a file and a live call.**

| Aspect | Fed from a file | On a live call |
|---|---|---|
| End of speech | With detection off, the script says where the utterance ends: the model is handed a complete, tidy utterance. With detection on and the file sent at speaking pace, the model's own end-of-speech judgement is exercised — including on the two-second pause in H1 | The model decides in real time, with a caller who pauses and resumes |
| Pacing | A whole clip can be handed over at once (OpenAI). Whether audio may be streamed faster than real time is stated by neither provider — not verified | Always real time |
| Barge-in | Not exercised: nobody is listening to the reply | Central |
| Audio | The T files are genuine G.711 μ-law, but made by conversion — no packet loss, no handset or speakerphone effects | A carrier's actual path |
| Latency | A script can time request to first output. That is not the pause a caller hears: no end-of-speech wait, no line, no playback | Measured on the call — Step 2 |
| Context | One utterance in a fresh session | Many turns; earlier turns shape later ones |

**Would the Step 1 recordings and references be usable as they are? Yes, if four things are true at the moment of collection** — none of which changes Step 1:

1. *Consent covers it.* R-12's optional tick (section 11) states a date until which the recording is kept (VA-9) and that it may be re-tested with speech-to-text, audio-understanding and speech-to-speech AI models from providers named on the form, under rule 10.2(1). R-2 already requires every supplier to be named; one not on the form needs a fresh agreement. Without the tick, a volunteer's audio is deleted under VA-4 and only the founder's voice is left for a benchmark.
2. *The original files are kept,* not only converted copies: one file per utterance, as the phone recorded it, with about half a second of silence at each end (VA-8; 5.2).
3. *The telephone files stay 8 kHz μ-law* (5.5) — the form OpenAI's live model accepts directly, and Gemini's after decoding.
4. *The references stay as written* (5.6). "Intended order (final)" is already the structured answer a model would be asked to give.

**What it would add.** The one comparison Step 1 cannot make: identical audio — four speakers, in quiet, telephone and noise — through approach 2 directly and through approach 3, read against the same yardstick. The approach 3 arm is a comparison arm, not native audio understanding: its Step 1 transcripts are passed to a language model holding the same menu, and that model's structured answer is scored. Approach 1 is covered only by proxy, through the STT engines it rents: no way to play a file into a managed assistant was found (not verified). And because the answer is structured, "the option landed on the right line" becomes scoreable, which a transcript cannot show (section 4, topic 4).

**Its limits.** Single utterances: no turn-taking, repair, read-back, barge-in or live line, so it supports no statement about voice ordering (section 3, kind 3). The same small sample: the ranges of section 8 apply unchanged, and arms less than about 8 points apart cannot be ranked. These models can answer differently on different runs, so each file would be run three times and the agreement between runs reported. One prompt, written once, is the one round of adjustment. A wrong function call may be a mis-hearing or a failure to follow the instruction, and the benchmark cannot tell which. OpenAI's text-only reply is not the mode used on a call.

**What it would need.**

- *A throw-away measuring script* — read a file, open a session, send the audio, record the answer, repeat. It is not product code and would not be kept in the product. Who may write it is the owner's decision: (a) Codex, from a small `Ready` task under a one-paragraph requirement; (b) the founder, as a learning exercise (O-2); (c) Claude, if the owner explicitly asks for it in a session, declared as outside the normal split. RECOMMENDATION: (a) or (b), decided only if the benchmark itself is.
- *Accounts and API access* at OpenAI and Google on paid, no-training terms (10.1), each authorised by name.
- *Cost — ESTIMATE,* from the prices in 10.1 and the counting rules in 12.3. On `gpt-realtime-2.1` with a text reply, one utterance is 12 s of audio = 120 tokens × $32 per million = $0.004; instructions and menu, 2,500 text tokens × $4 = $0.010 ($0.001 if billed at the cached text rate, which the pricing page gives as $0.40 per million [FETCHED]); a reply of about 100 tokens × $24 = $0.002 — so $0.007 to $0.016. × 136 files = $1.00 to $2.20 a pass; three passes, $3 to $7. On `gemini-4-live`: 300 audio tokens × $3 + 2,500 text tokens × $0.75 + about 5 s of spoken reply, 125 tokens × $12 = $0.004 an utterance; × 136 × 3 = about $2. The three passes together: $5 to $9. Allowing as much again for trial runs: **about $10 to $18 used** — up to about $14 at OpenAI and $4 at Google. Credit is bought $5 at a time (10.1), so **$15 to $20 would be paid out**: two or three purchases at OpenAI and one at Google.
- *Founder hours — ESTIMATE, judgement:* about 4 to 5 for authorising, running, reviewing mismatches and reading the report, because a structured answer can be compared with the reference mechanically; 6 to 10 more if the founder writes the script.

**How it would be scored.** Each item mention against 5.6: **A** — the answer names the right dish; **X** — a different entry; **M** — missing. Class B does not arise, because there is no garbled text to interpret, so strict and lenient are one figure. Then quantities, options (now including whether each is on the right line), the final state after each self-correction, false menu matches on the off-menu names, added items, and whole-utterance accuracy. No L1. K1 to K8 would carry over in form, read against the structured answer, with their numbers proposed afresh in that benchmark's own short plan — a model holding the menu should arguably face a higher bar than a bare transcript. K9 (WER) does not apply. K10 and K11 are unaffected, though the bill would be the project's first MEASURED token cost — for single turns, not for a call.

**Recommendation.** Keep the option open: the cheap part is the consent wording and keeping the original files, and both have to be right when the recordings are made. Do not run it as part of Step 1. Decide when the Step 1 report is in — sooner if K1 to K6 show an obstacle, because this is then the cheapest way to learn whether a native-audio model avoids it; otherwise when a Step 2 plan is drawn up, where it would help choose which approach to trial. Either way it waits for the owner's separate authorisation.

## 10. Candidates, prices, data handling and expected expenditure

The owner: "Present named providers, current pricing, data-handling terms and expected expenditure before using paid services." This is the table to authorise from, service by service. **I signed up for nothing and called no service.** All pages were read on 2026-12-13.

### 10.1 Candidates

| Candidate | Represents | What Step 1 would use | Published price | Free allowance or trial; card or terms needed | Data handling that matters for voice recordings |
|---|---|---|---|---|---|
| **Open-source Whisper, run on the founder's own computer** — a baseline, not a supplier | The STT stage of approach 3; roughly the "Telnyx (Whisper)" option of approach 1 (which Whisper version Telnyx hosts is not verified) | A free, installed program run from one command per folder of files. No account. | Free; MIT licence [FETCHED] | No account, no card, no terms of service | **No audio leaves the computer** (inferred from the installation instructions; the page does not say it in those words). No vocabulary-hint feature of the kind hosted services offer was checked. |
| **Deepgram** — a dedicated STT service; also an STT engine Telnyx hosts | The STT stage of approaches 3 and 1 | Nova-3, pre-recorded files, with and without "keyterm" hints. A web playground with file upload exists [SNIPPET]; whether it exposes keyterms or the opt-out below is **not verified**. | $0.0043 a minute pre-recorded; streaming $0.0048 (a promotional price; "was $0.0077"); keyterm hints +$0.0013 a minute [FETCHED] | $200 credit that does not expire; "No credit card is required to start" [FETCHED]. Opening an account accepts its terms. | **Requests join the "Model Improvement Program" by default: audio and transcripts are "retained to improve our models"** [FETCHED]. Adding `mip_opt_out=true` to a request means audio is "retained only for the duration needed to process the request"; whether opting out changes the price is not verified. Usage logs kept 90 days. The default address has "no data residency guarantee"; a US address exists [FETCHED]. |
| **OpenAI** | The STT stage (`gpt-transcribe`); approach 2 (`gpt-realtime-2.1` — in Step 1 only through extension E1) | Files: `gpt-transcribe`, with its `keywords` hint [FETCHED]. **No no-code tool for uploading a file to it was found — not verified**; without one it needs a command or script (the batch-script point at the end of section 9). E1: the playground's microphone test, said to be limited to 120 seconds a session [SNIPPET]. Recorded files can also be sent to the live model through its API — by script, and outside Step 1 (9.1). | `gpt-transcribe` $0.0045 a minute. `gpt-realtime-2.1`, per million tokens: audio in $32.00, cached audio in $0.40, audio out $64.00; text in $4.00, out $24.00. `gpt-realtime-2.1-mini`: audio $10.00 / $0.30 / $20.00 [FETCHED] | Prepaid billing; minimum purchase $5; purchased credit expires after one year [SNIPPET]. A payment card and the API terms. Whether new accounts receive free credit is not verified. | "Data sent to the OpenAI API is not used to train or improve OpenAI models" unless opted in. File transcription: no abuse-monitoring retention listed. Realtime sessions: abuse-monitoring logs "up to 30 days". Zero retention needs OpenAI's prior approval [FETCHED]. Where data is processed: not verified. Older transcription models (`whisper-1`, `gpt-4o-transcribe`) are deprecated, with shutdown on 2027-02-26 [FETCHED] — not candidates. |
| **Google (Gemini API, through Google AI Studio)** | The STT stage (`gemini-transcribe-1`); approach 2 (Gemini Live, `gemini-4-live` — in Step 1 only through extension E1) | Files: an audio file uploaded in the AI Studio screen; which models that screen offers for an uploaded file is **not verified**. E1: AI Studio's live voice screen. Recorded files can also be sent to the live model through its API — by script, and outside Step 1 (9.1). | `gemini-transcribe-1`: audio in $0.0019 a minute, text out $0.0013 a minute. `gemini-4-live`: audio in $3.00 per million tokens "or $0.005/min", audio out $12.00 "or $0.018/min", text in $0.75 [FETCHED] | A free tier exists for all of these. The paid tier means "linking a billing account and prepaying… a minimum of $5" [FETCHED]. Google's terms either way. | **Free tier: content is used to improve Google's products, "human reviewers may read, annotate, and process your API input and output", and "Do not submit sensitive, confidential, or personal information to the Unpaid Services".** Paid tier: prompts and responses are not used to improve products; AI Studio prompts are treated under the paid terms once one project has billing enabled; logs are kept 55 days for abuse monitoring; data "may be stored transiently or cached in any country"; users must be 18 or over (terms effective 2026-03-23) [FETCHED]. |
| **Telnyx** | Approach 1; also a telephone-line supplier for Step 2 | E1 only: a Voice AI assistant created in the portal without code — a phone number "is not needed for testing your assistant" [FETCHED]; an in-browser test is described [SNIPPET]. **No no-code tool for transcribing an uploaded file was found**, so Telnyx is not in the core listening test. | Voice engine "$0.05 per minute", including the agent runtime and Telnyx-hosted STT and TTS; the language model is billed on top ("typically ~$0.006/min" on Telnyx's own; "Anthropic & OpenAI models rates" otherwise); the line "starting at $0.0032/min"; a US number $1.00 a month. Telnyx's own worked example: "near $0.06 per minute" [FETCHED] | "Pretrial" account: $25 of AI credit, no card, but it "cannot create AI Assistants". "Trial" account: $5 testing credit, reached after an identity check (LinkedIn or GitHub [SNIPPET]). Paid: card on file [FETCHED]. | **For Voice AI assistants "call recordings are enabled by default", and the conversation-retention setting "is enabled by default"** — both can be switched off [FETCHED]. Data addendum v3.0, §3.1: no training on customer content except with "prior opt-in in writing" or on de-identified data; third-party model providers are governed by their own terms (§4.8); "primary processing facilities are in the United States" (§5.5) [FETCHED]. A deletion procedure was not found — not verified. |

Others exist and were deliberately not researched, to keep the list short. For a first look, Deepgram stands for dedicated STT services and Telnyx for managed platforms.

**Sources.** OpenAI: developers.openai.com/api/docs/pricing; /api/docs/guides/your-data; /api/docs/guides/transcription; /api/docs/guides/realtime-costs; help.openai.com/en/articles/8264644 [SNIPPET]; developers.openai.com/resources/playground/live [SNIPPET]; and, for 9.1, /api/docs/guides/realtime-conversations; /api/reference/resources/realtime/server-events; /api/docs/guides/realtime-vad; /api/docs/guides/audio-chat-completions; /api/docs/models/gpt-audio. Google: aistudio.google.com/docs/pricing; /docs/terms; /docs/billing; /docs/usage-policies; /docs/live-api/best-practices; and, for 9.1, /docs/live-api; /docs/live-api/capabilities; /docs/live-api/tools; /docs/audio. Telnyx: telnyx.com/pricing/voice-ai-agents; telnyx.com/pricing/speech-to-text; developers.telnyx.com/docs/account-setup/levels-and-capabilities/trial and /pretrial; developers.telnyx.com/docs/inference/data-residency; telnyx.com/legal/data-processing-addendum; developers.telnyx.com/docs/inference/ai-assistants/no-code-voice-assistant; support.telnyx.com/en/articles/14327893 [SNIPPET]. Deepgram: deepgram.com/pricing; developers.deepgram.com/trust-security/your-data; developers.deepgram.com/docs/the-deepgram-model-improvement-partnership-program; playground.deepgram.com [SNIPPET]. Whisper: github.com/openai/whisper. Audacity: manual.audacityteam.org/man/export_formats_supported_by_audacity.html [SNIPPET].

### 10.2 What follows for the recordings (RECOMMENDATION)

1. **A volunteer's voice goes only to a service where "not used for training" is confirmed in the settings actually used.** On today's terms that excludes Google's free tier and Deepgram's default setting.
2. The run with no outside party at all — local Whisper — comes first. It proves the method and needs no authorisation of a supplier.
3. The first thing done with any authorised account is a **tool check**: does the trial tool accept a file, can the vocabulary hints be set, and can the training opt-out be set? A "no" turns that service into a script question (the batch-script point at the end of section 9) and it is set aside.

### 10.3 Expected Step 1 expenditure — ESTIMATE

| Item | Arithmetic | ESTIMATE |
|---|---|---|
| Audio to process | 136 files × about 12 seconds | about 27 minutes per configuration |
| Hosted STT usage, upper bound | 4 configurations × 27 minutes × $0.017 (the highest per-minute STT price on any page read) | under $2 |
| Hosted STT usage, at the candidates' prices | 2 Deepgram configurations × 27 × ($0.0043 + $0.0013) = $0.30, inside the free credit; Google 27 × ($0.0019 + $0.0013) = $0.09; OpenAI 27 × $0.0045 = $0.12 | under $1 |
| Minimum prepayments | Google $5; OpenAI $5 — each only if that service is authorised. Most of it stays as unused credit | $0 to $10 paid out |
| Local Whisper; audio editor; phone recordings; role-play | Free software and the founder's own phones | $0 |
| **Core Step 1 (section 9, option A)** | | **$0 to $10 paid out; under $2 used** |
| Extension E1, if chosen | About 30 minutes of live audio per candidate: OpenAI 30 × ($0.05 to $0.21) = $1.50–$6.30; Gemini Live 30 × $0.04 = $1.20; Telnyx 30 × $0.06 = $1.80, inside its $5 trial credit (per-minute figures from 12.3) | $3 to $9 used; at most one further $5 top-up |
| **Step 1 with E1** | | **$5 to $15 paid out** |

The proposal's figure for Step 1 was "under $15"; with E1 and both prepayments the estimate reaches that. The $120 cap in the proposal covers the whole experiment and is likewise not an authorisation.

## 11. Recording, consent and data handling — a gate before execution

The owner: "Resolve applicable recording, consent and data-handling questions before collecting volunteer recordings or transmitting audio to external providers", and "Bring forward any recording-related questions that affect the voice feasibility experiment." **I am not a lawyer and nothing here is legal advice.** The questions follow, each with my reading of whether a simple practice can settle it or whether it belongs with the legal consultation (Q-003, in the scope of Q-007's consultation, due by 2027-02-28).

| # | Question | Looks like | Proposed practice, and the most conservative option |
|---|---|---|---|
| R-1 | Does each volunteer agree to be recorded, knowing what for? | A practice | A short written agreement before any recording (contents below). **Most conservative:** no volunteers until the consultation; the founder's voice only. |
| R-2 | Does each volunteer agree to the recording being processed by a named outside supplier, on that supplier's terms? | A practice, plus the owner's authorisation of the service | The agreement names each supplier and says in plain words what it keeps and for how long. Rule 10.2(1) applies. **Most conservative:** volunteers' audio goes only through local Whisper, and nothing of theirs leaves the founder's computer. |
| R-3 | May a phone call be recorded for the test? | **Consultation**, if any volunteer is ever recorded on a call. Recording a call without every party's agreement is unlawful in a number of states, California among those usually listed (notes §7c, [SNIPPET]) | **Designed out:** volunteers record a voice memo, not a call (5.5). The one real-call check is the founder calling the founder's own second phone. Nobody else is on any recorded call. |
| R-4 | Could a recording capture someone who has not agreed — a family member, a television, a restaurant's customers? | A practice | Quiet room; stop and re-record if anyone else is audible. The noise track is the founder's own, with no other person's intelligible speech. Nothing is recorded inside a real restaurant. |
| R-5 | Where are recordings stored, for how long, and how are they deleted? | A practice — for the owner to confirm, as with A-27 and A-60 in the requirements | Audio stays on the founder's own computer, never in the Git repository or a shared folder. Files carry speaker codes; the key to names is kept apart. Audio is deleted within 30 days of the Step 1 report (ASSUMPTION) unless the speaker has separately agreed to its being kept for a later re-test; transcripts and scores, which contain only scripted fictional orders, are kept. Deletion on request within 7 days — the figure NFR-022.4 uses. |
| R-6 | Can a copy held by a supplier be deleted? | A practice, limited by each supplier's terms | Use only settings where the supplier does not keep the audio beyond processing or a stated abuse-monitoring period (10.1), and tell volunteers that period. A copy inside a supplier's log cannot be recalled early, and the agreement says so. |
| R-7 | Is any participant outside California, or outside the United States, when recorded? | **Consultation** if yes; a practice if no | Step 1 participants are adults who are in California when they record (ASSUMPTION — the owner confirms where the founder and each volunteer are). Anyone elsewhere waits for the consultation: other states and countries have their own rules on recording and on voice data. |
| R-8 | Does any law treat a voice recording sent to a speech service as biometric data needing a particular form of consent? | **Consultation** — I have not verified any statute | Until answered: R-7's practice, the written agreement, and no use of any recording to identify, imitate or train on a voice. |
| R-9 | Does anything in a supplier's terms bear on this? | The owner's authorisation, service by service | Found in 10.1: Google's free tier (use for improvement, human review, "do not submit… personal information"); Deepgram's default training programme; Telnyx's recording and retention switched on by default; minimum age 18. Each provider's terms also make the account holder responsible for the right to submit the audio — not verified provider by provider; the agreement in R-1 is what would meet it. |
| R-10 | In whose name is each account opened — the founder personally, or the company? | A business decision for the owner | It decides who is party to the supplier's terms, and it matters later for a restaurant's data. No recommendation. |
| R-11 | Is the role-play recorded? | Designed out | No. A stopwatch and a tally sheet. The volunteer is told nothing is recorded. |
| R-12 | May recordings be kept for a later re-test — Step 2, Stage B, or the optional native-audio benchmark of 9.1 — so the same voices can be compared across approaches? | A practice | A separate, optional tick on the agreement. It states the date until which the recording is kept (VA-9) and the kinds of service it may be re-tested with: speech-to-text, audio-understanding and speech-to-speech AI models, from providers named on the form, under rule 10.2(1). A provider not named needs a fresh agreement (R-2). The proposal's default stands: "deleted after scoring unless the speaker agrees otherwise". |

**What a volunteer agreement should say** (a practice to settle R-1, R-2, R-5, R-6 and R-12; the wording is the owner's, and may be put to the lawyer): what is recorded — the scripted and free-form fictional orders of section 5, with no real personal details spoken; why — to test how well speech services recognise spoken orders; who will hear it — the founder; which named services will process it, and in plain words what each keeps and for how long; that it is stored on the founder's computer under a code and not the volunteer's name; when it is deleted and how to ask for earlier deletion; that a supplier's own copy cannot be recalled early; that it will not be used to train, imitate or identify a voice, or for marketing, or be published; that taking part is voluntary, unpaid, and can be withdrawn; that the volunteer is 18 or over and in California when recording; and the optional tick for R-12, with its date, the kinds of service and the named providers it covers.

**Three ways through the gate** (the owner chooses):

1. **Founder's voice only, on the founder's own computer** — the most conservative first pass. No volunteer, no call with another person, nothing sent out. It can start on the owner's word alone.
2. **1, then the founder's voice through authorised services, then volunteers once the owner has settled R-1, R-2, R-5, R-6 and R-12 by the practices above and confirmed R-7.** R-3 and R-4 are designed out; R-8 stays open and is put to the consultation. This is the path that fits "alongside Stage A design" (RECOMMENDATION).
3. **Volunteers wait for the consultation** (by 2027-02-28). Step 1 then reports the founder's voice alone as an interim result — which says nothing about accents — and the accent question waits about two months.

## 12. Duration and cost estimates

### 12.1 Conversation duration

**Timed role-play.** Ten orders with two volunteers, by phone or back to back so that there are no visual cues, **not recorded**: three small (one or two items; RO-3, RO-1), four typical (three or four items with options), two large (RO-2's Family Dinner with its five choices; a six-item order), and one with a self-correction and an unavailable item (Medu Vada). The founder reads the assistant's part from a written script: the fixed disclosure greeting (BR-050), order-taking in which every required choice the caller leaves open is asked for (BR-003 — no option is ever chosen by default, so in speech each one costs a turn), a read-back of the whole order with its total (I-4), an explicit confirmation (BR-051), a name, the pickup estimate, and a close. A stopwatch records four phases — greeting, order-taking, read-back, confirmation and close — and the tally sheet records assistant turns, clarifying questions, and each time the caller talks over the read-back.

**From role-play to an estimate for an AI call.** A person reading aloud has no thinking pause and rarely mis-hears. So:

> estimated AI call length = timed role-play length + (assistant turns × pause per turn) + (expected mis-heard items × time to repair one)

with the pause per turn at 1 to 2 seconds (ASSUMPTION — the proposal's provisional feasibility bar is "2 seconds or less"), the share of mis-heard items taken from the listening test, and 8 seconds per repair (ASSUMPTION). The role-play figure is a timing of people, labelled **TIMED (role-play)**. The result of the formula is an **ESTIMATE**. Neither is a MEASURED call duration.

### 12.2 How cost is estimated

- **Cost per minute** = the published prices of the parts an approach needs for one minute of call, added up (12.3). ESTIMATE.
- **Cost per order call** = cost per minute × the estimated order-call length (12.1). ESTIMATE.
- **Cost per completed order** = (minutes of order calls + minutes of calls that produce no order) × cost per minute ÷ orders. Calls that are not orders still cost money, so this is always higher than the cost of one order call. On the assumed mix in notes §4c — 90 order calls of 3 minutes and 60 other calls of 1.5 minutes — that is 360 ÷ 90 = 4.0 paid minutes per completed order. The mix is an ASSUMPTION that only a restaurant's call data can replace.

### 12.3 Desk estimates from today's published prices — all ESTIMATE; MEASURED: none

Working assumptions, to be replaced by the role-play: a 3-minute order call; caller speaking 40% of it, assistant 40%, silence 20%; 12 assistant turns; about 2,500 text tokens of instructions and menu (all ASSUMPTION). Published prices as in 10.1.

| Approach | Arithmetic | Per minute | Per 3-minute order call | Per completed order (× 4.0) |
|---|---|---|---|---|
| 1. Managed (Telnyx) | $0.05 engine + about $0.006 language model + $0.0032 line — the provider's own example | about $0.06 | $0.18 | $0.24 |
| 2. Speech-to-speech, OpenAI `gpt-realtime-2.1` | Worked below | $0.05 to $0.21, plus the line | $0.14 to $0.62 | $0.19 to $0.82 |
| 2. The same, `gpt-realtime-2.1-mini` | The same working at $10.00 / $0.30 / $20.00 | $0.014 to $0.06, plus the line | $0.04 to $0.17 | $0.06 to $0.23 |
| 2. Speech-to-speech, Gemini Live `gemini-4-live` | Caller and assistant audio each 72 s × about 25 tokens a second = 1,800 tokens. Out: 1,800 × $12 per million = $0.022. New in: 1,800 × $3 = $0.005. Earlier conversation charged again each turn: 3,600 × 5.5 × $3 = $0.059. Text: 30,000 × $0.75 = $0.023. Whether a cheaper cached rate applies is not verified | about $0.04, plus the line | $0.11 | $0.15 |
| 3. Pipeline | STT streaming $0.0048–$0.0077 + hints $0.0013; TTS at $15 per million characters × about 360 characters = $0.005; language model $0.005–$0.02 (ASSUMPTION — no model is chosen; Telnyx's example shows $0.0064); line $0.0032–$0.0085 | $0.02 to $0.045, plus the product's own hosting | $0.06 to $0.14 | $0.08 to $0.18 |

**Worked example — why a speech-to-speech minute has no single price.** OpenAI counts "1 token per 100 ms" of caller audio and "1 token per 50ms" of assistant audio, and "the entire conversation is sent to the model for each Response", so "turns later in the session will be more expensive" [FETCHED]. For the 3-minute call: caller audio 72 s = 720 tokens × $32 per million = $0.023; assistant audio 72 s = 1,440 tokens × $64 = $0.092. Then the conversation so far is charged again on each of the 12 turns: on average half of the 2,160 audio tokens, 2,160 × 5.5 = 11,880 tokens — $0.005 if every one is billed at the cached rate ($0.40), $0.38 if none is ($32). The instructions and menu are charged again each turn too: 30,000 text tokens, $0.02 to $0.12. Total $0.14 to $0.62. The provider describes caching as best-effort, so the true figure lies somewhere in a four-fold range that only a real bill can narrow. Gemini Live bills the same way: "per turn for all tokens present in the session context window" [FETCHED].

**What the desk figures suggest, and do not.** Most of them sit below the brief's $0.10–$0.30 planning range (C-2). That is a reason to measure, not a finding: published per-minute prices leave out silence, minimum charges, retries, failed and abandoned calls, taxes and fees, and — for speech-to-speech — whatever caching actually does.

### 12.4 Reconciling the two bars already in the brief

G-4 and G-8 are different bars (notes §23), and both move with the length of an order call. Here *d* is the estimated order-call length in minutes, the price is $149, and the mix is notes §4c's 90 order calls and 60 other calls of 1.5 minutes a month — all assumptions.

| *d* | G-4: cost per order call ≤ $0.90 → at most, per minute | Monthly minutes (90 × *d* + 90) | G-8: usage ≤ 40% of $149 = $59.60 → at most, per minute |
|---|---|---|---|
| 3 | $0.30 | 360 | $0.166 |
| 4 | $0.225 | 450 | $0.132 |
| 5 | $0.18 | 540 | $0.110 |
| 6 | $0.15 | 630 | $0.095 |

G-8 is the stricter at every length, and it tightens as calls lengthen; at a $99 price it is $0.11 a minute at *d* = 3. This is why the role-play's duration matters as much as any price, and why K10 is judged against the G-8 column. Step 1 fills in *d* (TIMED, then ESTIMATE) and the per-minute estimates. The monthly minutes stay an assumption until a restaurant's call data exists (kit §3).

## 13. Execution checklist and effort

### 13.1 What can happen when

| Stage | What | Needs |
|---|---|---|
| **0. Preparation** — no spending, no recordings, no accounts | Recording sheets and goal cards from 5.2; the reference sheet (5.6); the accepted-spellings and vocabulary-hint lists; the scoring sheet (section 6, step 9); the role-play script and tally sheet; a draft volunteer agreement; the desk cost model of section 12 as a sheet with every input labelled | The owner's approval of this plan. Claude prepares all of it on request; the founder reviews. |
| **1. Founder only, nothing leaves the computer** | The founder records S1's 16 utterances; makes the T, TN and RC versions; runs local Whisper; scores; times how long scoring really takes. The role-play can also run here — it records nothing and uses no service. | The owner's go-ahead; gate option 1 (section 11). |
| **2. Founder's voice through an authorised service** | Tool check (10.2, step 3); S1's 40 files through each authorised configuration, hints off and on — the one adjustment round; pick the best and the runner-up. | The owner's authorisation of **each named service** with 10.1 in view, and the decision on R-10. |
| **3. Volunteers** | Agreements; S2–S4 record; T and TN versions; all 96 files through the best configuration and the 48 Q files through the runner-up; scoring; the blind reader. | The gate of section 11 resolved (option 2 or 3), and rule 10.2(1) met for every service used. |
| **4. Report** | Results, the desk model re-run with timed durations, the limitations table, a recommendation. | — |

### 13.2 Who does what

**The founder** runs the experiment: records, recruits, uploads, scores, times the role-play, and holds every account and every recording. **Claude** prepares the materials of stage 0; can act as the blind reader (section 6, step 5); tabulates the completed scoring sheet; works out the "consistent with" ranges; re-runs the desk model; and drafts the report for the owner's review. Claude opens no account, calls no service and handles no audio. **Codex** has no part in Step 1. A script — for batch uploads, or for the optional benchmark of 9.1, which is outside Step 1 — would be a separate decision by the owner.

### 13.3 Effort — ESTIMATE, the founder's hours; judgement, not measurement

| Work | Hours |
|---|---|
| Reading this plan; the gate and authorisation decisions | 1.5 |
| Volunteers: asking, agreements, arranging | 1.5 |
| Recording, four speakers, with the "as spoken" check | 2.0 |
| Making the T, TN and RC files | 1.0 |
| Pilot pass: 40 files × 3 configurations = 120 transcripts, run and scored | 3.0 |
| Volunteer pass: 96 + 48 = 144 transcripts at about 1.5 minutes each | 3.5 |
| Blind reader | 0.5 |
| Role-play, ten orders | 1.5 |
| Reviewing the desk model and the report with Claude | 1.0 |
| **Total** | **15.5** |

264 transcripts are scored, against about 180 in the proposal; the hours fit the proposal's box only because the preparation moves to Claude, and there is no slack. Extension E1 adds about 2 hours and would exceed it.

### 13.4 Time box and stop rule

As proposed: **16 founder hours within two weeks** of the owner's go-ahead, and **one round of adjustment** (the vocabulary hints). The pilot pass measures the real minutes per transcript; if the projection exceeds the box, work is cut in this order: (1) the runner-up configuration for volunteers, (2) the TN condition for volunteers, (3) the fourth speaker. When a limit is reached, the experiment stops and reports what it has. If volunteers wait for the consultation (gate option 3), the founder-only results are reported as an interim and the clock for stage 3 starts when the gate opens. Spending stops at whatever the owner authorises — this plan sets no amount.

### 13.5 How results are reported

As a results section added to this document — one document, not two — with the dataset version and the configurations used (service, model name as shown, date, hints on or off); every rate with its count; tables by speaker and by condition; the list of what each dish name was heard as; the role-play timings by phase, labelled TIMED; the desk model with every input labelled published price, TIMED, ESTIMATE or ASSUMPTION; the section 8 table restated beside the figures; each of K1 to K11 marked no obstacle, obstacle or in between; what was spent, MEASURED from the actual bills; and a recommendation on Step 2 for the owner to decide.

## 14. Assumptions, differences from the proposal, and decisions needed

**Assumptions** (for the main session to log in [open-questions.md](open-questions.md)):

- **VA-1** The founder and every volunteer are adults who are in California when recording (R-7).
- **VA-2** Three volunteers with the accents of 5.1 can be found; "per accent" in the proposal is read as "per speaker".
- **VA-3** The founder will install a free audio editor and, for local Whisper, free software, on the founder's own computer; installing them is not "building" anything.
- **VA-4** Audio is deleted within 30 days of the Step 1 report; deletion on request within 7 days (R-5).
- **VA-5** The call-shape figures of 12.3 and the pause and repair figures of 12.1 stand until the role-play and Step 2 replace them.
- **VA-6** The proposal's 16-hour box is unchanged; the larger scoring load is absorbed by Claude preparing the materials.
- **VA-7** Thresholds K2 to K6 and K11 are my judgement and have no source.
- **VA-8** The phones used record voice memos at 24,000 samples a second or more (not verified per handset), each utterance is saved as its own file, and the original files are kept beside the converted ones. Step 1 does not depend on this; the optional benchmark of 9.1 would.
- **VA-9** Under R-12's optional tick a recording is kept until a date the owner sets — proposed: the end of Stage B, and never more than 12 months from recording. Without the tick, VA-4 applies.

**Differences from the approved proposal** (brief §16), which this plan governs for Step 1:

- Conditions are made from the same recordings (5.5) instead of separate recordings split half, a quarter and a quarter.
- Volunteers are not recorded on a phone call.
- Criteria are restated for what Step 1 can measure. Spoken E-1, E-4 and the pause are carried to Step 2.
- Thresholds for telephone audio, noise, wrong-dish confusions, quantities, options and call length are added.
- About 264 results are scored, not about 180.
- Ten test dish names and three off-menu names are added as test vocabulary only.

**Tensions found:**

1. *Named candidates against the approved method.* "Consider Telnyx, OpenAI Realtime and Gemini Live among the candidates" (owner, 2026-12-13) against Step 1 as "listening and timing tests that need no part of the product", in which each recording "is passed through two or three speech services, using the services' own trial tools" (brief §16). Scoring a transcript made by a trial tool evaluates transcription; it does not evaluate a speech-to-speech model or a managed assistant. The recordings themselves *can* be put through OpenAI Realtime and Gemini Live — both providers document it — but only by script, and outside the approved Step 1 (9.1). The tension is therefore between the candidates named and the *method and tools* approved; it is not a limit of recorded audio, as the first draft's wording here suggested. Options and a recommendation are in section 9.
2. *The consent gate against the timetable.* "Resolve applicable recording, consent and data-handling questions before collecting volunteer recordings", with the consultation due by 2027-02-28, against "Run Step 1 alongside Stage A design where practical" and the proposal's two-week box. They fit only if the owner settles the volunteer questions by practice (gate option 2) or accepts a founder-only interim result (option 3).

**Decisions needed from the owner, in order:**

1. Approve this plan, or say what to change.
2. The gate: option 1, 2 or 3 (section 11) — with the practices for R-1, R-2, R-5, R-6 and R-12, and the answer to R-7.
3. Whether R-3 and R-8 are added to the Q-003/Q-007 question pack.
4. Which services to authorise, each by name, for the founder's voice and separately for volunteers' voices (10.1), and in whose name the accounts are opened (R-10).
5. Approach coverage (section 9): option A or B for Step 1; whether to keep option C — the optional native-audio benchmark of 9.1 — open, by adopting R-12's wording and VA-8 and VA-9 before any recording is made; and, separately, whether a throw-away batch-upload script is acceptable in Step 1. Running C is a later decision with its own authorisation, which includes who may write its script.
6. Whether the provisional criteria K1 to K11 stand as the basis for reading the results.

## Change log

| Date | Change | Approved |
|---|---|---|
| 2026-12-13 | Initial draft, prepared at the owner's direction of 2026-12-13 (D-19: option 3, Step 1 only). Chooses no architecture or supplier; authorises no spending, no account, no recording and no transmission of audio. | — |
| 2026-12-13 | A correction and one evaluation, at the owner's direction of 2026-12-13 ("Reconsider the statement that OpenAI Realtime and Gemini Live cannot be evaluated using prerecorded audio. Distinguish traditional transcription evaluation from native audio understanding and end-to-end voice ordering. Evaluate whether the same consented recordings could support an optional future native audio benchmark."). **Corrected:** sections 3, 8, 9, 10.1 and 14 now say that Step 1's transcript scoring does not evaluate speech-to-speech models, and that recorded audio can be sent to them, as both providers document; the first draft's reason for setting option C aside is withdrawn, and the recommendation on options A, B and C is changed accordingly. **Added:** three kinds of evaluation kept apart (section 3); the evaluation of an optional future native-audio benchmark (9.1), which is not part of Step 1 and needs its own authorisation; the sentence keeping Step 1 separate from ADR-0002 to ADR-0011 (section 1); R-12's wording extended; the note on keeping original files (5.2); VA-8 and VA-9. **Later the same day, after an independent check:** the kinds table no longer lists approach 3 under native audio understanding (the transcript-based arm is described in 9.1 as a comparison arm); the E1 row says the separate-transcription-model point is documented for OpenAI only; the 9.1 cost is made consistent at about $10–$18 used and $15–$20 paid out, with the cached text price sourced. **Unchanged:** the Step 1 dataset (VF-1), criteria K1 to K11, budget, effort and time box. Still a Draft; still authorises nothing. | — |
