---
name: 'Collect: pilot first, then full collection in tranches'
type: package_job
schema_version: 2
package: low-resource-language-ai-india
job: get-the-data-right
comes_after:
- low-resource-language-ai-india--work-with-the-right-technology-partners
time_box:
  duration: Pilot 1 month (checklist Stage 6); full collection 6–9 months in 2–3 tranches (checklist Stage
    7; package 6.1)
  starts: after the standards document is signed off (end of checklist Stage 5, item 46)
raci:
- slug: collection-vendor
  roles:
  - responsible
- slug: nodal-officer
  roles:
  - accountable
- slug: audio-contributor
  roles:
  - responsible
- slug: transcriber
  roles:
  - responsible
- slug: voice-artist
  roles:
  - responsible
- slug: technical-partner
  roles:
  - consulted
recommended_approach: Pilot a small batch, audit it and fix protocol, training and trust gaps before scaling.
  Then collect to the demographic and domain targets (age mix, speech style, 70/30 generic-domain split,
  50% telephony, gender 50:50), in 2–3 tranches with model updates and testing after each. Reach elders
  deliberately. Allocate government infrastructure for studio recording. Share a first keyword-spotting
  model with the community within the first months.
done_when:
- Super Reviewer confirms the pilot batch meets the quality bar; Nodal Officer confirms the contributor
  pool and protocol are ready to scale (checklist item 53)
- Gate 1 dataset meets scale and diversity targets (practical minimum ≈60–100 hrs speech and 25,000–40,000
  translated sentences; checklist item 76)
known_risks:
- risk: On schedule but collecting the wrong thing
  early_sign: Volume on target while diversity-gate compliance is not reviewed (checklist items 59 and 66)
- risk: Contributor dropout
  early_sign: Weekly recording volume falling
- risk: Pilot compressed to hit a date; community trust takes longer than planned (checklist item 52; package
    6.1)
  early_sign: Scaling to full collection before the Super Reviewer's pilot audit
- risk: Language-expert bottleneck (checklist item 73)
  early_sign: Fewer than five to ten trained validators (checklist item 67)
learnings:
- collect-data-that-mirrors-real-use
evidence:
- nandurbar-dehwali-bhili--get-the-data-right
sources:
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: 'Tribal Language Data Collection Checklist (Checklist of DC Meeting – MahaPMU: Master Checklist,
    DC Checklist, task sheets, agenda)'
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: 'Voice AI: Low-Resource Language AI Adoption Package — India Version, V5 (28 Oct 2026)'
- source: initiative_material
  method: document
  date: '2026-12-02'
  ref: 'Voice & Language AI in Action: lived experiences in building AI for low-resource languages (EkStep
    know-how sharing deck)'
- source: initiative_material
  method: document
  date: '2026-12-07'
  ref: 'Tribal Language Data Collection Checklist (MahaPMU), Master Checklist sheet: Stages 6–7, items
    #46–#76, item by item'
- source: initiative_material
  method: document
  date: '2026-12-07'
  ref: 'Language AI in your district: who does what, and by when (Raigad district workshop deck), slides
    "Languages and Districts", "How much data is needed and what type of data is needed" and "The review
    process"'
- source: initiative_material
  method: document
  date: '2026-12-07'
  ref: 'Voice AI: Low-Resource Language AI Adoption Package — India Version, V5 (28 Oct 2026), sections
    3.4 (dataset collection requirements) and 6.1 (data collection timeline)'
logged_on: '2026-12-02'
last_updated: '2026-12-07'
---

# Collect: pilot first, then full collection in tranches

How the [Low-Resource Language AI Adoption Package](../index.md)
recommends doing [Get the data right](../../../jobs/get-the-data-right.md). A
recommendation from a draft package resting on one journey — not a record of
anything done.

Pilot a small batch, audit it and fix protocol, training and trust gaps before scaling. Then collect to the demographic and domain targets (age mix, speech style, 70/30 generic-domain split, 50% telephony, gender 50:50), in 2–3 tranches with model updates and testing after each. Reach elders deliberately. Allocate government infrastructure for studio recording. Share a first keyword-spotting model with the community within the first months.

The MahaPMU district checklist (Master Checklist sheet) breaks this into
Stage 6, pilot collection, and Stage 7, full collection, annotation and
validation. Item numbers below are the checklist's (#); section numbers are
the package's (V5).

## Pilot collection (checklist Stage 6, typically 1 month)

Starts once the standards document is signed off by the technical partner
and the Linguistic Expert (#46, the end of Stage 5).

- Week 1: identify and register an initial contributor pool, matched against
  the age, speech-style and domain targets set in the scope (#47); obtain
  contributors' informed consent (the unnumbered item after #47). Vendor.
- Weeks 2–3: collect a small trial batch using the standards approved in
  Stage 5 (#48). Vendor.
- Week 4: first-pass validation through the vendor's own QC (#49); the Super
  Reviewer audits a sample against the standard rubric, on a contract
  separate from the vendor's (#50); the vendor corrects protocol, training
  and community-trust gaps before scaling (#51).
- Throughout: community trust usually takes longer than planned; do not
  compress the pilot to hit a date (#52; package 6.1 names it the pilot's
  common delay).
- Done when the Super Reviewer confirms the pilot batch meets the quality bar
  and the Nodal Officer confirms the contributor pool and protocol are ready
  to scale (#53).

## Full collection (checklist Stage 7, typically 6–9 months)

In 2–3 tranches, the model updated and tested after each (package 6.1).

- Month 1: full-scale recording across the target regions to the
  demographic and domain targets (#54); contributor onboarding ramped to the
  full pool, volume built toward weekly targets (#55).
- Throughout: data moves Contributor → Annotator/Transcriber/Translator →
  Validator → Super Reviewer with escalation at every handoff (#56); a
  rejection goes back with specific correction guidance, never a bare
  pass/fail (#57); the Super Reviewer's findings recalibrate contributors
  and annotators (#58).
- Months 2–3: share the first keyword-spotting model (20–30 high-priority
  terms) with the community (#64); review rejection-rate trends and adjust
  training where dialect confusion appears (#65).
- Months 4–6: the Collector scrutinises diversity-gate compliance in the
  fortnightly review, not just volume (#66); check the validator pool
  against the five-to-ten target and recruit more if it is thinner (#67).
- Months 6–9: final volume push (#68); the Nodal Officer starts assembling
  the Gate 1 documentation for the Super Reviewer (#69).
- Ongoing risks the checklist names: community disengagement after launch
  (#70), contributors and validators deployed across dialects untrained
  (#71), older speakers missed by tech-dependent recruitment (#72), a
  language-expert bottleneck (#73), vendor or platform lock-in (#74).
- Ends with Gate 1, "Dataset Collection Complete", signed off by the Super
  Reviewer (#76; see Targets).

## Reviews during full collection

The review cadence is set by the departmental order (#10; package 7.1).
What each review covers, from the checklist and the Raigad deck's "The
review process" slide:

| Review | Chaired by | Covers |
|---|---|---|
| Weekly (#61) | Nodal Officer, with the project team and wider community | Collection progress, backlog through the review chain, dashboard figures for progress and quality |
| Fortnightly (#62) | District Collector | Progress, resolution of escalated issues, and accountability |
| Monthly (#63) | Line Secretary | Progress, outcomes and priorities across all district language projects |

Every review during full collection, whichever it is, brings:

- **Progress and quality, reported separately** (#59): progress is hours
  or sentences against target, contributors onboarded, milestones against
  plan; quality is the rejection rate at each layer and diversity-gate
  compliance on age, gender, dialect and channel.
- **Contributor payments** — paid directly and on time, framed as
  livelihood, not honorarium (#60).
- **Escalations from the weekly review** (#61): the Nodal Officer brings
  what needs the Collector's input; the Collector chairs the fortnightly
  review and signs off at key milestones (Raigad deck, "Weeks 5 onwards").

What a review adds turns on the month of full collection:

| Month of full collection | Add to the review |
|---|---|
| 2–3 | Rejection-rate trends; adjust training where dialect confusion appears (#65) |
| 4–6 | Diversity-gate compliance scrutinised in the Collector's fortnightly review, not just volume (#66); the validator pool against the five-to-ten target (#67) |
| 6–9 | Final volume push (#68); the Gate 1 documentation for the Super Reviewer (#69) |

The figures themselves come from the district's progress and quality
dashboard (Raigad deck); the MahaPMU journey records none, so they are the
district's to fill in.

## Targets

Which targets apply turns on the language's speaker count. For
Maharashtra's ten languages the band is known (Raigad deck, "Languages and
Districts"; also the [MahaPMU journey](../../../journeys/maharashtra-tribal-languages-mahapmu/index.md)),
so it need not be asked:

- **Above 3 lakh:** Bhili / Bhil Mathvadi (Nandurbar), Gondi (Gadchiroli),
  Korku (Amravati), Kokana-Kokani (Nashik), Varli (Palghar).
- **Below 3 lakh:** Katkari (Raigad), Pawari (Dhule), Madia (Gadchiroli),
  Kolam (Yavatmal), Mavachi (Nandurbar).

| Per language (Raigad deck, "How much data is needed") | Above 3 lakh speakers | Below 3 lakh speakers |
|---|---|---|
| Speech data (conversational, spontaneous, read; field) | 250 hrs | 350 hrs |
| Studio-recorded speech | 25 hrs | 35 hrs |
| Translation pairs (tribal language–Marathi) | 1,50,000 | 2,50,000 |
| Glossary terms | 20,000 | 30,000 |

The sources disagree on how much is enough
([SOURCE-SEMANTICS](../../../SOURCE-SEMANTICS.md)); name all three with
their sources and confirm which target applies before planning:

| Source | Speech | Text |
|---|---|---|
| Raigad deck, by speaker band (table above) | 250 or 350 hrs | 1,50,000 or 2,50,000 translation pairs |
| District checklist, Gate 1 practical minimum (#76) | ≈60–100 hrs | 25,000–40,000 translated sentences |
| Package 3.4, practical minimum for a first functional model in a zero-resource language like Bhili | about 300 hrs | 200K translation pairs |

Package 3.4's Must / Good / Great tiers run from 100 to 1,000+ hrs.

Speaker mix (package 3.4): ages 6–18 20%, 18–45 40%, 45–60 30%, 60+ 10%;
read 10%, spontaneous 45%, conversational 45%; generic 70%, domain 30%; 50%
of audio over telephony; both genders equally represented.

---

## Related

<!-- Generated by scripts/build_backlinks.py — edits between the markers will be overwritten. -->
<!-- BEGIN GENERATED LINKS -->

**Comes after**

- [Scope collection and contract the data collection agency](low-resource-language-ai-india--work-with-the-right-technology-partners.md)

**Comes before**

- [Track progress and quality separately](low-resource-language-ai-india--measure-results.md)
- [Build, benchmark, host openly, integrate and field-test](low-resource-language-ai-india--build-and-test-the-solution.md)

**Evidence**

- [Re-sampled from clean audio toward conversational telephony speech](../../../journeys/nandurbar-dehwali-bhili/job-records/nandurbar-dehwali-bhili--get-the-data-right.md)

**Job**

- [Get the data right](../../../jobs/get-the-data-right.md)

**Learnings**

- [Collect data that mirrors how the service will be used](../../../learnings/collect-data-that-mirrors-real-use.md)

**Package**

- [Low-Resource Language AI Adoption Package — India Version](../index.md)

**Raci**

- [Collection vendor](../../../roles/collection-vendor.md) — responsible
- [Nodal Officer](../../../roles/nodal-officer.md) — accountable
- [Audio Contributor](../../../roles/audio-contributor.md) — responsible
- [Annotator / Transcriber / Translator](../../../roles/transcriber.md) — responsible
- [Voice Artist](../../../roles/voice-artist.md) — responsible
- [Technical Partner](../../../roles/technical-partner.md) — consulted

**Package jobs (comes after)**

- [Build, benchmark, host openly, integrate and field-test](low-resource-language-ai-india--build-and-test-the-solution.md)
- [Track progress and quality separately](low-resource-language-ai-india--measure-results.md)

**Package jobs (comes before)**

- [Scope collection and contract the data collection agency](low-resource-language-ai-india--work-with-the-right-technology-partners.md)

<!-- END GENERATED LINKS -->
