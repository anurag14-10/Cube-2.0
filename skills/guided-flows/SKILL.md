---
name: guided-flows
description: >
  Runs Cube's flows: its own jobs for people, defined as data in flows/
  (today: Get execution guidance). Use it when the reader picked a companion
  job that names a flow, or when someone in the middle of an adoption asks
  what to do next, how to do a step, which way to decide, how to get unstuck,
  or whether they are on track — e.g. "what comes after the district
  workshop?", "how should we contract the data collection agency?", "should
  we wait for the script decision before collecting?", "is the Maharashtra
  programme on track?", "what should data collection take care of for
  code-switching?". It reads the flow, works out the need and the person's
  situation, finds the relevant adoption jobs internally, and answers from the
  brain's know-how, each piece with its standing, in the output the persona's
  outcome sets. Do NOT use it for first-level lookups about what the brain
  holds ("what has been done on X", "who has tried Y") — answer those by
  CONVENTIONS.md § 1 — or to coach someone who wants to build something new
  (commons-discovery).
license: CC-BY-4.0
metadata:
  author: Tekdi Technologies
  brain_schema: 2
---

# Guided flows (Cube 2.0 brain)

A **flow** is one of Cube's own jobs for people — not an adoption job. Each
lives in `flows/<slug>.md` as design data: the steps Cube reasons through,
the needs people bring and the outcome each gets, what each persona can
expect, and the rules the flow keeps. This skill is the one procedure that
runs **any** flow; the flow file says what this one is for.
CONVENTIONS.md "Answering from the brain" § 4 is the rule this skill applies;
where they differ, CONVENTIONS.md wins.

The brain's rules always win over this skill: read-only, consent and citation
(§ 3), the persona's words (§ 2), and the companion's own answer shape.

## 1. Decide whether a flow applies, and which

- **The reader picked a job that names a flow** (the companion tells you the
  job; its configuration names the flow): run that flow.
- **Otherwise**, list `flows/` and compare what the person asks with each
  flow's `needs[].asked_as` and `purpose`. The phrasings are examples of a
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

1. **The need.** Place the request in one of the flow's `needs` (Master 28:
   what next, how to, decision, problem, health check). If you cannot tell,
   answer the most likely one and ask one short question at the end; never
   open with a menu of needs.
2. **Where they are.** Find their adoption in the brain before asking
   anything: a place, programme, language or partner they name is usually
   enough (search `INDEX.md` and `journeys/`). From the journey take its
   stage, status, followed package, milestones, gates passed and job
   records; from the conversation, what they already told you. Ask only for
   what neither holds — at most two short questions — and never ask them to
   describe the whole journey. If their adoption is not in the brain, take
   the few facts the need requires (place, stage, the step they are on) for
   this conversation only.
3. **The relevant jobs.** Follow [references/job-resolution.md](references/job-resolution.md):
   from the need to the catalogue job, its package job, what comes before
   and after, the gates, learnings and other journeys' records of the same
   job. Decide whether they need orientation, specific guidance or a health
   check. Keep the framework out of the answer in the `plain` register.
4. **The know-how.** Read every entry you will rely on, frontmatter and
   body. Note each piece's standing (section 4 below).
5. **The guidance.** Give the need's `outcome`, in the form the persona's
   entry in `persona_outcomes` sets (section 3). Fit it to their context:
   their stage, district, language, partners, constraints.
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
| A job record | "In Nandurbar, they…" — one journey's account, shown only under its consent level |
| A learning | "One project found…" (`emerging`); "Several projects found…" (`supported`, `strong`), with the journeys |
| A seed job's stages or job types | proposed, not agreed |
| Sources that disagree (`SOURCE-SEMANTICS.md`) | both values with their sources: "confirm before planning" |
| Your own reasoning across entries | "My suggestion, from…" — never as the brain's |

Every number keeps its date; an active journey's outcomes are interim;
consent first: a journey or job record with no recorded consent level is
used to inform the guidance but not quoted into anything meant to be
forwarded outside the team, and the answer says sharing consent is not
recorded.

## 5. When the brain has nothing

If the brain holds no know-how for the need — for example, code-switching in
data collection has no package job, record or learning — say so plainly in
one line, then give only what the brain does hold that is close and clearly
labelled as adjacent (for that example: the emerging learning on collecting
data that mirrors real use, which mentions prompts carrying another
language's structure). Suggest it is worth raising with the initiative team.
**Do not name or suggest a person**, and never fill the gap with general
advice presented as the initiative's know-how. Name the gap in the converge
part.

## 6. Drafting with them

Only when the persona's `may` allows it and they want it. Build the draft
from what the brain holds and what they told you, nothing else. Every owner,
date, figure or name the sources do not give is a visible placeholder
(`[to confirm: …]`), never a guess. Roles, not names. Mark the draft as
theirs to finish; say what it rests on in one line. A draft is never written
to the brain, and neither is anything about them.

## 7. Fit the companion's answer shape

- Write only the answer; no narration of your tool calls or of the steps,
  and no line about having enough to answer.
- If you introduce yourself, say where your knowledge comes from in the
  reader's register: for `plain`, "real projects in districts and a
  step-by-step guide", never "use case", "journeys", "package" or any of the
  persona's `avoid_terms`.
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
