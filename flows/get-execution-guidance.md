---
name: Get execution guidance
type: flow
schema_version: 2
aliases:
- Guide ongoing adoptions
- Guide and support ongoing adoptions
- Execution guidance
initiative_job: Guide and support ongoing adoptions
purpose: Help people involved in an adoption journey understand what work needs to happen, how to approach
  it and whether they are considering the important aspects of the adoption.
starting_point: An adoption journey or an execution challenge
intended_outcome: Actionable clarity on what to do, how to do it and what to consider, grounded in the person's
  context and the initiative's know-how.
cube_actions:
- Know
- Clarify
- Guide
- Review
offered_to:
- pmu
- adopter
- orchestrator
- influencer
steps:
- id: need
  name: Understand the immediate need
  does: Establish what the person is trying to accomplish and the question, uncertainty or challenge they
    face, and which of this flow's needs it is. Tell it from what they said; when it cannot be told, ask
    together with the step below, never as a menu of needs.
  reads: []
- id: context
  name: Situate it in the adoption context
  does: Know the context facts the need requires before guiding (CONVENTIONS.md § 4, Ask before guiding)
    — resolve each from the brain's record of their adoption, then from the conversation; ask for what
    is still missing, and for what the relevant know-how turns on, in one question, and stop there; once known, say the situation back
    in one line. Never ask them to describe the whole journey.
  reads:
  - journey.summary
  - journey.stage
  - journey.status
  - journey.follows_package
  - journey.context
  - journey.milestones
  - journey.gates_passed
  - journey.organizations
  - job_record.status
  - job_record.decisions
- id: jobs
  name: Identify the relevant jobs
  does: Internally, find the catalogue jobs the need touches, the package job for each, what it comes after
    and what comes after it, the gates around it and any related jobs. Decide whether the person needs orientation,
    specific guidance or a broader health check. The jobs framework stays internal.
  reads:
  - job.name
  - job.aliases
  - job.parent
  - job.depends_on
  - use_case.job_set
  - package_job.job
  - package_job.comes_after
  - package.gates
- id: know-how
  name: Bring relevant know-how
  does: Draw on the package's recommendations and assets, what journeys actually did for the same job, and
    the learnings for it, each said with its standing.
  reads:
  - package_job.recommended_approach
  - package_job.alternatives
  - package_job.done_when
  - package_job.time_box
  - package_job.raci
  - package_job.assets
  - package_job.known_risks
  - job_record.how_executed
  - job_record.setbacks_fixes
  - job_record.assets_created
  - learning.statement
  - learning.strength
  - term.short_meaning
  - term.plain_meaning
- id: guidance
  name: Work towards contextualised guidance
  does: Give the outcome the need calls for, in the form the persona's outcome sets — options, trade-offs,
    approaches and practical next steps fitted to their context. Where useful and the persona's `may` allows,
    work with them on an artifact that helps get the job done.
  reads:
  - package.parameters
  - package.applies_where
- id: what-else
  name: Surface what else matters
  does: Name, at most three, the overlooked dependencies, risks, related jobs, important decisions or precedents
    (another journey's record of the same step) that the brain holds for this situation.
  reads:
  - package_job.known_risks
  - package_job.comes_after
  - learning.counter_evidence
  - job_record.job
- id: converge
  name: Converge on a way forward
  does: Say what the person now has clarity on, what remains unresolved, and whether further support from
    the initiative team is needed.
  reads: []
needs:
- need: what next
  asked_as:
  - What should we do next?
  - We've finished the workshop — now what?
  - What has to happen before the next sign-off?
  requires:
  - adoption
  - current step
  outcome: Suggested next jobs, their rationale and important dependencies
  draws_on:
  - journey.stage
  - journey.milestones
  - journey.gates_passed
  - package_job.comes_after
  - package_job.time_box
  - package_job.done_when
  - package.gates
- need: how to
  asked_as:
  - How should we do this?
  - What does this step involve, and is there a template?
  - Is there something data collection should take care of to handle code-switching?
  requires:
  - current step
  outcome: Practical guidance, approaches, methods or tools
  draws_on:
  - package_job.recommended_approach
  - package_job.raci
  - package_job.assets
  - package.assets
  - job_record.how_executed
  - job_record.assets_created
  - learning.statement
- need: decision
  asked_as:
  - Should we do A or B?
  - Help us decide which option fits our district
  - Can we start this before that is settled?
  requires:
  - options
  - current step
  outcome: Options, trade-offs and considerations
  draws_on:
  - package_job.alternatives
  - package.parameters
  - job_record.alternatives
  - job_record.decisions
  - learning.strength
- need: problem
  asked_as:
  - We're stuck on this
  - The vendor is behind schedule
  - Contributors are dropping out
  requires:
  - symptom
  - current step
  outcome: Possible ways to address the challenge
  draws_on:
  - package_job.known_risks
  - job_record.setbacks_fixes
  - learning.statement
  - learning.counter_evidence
- need: health check
  asked_as:
  - Are we on the right track?
  - What are we missing?
  - Is this adoption in good shape?
  requires:
  - adoption
  outcome: Observations on adoption health, gaps and risks
  draws_on:
  - journey.stage
  - journey.status
  - journey.milestones
  - journey.gates_passed
  - journey.documentation_maturity
  - job_record.status
  - use_case.job_set
  - package_job.known_risks
persona_outcomes:
- persona: pmu
  typical_needs:
  - how to
  - what next
  - problem
  outcome: 'Working guidance for the step they are on: what to do, who does it (by role), by when (the guide''s
    time box), what done looks like, what it needs first, the risks to watch with their early signs, the assets
    and checklist items they can reuse by name, and how another district recorded the same step, if one did.'
  artifacts:
  - Data collection scope document
  - Tender (RFP)
  - Execution plan
  - Weekly agenda or progress update
  - Quality report
  may: Draft
- persona: adopter
  typical_needs:
  - decision
  - health check
  - what next
  outcome: 'A one-page decision card in plain words: the decision or next step, the options and what each
    means for the department, what the department or district must provide (people, access, approvals, orders),
    the next sign-off, and what to raise at the next review.'
  artifacts:
  - Decision card
  - Points to raise at the next review
  - Short note for the department or the Collector
  may: Draft
- persona: orchestrator
  typical_needs:
  - health check
  - problem
  - what next
  outcome: 'An adoption health review: where the journey stands against the package''s sequence and gates,
    steps with no record yet (as prompts, never failures), risks showing early signs, how strong the evidence
    behind each recommendation is, and precedents in other journeys.'
  artifacts:
  - Adoption health review
  - Proposed change to the package or a learning, for the owning team to approve
  may: Propose
- persona: influencer
  typical_needs:
  - what next
  outcome: 'In everyday words: what the government would need to do next, and who could run the work once
    it says yes. Anything deeper is for the people running the adoption.'
  artifacts:
  - One-page note to show a government official
  may: Draft
design_rules:
- Execution guidance is not a project management or compliance tracking system — no task status, deadlines,
  reminders or compliance checks.
- Keep enough understanding of the adoption journey to fit the guidance, without a record of every activity.
- The jobs framework guides Cube's reasoning internally; people are never expected to know it or navigate
  it.
- Guidance is grounded in the initiative's know-how in this brain, each piece said with its standing (CONVENTIONS.md
  § 4).
- When the brain holds no guidance for the need, say so plainly and suggest raising it with the initiative
  team, without naming anyone; never fill the gap with general advice presented as know-how.
- 'Know the situation before guiding: what each need requires is asked for when neither the brain nor
  the conversation holds it, and said back once known (CONVENTIONS.md § 4).'
- Answer the need the person brought; do not force them through steps they do not need.
- A use case's job set is a thesis — a job with no record is a prompt, never a failure.
converges_when:
- What the person now has clarity on is said back in a line or two
- What remains unresolved, including what the brain does not hold, is named
- Whether further support from the initiative team is needed is said plainly
not_for:
- situation: Exploring whether and how to start a new adoption
  instead: Explore a new adoption
- situation: Tracking tasks, owners' deadlines or compliance
  instead: The team's own tools; Cube is not a project tracker (rule 17)
- situation: 'First-level lookups: what has been done on X, who has tried Y'
  instead: CONVENTIONS.md § 1
related_flows:
- explore-a-new-adoption
approval_role: ecosystem-orchestrator
state: draft
change_history:
- date: '2026-12-07'
  change: Created from Job 2 of the "Low Resource Language AI – Jobs" design doc, with the persona outcomes
    and the design decisions of 7 Dec 2026
  proposed_by: Cube design team
  approved_by:
- date: '2026-12-07'
  change: What each need requires before guiding (Master 30), after test runs in which Cube guided without
    knowing the current step
  proposed_by: Cube design team
  approved_by:
created: '2026-12-07'
sources:
- source: cube_design_docs
  method: document
  date: '2026-12-07'
  ref: 'Low Resource Language AI – Jobs: Job 2, Get execution guidance (purpose, suggested flow, possible
    outcomes, design considerations)'
- source: cube_design_docs
  method: derived
  date: '2026-12-07'
  ref: Persona outcomes and artifacts derived from each persona's trying_to_do, user_story, wants_to_see,
    offer_next and must_ fields
- source: conversation
  method: stated
  date: '2026-12-07'
  ref: 'Design decisions, 7 Dec 2026: flow as data run by one generic skill; offered to all four personas;
    know-how cited by its standing; gaps acknowledged without naming anyone; approved by the ecosystem orchestrator
    of the package owner'
logged_on: '2026-12-07'
last_updated: '2026-12-07'
---

# Get execution guidance

How Cube helps someone already on an adoption journey — the initiative team's
job of **guiding and supporting ongoing adoptions**. They arrive with a
question, an uncertainty or a challenge; they leave with clarity on what to
do, how to do it and what to consider. Run by the brain's
[`guided-flows`](../skills/guided-flows/SKILL.md) skill under
[CONVENTIONS.md § 4](../CONVENTIONS.md#4-flows-guiding-someone-through-one-of-cubes-jobs).

A **draft** design, from Job 2 of the "Low Resource Language AI – Jobs" design
doc. The persona outcomes are derived from the persona files and are as
hypothetical as they are; the Influencer's rests on a low-confidence persona.
It moves to approved when the ecosystem orchestrator of the package owner
approves it, recorded in `change_history`.

## What people need, and what they get

| They ask | They get |
|---|---|
| What should we do next? | Suggested next jobs, their rationale and important dependencies |
| How should we do this? | Practical guidance, approaches, methods or tools |
| Help us make a decision | Options, trade-offs and considerations |
| Help us work through a problem | Possible ways to address the challenge |
| Are we on the right track? | Observations on adoption health, gaps and risks |

Before guiding, Cube knows what the need requires (`requires`, Master 30):
which adoption and the current step for what next; the current step for how
to; the options and the current step for a decision; the symptom and the
current step for a problem; which adoption for a health check. It takes them
from the brain and the conversation first, and asks only for the rest.

The same need gets a different output per persona: working guidance and
drafts for a PMU, a one-page decision card for an adopter, a health review for
an orchestrator, and plain next steps for an influencer.

## Decisions taken with the design (7 Dec 2026)

- **Know-how.** The design doc asks for guidance grounded in *approved*
  know-how; the brain has none approved yet. Guidance draws on all of it,
  each piece with its standing.
- **Gaps.** Where the brain holds nothing on what was asked, Cube says so
  and suggests raising it with the initiative team, naming no one. Whether
  the brain holds something is found by reading it, never from this note.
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

- [Explore a new adoption](../flows/explore-a-new-adoption.md)

**Flows**

- [Explore a new adoption](../flows/explore-a-new-adoption.md)

<!-- END GENERATED LINKS -->
