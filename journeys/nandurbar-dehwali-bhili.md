---
name: 'Nandurbar: Dehwali Bhili (Project Astitva)'
type: journey
schema_version: 2
aliases:
- Project Astitva
- Bhili in Nandurbar
summary: "A voice advisory service that answers farmers' questions in Dehwali Bhili"
use_case: reach-people-in-a-low-resource-language-through-voice-ai
organisations:
- slug: district-administration-nandurbar
  roles:
  - adopter
  note: District Collector as champion; convened, coordinated, funded
- slug: ekstep-foundation
  roles:
  - initiative
  note: orchestration
- slug: karya
  roles:
  - technology partner
  note: data collection platform, dashboards, tasks
- slug: ai4bharat
  roles:
  - technology partner
  note: built the models
- slug: bhashini
  roles:
  - technology partner
  note: open hosting, national platform
- slug: maharashtra-agriculture-department
  roles:
  - government stakeholder
  note: deploys via extension (with POCRA), through MahaVISTAAR
- slug: gates-foundation
  roles:
  - funder
  note: supported OAN and agriculture deployment through COSS
stage: Pilot
status: active
start_date: not documented
context:
  place:
    country: India
    state: Maharashtra
    district: Nandurbar
    geography_type: tribal
  people:
    segment: Dehwali Bhili speakers, farmers first
    number_to_reach: not documented
    languages:
    - Dehwali Bhili
    - Marathi
    literacy: low; people do not type in the language and many struggle to read the dominant script
    digital_access: not documented
  adopter:
    adopter_type: government
    level: district
    team_size: not documented
    technical_capacity: not documented
  infrastructure:
    channels:
    - voice line
    connectivity: not documented
    systems_used:
    - MahaVISTAAR
    - Bhashini
  regulation:
    data_protection: not documented
    procurement: not documented
    sector_rules: not documented
  scale:
    target_users: not documented
    users_reached:
      value: not documented
      date: not documented
  resources:
    budget_band: not documented
    funding_sources:
    - not documented
    time_available: not documented
milestones:
- milestone: First phase delivered against the India AI Impact Summit deadline (about one month)
  date: not documented
- milestone: Live field testing in Navapur
  date: not documented
insights:
- Start with the use case before data collection starts, so data and models fit that domain
- 'Collect data that mirrors usage: telephony audio for a telephony app, elders for elder users'
- Run a repeatable feedback loop between data collected, models built and what breaks on the ground
- Anchor the work in an institution on the adopter side, so it reaches society and outlasts the grant
documentation_maturity: growing
tags:
- low-resource language
- tribal language
- voice AI
- Bhili
provenance:
  contributor: ekstep-foundation
  source: EkStep Language AI decks, the adoption package (V5) and the MahaPMU district checklist, shared
    into the brain on 2026-12-02
  contributed_on: not documented
  approved_by: not documented
  consent_level: not documented
  consent_given_on: not documented
  consent_expires: not documented
sources:
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: 'Voice & Language AI in Action: lived experiences in building AI for low-resource languages (EkStep
    know-how sharing deck)'
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: 'Voice and Language AI Review: March 2027 aspiration (EkStep deck)'
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: 'Voice AI: Low-Resource Language AI Adoption Package — India Version, V5 (28 Oct 2026)'
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: Low-Resource Language AI Adoption Package — India Version, rebuild of 31 Aug 2026 (incl. author
    notes)
logged_on: '2026-12-02'
last_updated: '2026-12-02'
---

# Nandurbar: Dehwali Bhili (Project Astitva)

The adoption the [Low-Resource Language AI Adoption Package](../packages/low-resource-language-ai-india.md)
was written from. Dehwali Bhili is spoken in parts of Maharashtra, Gujarat,
Rajasthan and Madhya Pradesh (EkStep: about 10 million Bhili speakers across
four states), has no standard script and had no language assets. Village life
happens in Bhili; government camps run in Marathi, and the service fails at
that gap — most for women.

EkStep calls it "the first low-resource language model built and integrated
into a government application at scale". That is the initiative's own claim;
the stage here is **Pilot** because the latest dated evidence is live field
testing in Navapur, and no users-reached figure exists.

**Not solved in one go.** The know-how deck records three early mistakes and
what corrected them — see the job records: the district first collected data
"the usual way" (not use-case specific, no wider stakeholder leverage); models
were tuned for clean audio and failed on real telephony; and with no urgency
the work drifted, until the India AI Impact Summit set a hard date. Risks met
on the way: community mistrust, poor data quality, speed versus quality, and
no baseline.

**Figures not specific to this journey.** EkStep's decks report 350+ hours of
low-resource language data collected, 3,000+ hours in progress, and 70%+ of
money going back to the community, across its programmes rather than for
Bhili alone. A first working version is costed at "₹1 Cr per language" in one
deck and "$120K per language" in another — see
[SOURCE-SEMANTICS](../SOURCE-SEMANTICS.md).

Start date, users reached, outcome figures (WER, BLEU, MOS) and consent are
not documented. Cross-journey patterns drawn from it are in `learnings/`.

---

## Related

<!-- Generated by scripts/build_backlinks.py — edits between the markers will be overwritten. -->
<!-- BEGIN GENERATED LINKS -->

**Organisations**

- [District Administration, Nandurbar](../organisations/district-administration-nandurbar.md) — adopter
- [EkStep Foundation](../organisations/ekstep-foundation.md) — initiative
- [Karya](../organisations/karya.md) — technology partner
- [AI4Bharat](../organisations/ai4bharat.md) — technology partner
- [Bhashini](../organisations/bhashini.md) — technology partner
- [Agriculture Department, Government of Maharashtra](../organisations/maharashtra-agriculture-department.md) — government stakeholder
- [Gates Foundation](../organisations/gates-foundation.md) — funder

**Use case**

- [Reach people in a low-resource language through voice AI](../use-cases/reach-people-in-a-low-resource-language-through-voice-ai.md)

**Job records**

- [Live testing from the field in Navapur](../job-records/nandurbar-dehwali-bhili--build-and-test-the-solution.md)
- [Re-anchored collection on the MahaVISTAAR telephony use case](../job-records/nandurbar-dehwali-bhili--choose-and-define-the-use-cases.md)
- [Re-sampled from clean audio toward conversational telephony speech](../job-records/nandurbar-dehwali-bhili--get-the-data-right.md)
- [A hard summit date ended the drift](../job-records/nandurbar-dehwali-bhili--lead-and-govern-the-initiative.md)
- [Overcame community mistrust through transparency and repeated engagement](../job-records/nandurbar-dehwali-bhili--win-community-support.md)
- [Brought in ecosystem expertise instead of working alone](../job-records/nandurbar-dehwali-bhili--work-with-the-right-technology-partners.md)

**Learnings**

- [Anchor the work in an institution on the adopter side](../learnings/anchor-the-work-in-an-institution.md)
- [Collect data that mirrors how the service will be used](../learnings/collect-data-that-mirrors-real-use.md)
- [Embed quality checks throughout, against one central rubric](../learnings/embed-quality-checks-throughout.md)
- [Start with the use case before data collection](../learnings/start-with-the-use-case-before-collecting-data.md)

**Packages**

- [Low-Resource Language AI Adoption Package — India Version](../packages/low-resource-language-ai-india.md)

<!-- END GENERATED LINKS -->
