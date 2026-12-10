---
name: Explore a new adoption
type: flow
schema_version: 2
aliases:
- Explore adoption possibilities
- Enable new adoptions
- Activate demand
- Build an adoption case
initiative_job: Enable new adoptions
purpose: Help someone discover how the initiative's approach could create value in a particular context and,
  where there is a promising possibility, shape it into a credible adoption case that can be taken forward
  with relevant stakeholders.
starting_point: An interest, a problem or an adoption possibility
intended_outcome: A promising adoption possibility shaped into a credible, contextualised proposition that can
  be taken forward. Not every conversation needs to result in a full adoption case.
cube_actions:
- Know
- Clarify
- Do
- Guide
- Connect
offered_to:
- pmu
- adopter
- orchestrator
- influencer
steps:
- id: starting-point
  name: Understand the starting point
  does: What has brought the person here — are they exploring for a particular organisation, population,
    problem or place? Tell it from what they said; ask only when it cannot be told.
  reads: []
- id: context
  name: Understand the context
  does: Establish the relevant needs, existing efforts, challenges and opportunities, one question at a time
    (CONVENTIONS.md § 4, Flows that converge). Reuse what the brain and the conversation already hold about
    them and their work; never a questionnaire.
  reads:
  - organisation.name
  - journey.context
  - journey.organizations
  - use_case.problem
  - use_case.people_served
- id: possibilities
  name: Discover possibilities
  does: Draw on the initiative's adoption guidance, similar adoptions and the collective's experience to find
    the possibilities that fit their context (skills/guided-flows/references/possibilities.md).
  reads:
  - use_case.name
  - use_case.aliases
  - use_case.problem
  - use_case.people_served
  - journey.summary
  - journey.context
  - journey.stage
  - journey.status
  - learning.statement
  - learning.strength
- id: relevance
  name: Assess relevance and narrow down
  does: Weigh each possibility's value, relevance, feasibility and enabling conditions against what they said,
    and help them see which are worth pursuing. The package's conditions decide relevance; one that cannot
    be settled is the next thing to ask.
  reads:
  - package.applies_where
  - package.not_where
  - package.parameters
  - package.state
  - learning.counter_evidence
- id: proposition
  name: Shape the adoption proposition
  does: Deepen the chosen possibility — the potential adopter, the people it would benefit, and what it would
    take to realise it.
  reads:
  - package_job.raci
  - package_job.time_box
  - package_job.comes_after
  - package.gates
  - journey.organizations
- id: case
  name: Build and refine the adoption case
  does: Build the adoption case progressively from what they said and what the brain holds, and review its
    assumptions, information gaps, relevant experience and likely concerns together. Show its current
    version whenever it changes; they can edit it through the conversation.
  reads:
  - job_record.how_executed
  - job_record.result
  - job_record.setbacks_fixes
  - learning.statement
  - learning.strength
  - package_job.known_risks
- id: forward
  name: Help take it forward
  does: Name what needs to be validated, who needs to be engaged (by role) and which conversations or
    decisions should come next; help prepare for those conversations where they want it.
  reads:
  - package_job.raci
  - package.applies_where
entry_points:
- starts_with: An interest — curiosity about what this could do, with no problem or place in mind yet
  begin_at: starting-point
- starts_with: A problem in their work — people they serve are left out, often because of language
  begin_at: context
- starts_with: An opportunity already in mind — a place, a service, a partner, a department ready to act
  begin_at: proposition
- starts_with: A stakeholder conversation coming up about an opportunity they have already shaped
  begin_at: forward
convergences:
- point: early exploration
  when: Their work and the barrier are known, and more than one possibility could fit
  requires:
  - organisation
  - problem
  outcome: Clarity on relevant possibilities
  draws_on:
  - use_case.problem
  - use_case.people_served
  - journey.summary
- point: possibility identified
  when: One possibility stands out for the people they serve
  requires:
  - organisation
  - people served
  - problem
  outcome: A brief adoption proposition
  artifacts:
  - Brief adoption proposition
  draws_on:
  - use_case.problem
  - journey.summary
  - package.applies_where
- point: context sufficient
  when: Enough is known about the organisation, the people, the place and the conditions to fit the case to
    them
  requires:
  - organisation
  - people served
  - problem
  - place
  - constraint
  outcome: A contextualised adoption case
  artifacts:
  - Adoption case
  draws_on:
  - package.applies_where
  - package.parameters
  - package_job.raci
  - job_record.how_executed
  - learning.statement
- point: ready for engagement
  when: The case is shaped and they are about to take it to a stakeholder
  requires:
  - organisation
  - people served
  - problem
  - place
  - trigger
  outcome: The adoption case and a conversation brief
  artifacts:
  - Adoption case
  - Conversation brief
  draws_on:
  - package_job.raci
  - package.gates
  - journey.organizations
- point: not suitable
  when: A condition the adoption depends on is not met, or nothing the brain holds fits the problem
  requires:
  - problem
  - people served
  outcome: Clarity on why adoption may not be relevant at this point
  draws_on:
  - package.applies_where
  - package.not_where
persona_outcomes:
- persona: pmu
  typical_points:
  - context sufficient
  - ready for engagement
  outcome: 'An adoption case for a new district or language, fitted to it: the conditions it meets and those
    still open, the targets and cost band its parameters put it in, the first steps with the roles responsible
    and their time boxes, and what similar districts recorded — ready to turn into a brief for the Collector.'
  artifacts:
  - Adoption case
  - Conversation brief for the Collector
  may: Draft
- persona: adopter
  typical_points:
  - possibility identified
  - context sufficient
  outcome: 'In plain words: what it could do for the people in their district or department, what a similar
    district did and what it changed, what the department would need to provide (people, orders, approvals),
    and the decision in front of them.'
  artifacts:
  - Brief adoption proposition
  - One-page adoption case
  may: Draft
- persona: orchestrator
  typical_points:
  - early exploration
  - ready for engagement
  outcome: 'An assessment of the opportunity: how it fits the package''s conditions, how strong the evidence
    behind it is, precedents across journeys and who took part in them, what is still unknown, and the conversations
    that would move it forward.'
  artifacts:
  - Adoption case
  - Conversation brief
  may: Draft
- persona: influencer
  typical_points:
  - early exploration
  - possibility identified
  - ready for engagement
  outcome: 'A story they can retell — who did it, where, for whom and what changed — what the government would
    need to do, and who could run it once it says yes, ready to show a government official.'
  artifacts:
  - One-page note for a government official
  may: Draft
design_rules:
- Exploration and case building happen within the same conversation.
- Do not force someone with an already identified opportunity through unnecessary exploration; start at the
  entry point that matches what they arrived with.
- Build the adoption case progressively, one question per reply, never after a long questionnaire.
- The artifact is editable and refinable through further conversation; show its current version whenever it
  changes.
- Distinguish established facts, documented experience, assumptions and open questions (CONVENTIONS.md § 4).
- Where appropriate, suggest connecting with the initiative team, or with the team behind a similar adoption,
  by role or place; never name a person.
- Not every conversation needs a full adoption case; "not suitable" is a good outcome when it is true.
- Everything in the case comes from the brain, with its standing, or from what the person said; never general
  advice presented as the initiative's know-how.
converges_when:
- The point the conversation reached is clear to the person, with its outcome
- What still needs to be validated, and who needs to be engaged (by role), is named
- Whether the initiative team should be involved is said plainly
not_for:
- situation: An adoption already under way — what next, how to do a step, a decision, a problem, are we on track
  instead: Get execution guidance
- situation: 'First-level lookups: what has been done on X, who has tried Y'
  instead: CONVENTIONS.md § 1
- situation: Prices, quotes or contract terms
  instead: Out of the brain's scope; the initiative team
related_flows:
- get-execution-guidance
approval_role: ecosystem-orchestrator
state: draft
change_history:
- date: '2026-12-07'
  change: Created from Job 1 of the "Low Resource Language AI – Jobs" design doc, with the persona outcomes and
    the design decisions of 7 Dec 2026
  proposed_by: Cube design team
  approved_by:
created: '2026-12-07'
sources:
- source: cube_design_docs
  method: document
  date: '2026-12-07'
  ref: 'Low Resource Language AI – Jobs: Job 1, Explore a new adoption (purpose, suggested flow, possible outcomes,
    example conversation, design considerations, suggested structure of the adoption case)'
- source: cube_design_docs
  method: derived
  date: '2026-12-07'
  ref: Persona outcomes and artifacts derived from each persona's trying_to_do, user_story, wants_to_see and
    offer_next fields
- source: conversation
  method: stated
  date: '2026-12-07'
  ref: 'Design decisions, 7 Dec 2026: flow as data run by the guided-flows skill; offered to all four personas;
    know-how cited by its standing; gaps acknowledged and connections suggested without naming anyone; approved
    by the ecosystem orchestrator of the package owner'
logged_on: '2026-12-07'
last_updated: '2026-12-07'
---

# Explore a new adoption

How Cube helps someone see whether, and how, the initiative's approach could
create value for them — the initiative team's job of **enabling new
adoptions** (activating demand). They arrive with an interest, a problem or a
possibility; they leave with clarity on what could fit and, where something
does, a proposition or an adoption case they can take forward. Run by the
brain's [`guided-flows`](../skills/guided-flows/SKILL.md) skill under
[CONVENTIONS.md § 4](../CONVENTIONS.md#flows-that-converge).

A **draft** design, from Job 1 of the "Low Resource Language AI – Jobs" design
doc. The persona outcomes are derived from the persona files and are as
hypothetical as they are. It moves to approved when the ecosystem orchestrator
of the package owner approves it, recorded in `change_history`.

## Where the conversation converges, and what it gives

| Where it converges | Outcome |
|---|---|
| Early exploration | Clarity on relevant possibilities |
| A promising possibility identified | A brief adoption proposition |
| Sufficient context available | A contextualised adoption case |
| Ready for stakeholder engagement | Adoption case and conversation brief |
| No suitable opportunity identified | Clarity on why adoption may not be relevant at this point |

Cube asks one question at a time, starting from what the person arrived with,
and builds the case as it goes. Each point says what must be known to reach
it (`requires`, Master 30). Relevance is decided by the package's conditions
(`applies_where`, `not_where`).

## The adoption case

| Section | What it captures |
|---|---|
| The context | Organisation, people and problem |
| The opportunity | What AI adoption could enable |
| The value | Why it matters to the organisation and the people it serves |
| Relevant experience | What can be learnt from similar adoptions |
| What it would take | Important capabilities, partnerships and enabling conditions |
| Considerations | Risks, assumptions and open questions |
| Taking it forward | Suggested next steps and conversations |

## Decisions taken with the design (7 Dec 2026)

- **Know-how.** All of it, each piece with its standing; the brain has none
  approved yet.
- **Connecting people.** Cube suggests the initiative team, or the team behind
  a similar adoption, by role or place; it names no one.
- **Context.** Within one conversation only; nothing about the person is
  stored.

---

## Related

<!-- Generated by scripts/build_backlinks.py — edits between the markers will be overwritten. -->
<!-- BEGIN GENERATED LINKS -->

**Approval role**

- [Ecosystem Orchestrator](../roles/ecosystem-orchestrator.md)

**Offered to**

- [PMU](../personas/pmu.md)
- [Adopter](../personas/adopter.md)
- [Orchestrator](../personas/orchestrator.md)
- [Influencer](../personas/influencer.md)

**Related flows**

- [Get execution guidance](../flows/get-execution-guidance.md)

**Flows**

- [Get execution guidance](../flows/get-execution-guidance.md)

<!-- END GENERATED LINKS -->
