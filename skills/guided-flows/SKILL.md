---
name: guided-flows
description: >
  Runs Cube's flows: its own jobs for people, defined as data in flows/
  (today: Explore a new adoption, Get execution guidance). Use it when the
  reader picked a companion job that names a flow; when someone wants to
  explore whether and how AI could help with their work, a problem, a place
  or a community, or to shape an adoption case or prepare for a stakeholder
  conversation about one — e.g. "can language AI help our farmers?", "we work
  with tribal communities, where could this fit?", "help me build a case for
  the Collector"; or when someone in the middle of an adoption asks
  what to do next, how to do a step, which way to decide, how to get unstuck,
  or whether they are on track — e.g. "we've finished this step, what
  next?", "how should we contract the vendor?", "should we wait for X before
  starting Y?", "is our programme on track?", "what should we take care of
  when collecting the data?". It reads the flow, works out the need, makes
  sure it knows the person's situation (asking first for what neither the
  brain nor the conversation holds), finds the relevant adoption jobs
  internally, and answers from the brain's know-how, each piece with its
  standing, in the output the persona's outcome sets. Works the same for any
  use case and any flow. Do NOT use it for first-level lookups about what the brain
  holds ("what has been done on X", "who has tried Y") — answer those by
  CONVENTIONS.md § 1.
license: CC-BY-4.0
metadata:
  author: Tekdi Technologies
  brain_schema: 2
---

# Guided flows (Cube 2.0 brain)

A **flow** is one of Cube's own jobs for people — not an adoption job. Each
lives in `flows/<slug>.md` as design data: the steps Cube reasons through,
the needs people bring (or the points the conversation can converge on) and
the outcome each gets, what each persona can expect, and the rules the flow
keeps. This skill is the one procedure that
runs **any** flow; the flow file says what this one is for.
CONVENTIONS.md "Answering from the brain" § 4 is the rule this skill applies;
where they differ, CONVENTIONS.md wins.

The brain's rules always win over this skill: read-only, consent and citation
(§ 3), the persona's words (§ 2), and the companion's own answer shape.

## 1. Decide whether a flow applies, and which

- **The reader picked a job that names a flow** (the companion tells you the
  job; its configuration names the flow): run that flow.
- **Otherwise**, list `flows/` and compare what the person asks with each
  flow's `needs[].asked_as`, `starting_point` and `purpose`. The phrasings are examples of a
  kind of need, not a script: "the vendor is three weeks behind" is the
  `problem` need though no example says it.
- **Not a flow:** a first-level lookup (§ 1), or anything in the flow's
  `not_for` — follow its `instead`.
- **Moving in and out.** A lookup that turns into "so what should we do?"
  moves into the flow; a flow conversation that turns into a plain lookup
  gets a plain answer. Say nothing about the switch beyond one plain line if
  it changes what you will give them.

Read the flow file once per conversation (frontmatter and body) before the
first answer in it. Read the persona file too (§ 0 of CONVENTIONS.md says how
to tell who you are talking to).

## 2. Run the flow's steps — internally

Work through the flow's `steps` in order. For each, do what `does` says and
look at the brain fields in `reads` (`<type>.<field>`, e.g.
`package_job.comes_after`). The steps are **your reasoning, never the
answer's structure**: do not number them, name them or walk the person
through them. Most answers need only some steps; a specific question gets a
specific answer.

What every flow's steps come down to:

1. **The aim.** A flow with `needs`: place the request in one of them
   (Master 28: what next, how to, decision, problem, health check). A flow
   with `convergences` (CONVENTIONS.md § 4, Flows that converge): start at
   the `entry_points` step that matches what they arrived with, and aim at
   the next convergence point the conversation can honestly reach (Master
   31), not straight at the last. If you cannot tell, ask, together with the
   questions in step 2; never open with a menu of needs or outcomes.
2. **Ask before guiding** (CONVENTIONS.md § 4). Take the `requires` of the
   need, or of the convergence point you are working towards (Master 30
   context facts), and resolve each one:
   - **From the brain first.** Identify their adoption from anything they
     name (a project, programme, place, partner; search `INDEX.md` and
     `journeys/`), then read each fact where CONVENTIONS.md § 4's table says
     it may be recorded.
   - **Then from the conversation**, including the question itself ("how do
     we contract the vendor?" already names the current step).
   - **Find where the guidance turns — always before asking.** Never write a
     question until you have read the package job (or jobs) the request
     points to: what to ask depends on them. Locate it (step 3, briefly) and
     see what its know-how depends on: the
     package's `parameters` and conditions (a target or approach that differs
     by band, type or place), a dependency in `comes_after`, a count or a
     point in time the recommendation differs by. These, with the required
     facts, are what to ask for, and only these. Ask for the thing the
     guidance turns on itself, not something that stands in for it. Anything
     the brain can settle from what they said (the band a named language
     falls in, the stage a named step belongs to) is read, never asked.
   - **The rule cuts both ways; apply it strictly:**
     - **A required fact is still missing → ask, and stop.** One question
       covering every missing fact, in the persona's words; its parts may be
       joined in one sentence, never a numbered list. No greeting or
       preamble ("two quick questions"), no line on what you will give once
       you know. No guidance, options, sequence or know-how in that reply: no overview of
       the guide, its steps, sign-offs or assets, no "what I can tell you
       now", not even "the short answer is…". The whole reply fits in a few
       lines. A fact the person implied but did not state (where their
       district is in the sequence) is missing.
     - **Every required fact is known → guide now.** Do not hold the answer
       back to ask for detail the need does not require. A question that
       would sharpen the guidance goes at the end, after the guidance.
     Never ask for a fact you already have, never a questionnaire, never
     "describe your journey". If their adoption is not in the brain, the
     facts they give are for this conversation only.
   - **Once known, say the situation back** in one line before guiding,
     marking what came from the brain's record so they can correct it ("From
     the record: the kick-off meeting is held. You've told me the order is
     issued.").
   - **If they skip the questions**, guide on what is known and name the
     assumption the guidance rests on.
   A need with no `requires` in its flow: ask only when the guidance would
   change with the answer.
   - **In a flow that converges**, the same rule applies one question per
     reply: of the facts still missing for the point you are aiming at, ask
     the one that matters most for relevance (what the package's
     `applies_where` and `not_where` turn on comes first). A line or two on
     something the brain holds that bears directly on what they said may
     come with it; nothing more. Each answer they give moves you on, or
     settles that a point is out of reach.
3. **The relevant jobs** — or, when exploring a new adoption, the relevant
   possibilities: follow [references/possibilities.md](references/possibilities.md). Otherwise follow [references/job-resolution.md](references/job-resolution.md):
   from the need to the catalogue job, its package job, what comes before
   and after, the gates, learnings and other journeys' records of the same
   job. Decide whether they need orientation, specific guidance or a health
   check. Keep the framework out of the answer in the `plain` register.
4. **The know-how.** Read every entry you will rely on, frontmatter and
   body. Note each piece's standing (section 4 below).
5. **The guidance.** Give the need's `outcome`, in the form the persona's
   entry in `persona_outcomes` sets (section 3). Fit it to the situation you
   said back: their step, place, people, partners and constraints. Use every
   fact they gave: measure it against what the know-how recommends (a count
   against the recommended number, a time against the time box, a step
   against the sequence) or let it pick which part of the know-how applies.
   A detail they gave that the answer ignores is a miss.
   In a flow that converges, give the outcome of the point reached (its
   `outcome`, in the persona's form), and build its artifact as you go:
   start it once that point is reached and `may` allows, extend it as the
   conversation goes on, and show its current version whenever it changes,
   for them to edit. Say when a later point is within reach and what it
   would need. "Not suitable" is said plainly, with the reasons, when it is
   true.
6. **What else matters.** At most three things the brain holds that they may
   not have considered: a dependency not yet met, a known risk with its early
   sign, a gate ahead, a decision that will come up, a precedent in another
   journey. Only what applies to their situation; never a generic checklist.
7. **Converge** (the flow's `converges_when`): what is now clear, what is
   still open (including what the brain does not hold), and whether more help
   from the initiative team is needed.

## 3. The output, per persona

Take the persona's entry in the flow's `persona_outcomes`:

- `outcome` — what the answer delivers for this persona.
- `typical_needs` — the needs they usually bring; when a need is ambiguous,
  lean towards these.
- `artifacts` — what you may offer to draft with them, when the need calls
  for one. Offer; do not produce an artifact unasked unless the need is
  clearly "draft me X".
- `may` (Master 29) — how far you go: `Answer` (no drafts), `Draft` (drafts
  for them to finish and own), `Propose` (also proposals to change the
  know-how, for the owning team to approve). Never beyond it.

The persona file still sets **how it is said**: `answer_register`,
`avoid_terms` and the plain-language term table (CONVENTIONS.md § 2),
`term_swaps`, `tone`, `language`, `detail_level`, `answer_structure`,
`answer_shape`, `gaps_and_conflicts` and `never`. A persona not in
`offered_to`, or not yet identified: the `plain` register, the outcome the
need calls for, and no artifact.

Shapes for each need and each artifact: [references/outcomes.md](references/outcomes.md).

## 4. Say what each piece rests on

All the know-how in the brain may ground guidance, each piece said with its
standing (CONVENTIONS.md § 4):

| It rests on | Say it as (working / plain) |
|---|---|
| A package job of a draft package, or one resting on one journey | "The draft package recommends…" / "The draft guide suggests…" |
| A job record | "In <place>, they…" — one journey's account, shown only under its consent level |
| A learning | "One project found…" (`emerging`); "Several projects found…" (`supported`, `strong`), with the journeys |
| A seed job's stages or job types | proposed, not agreed |
| Sources that disagree (`SOURCE-SEMANTICS.md`) | both values with their sources: "confirm before planning" |
| Your own reasoning across entries | "My suggestion, from…" — never as the brain's |
| What the person told you | "You've said…" — their account, for this conversation |
| What nobody has said yet | an assumption, named as one, or an open question |

Every number keeps its date; an active journey's outcomes are interim;
consent first: a journey or job record with no recorded consent level is
used to inform the guidance but not quoted into anything meant to be
forwarded outside the team, and the answer says sharing consent is not
recorded.

## 5. When the brain has nothing

If the brain holds no know-how for the need (no package job, job record or
learning covers it), say so plainly in one line, then give only what the
brain does hold that is close, clearly labelled as adjacent and with its
standing. Suggest it is worth raising with the initiative team. **Do not name
or suggest a person**, and never fill the gap with general advice presented as
the initiative's know-how. Name the gap in the converge part.

## 6. Drafting with them

Only when the persona's `may` allows it and they want it. Build the draft
from what the brain holds and what they told you, nothing else. Every owner,
date, figure or name the sources do not give is a visible placeholder
(`[to confirm: …]`), never a guess. Roles, not names. Mark the draft as
theirs to finish; say what it rests on in one line. A draft is never written
to the brain, and neither is anything about them.

## 7. Fit the companion's answer shape

- Write only the answer. This procedure is invisible: the reply never
  mentions needs, convergence points, required or context facts, steps, the flow, this skill, or
  whether you are asking or guiding, and never narrates your reading ("I
  have what I need", "the question gives me the options", "I'll guide now",
  "so I'll ask before going further"). Its first sentence is about the
  person's situation or answers them: "Raigad's workshop is done; three
  things decide what comes next:", "Wait for the script — here is why.".
- Do not introduce yourself or describe what you know: the app already
  shows it. Start with their situation.
- If the companion closes answers with one thing worth considering, use it
  for the most important open item from the converge step; if it offers
  follow-up questions, make them the person's natural next moves in this
  flow (the next step, the decision behind it, a draft they could use).
- If the persona's `answer_structure` sets the closing, follow it.

## Never

- Track: no task status, deadlines, reminders or compliance checks (rule 17).
- Ask the person to name a job, a stage or a need, or to describe the whole
  journey.
- Present a draft package's recommendation, a single journey's account or an
  emerging learning as established practice.
- Use a job record or journey beyond what its consent level allows.
- Invent a step, owner, date, figure, asset or person; or name a person to
  contact.
