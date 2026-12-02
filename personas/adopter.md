---
name: Adopter
type: persona
schema_version: 2
aliases:
- The Adopter, who answers for it
summary: 'A government department adopting an AI solution. Two people carry it: a secretary-level anchor
  and a district officer who owns delivery.'
confidence: medium-low
typical_roles:
- line-secretary
- district-collector
- nodal-officer
cube_actions:
- action: Know
  use: Does it, with help
- action: Clarify
  use: Does it, with help
- action: Do
  use: Mostly done for them by the PMU and partners
- action: Review
  use: Does it, with help
- action: Guide
  use: Receives it
- action: Connect
  use: Receives it
likely_surface: '[ASSUMPTION] Casual: short briefs and review summaries on the web or WhatsApp'
answer_register: plain
avoid_terms:
- Stage Explore
- Stage Define
- Stage Pilot
- Stage Scale
- Status active
- Status paused
- Status completed
- Status stopped
- Journey
- Use case
- Job
- Job record
- Package
- Work area
- Job type
- Gate
- RACI
- Documentation maturity
must_solve: Losing what was agreed when people transfer; not knowing what to ask
must_enable: Confident decisions and sign-offs, in plain words
must_work_within: Government process, orders and transfers; little time
user_story: As a district officer who signs off milestones, I want a one-page view of which jobs are done
  and what is blocking the next one, so that I can unblock it at the fortnightly review without reading
  the PMU's whole report.
sources:
- source: cube_design_docs
  method: document
  date: '2026-12-02'
  ref: 'Cube 2.0: the primary users (6Cs personas), 2 Dec 2026'
- source: meeting_notes
  method: document
  date: '2026-12-02'
  ref: Meeting Notes – Dec 2
- source: cube_design_docs
  method: document
  date: '2026-12-02'
  ref: 'Low-Resource Language AI: potential use cases for Cube to enable'
logged_on: '2026-12-02'
last_updated: '2026-12-02'
---

# Adopter — who answers for it

Confidence: medium on roles and constraints, low on cares and concerns; no
adopter has been interviewed. Evidence: Parth's description; the Language AI
deck and checklist; the Nandurbar Bhili record.

## Context
- **Anchor** (secretary level): opens and frames the programme; chairs a monthly
  review of all district projects. Language AI: one state programme across ten
  languages in nine districts.
- **Delivery owner** (district officer): chairs reviews, signs off at
  milestones, convenes the community, unblocks. [GAP: the Collector, the Nodal
  Officer, or both?] Six district workshops held; Nandurbar furthest, at Pilot.
- Typical day and tools: [GAP]; coordinates in a WhatsApp group with the PMU.

## Connections
- The anchor reviews district officers monthly; the Collector reviews the Nodal
  Officer fortnightly; the Nodal Officer reviews the team weekly.
- Works with the PMU, line departments and the deployment owner; gets advice and
  partners from the orchestrator.
- Handoffs break at transfers: a verbal understanding "does not survive a
  transfer", which is why roles are named by post.

## Cares
- Anchor: why the programme matters for the state; a collaborative ecosystem;
  districts owning their projects.
- Delivery owner: progress and accountability at each review; community trust;
  the project embedded through a departmental order.
- [GAP: what each is measured on, and what success means to them]

## Concerns
Each named in the Language AI checklist as a common cause of delay; frequency
[GAP].
- Script and dialect disputes stall a stage "for months".
- Slow institutional sign-off is "the usual delay" on standards.
- Rushed community trust-building is "the single most common cause of later delay".
- Transfers lose what was agreed verbally.
- Contracting a vendor before the deployment owner is in the room is "a
  documented, avoidable failure".
- [ASSUMPTION: public failure costs reputation, so setbacks are shared reluctantly]

## Competencies
- Authority: issues orders, convenes communities, signs off milestones.
- Technical depth low by design: "everything technical is contracted or already
  built. What the district supplies is people, access, and approvals."
- Time available: [GAP].

## Constraints
- Government process: departmental orders, e-Office notes, review cadence fixed
  by order. Procurement done centrally in Language AI. People in these posts
  move. Datasets owned by government and released openly.

## Pulls against
- **PMU** — accountable vs doing: every review needs the PMU to explain itself.
  One record of what was done, read by both, makes that cheaper.
- **Orchestrator** — candour vs reputation; advice vs authority. Consent levels
  carry the first; Cube must reach the adopter in their words for the second.

## Jobs Cube could take on (Language AI note)
From the "potential use cases for Cube to enable" note — candidates, not
commitments:
- Help a potential adopter with a low-resource language use case decide
  whether to do the project.
- Help an identified champion commit to anchoring it.
- Help the Nodal Officer who owns delivery understand what the execution
  involves and how to run it.

## Interview next
A secretary-level anchor; two district officers (Nandurbar, and a new district
such as Raigad). Settle whether the delivery owner is the Collector, the Nodal
Officer, or both.

---

## Related

<!-- Generated by scripts/build_backlinks.py — edits between the markers will be overwritten. -->
<!-- BEGIN GENERATED LINKS -->

**Typical roles**

- [Line Secretary](../roles/line-secretary.md)
- [District Collector](../roles/district-collector.md)
- [Nodal Officer](../roles/nodal-officer.md)

<!-- END GENERATED LINKS -->
