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
assets:
- title: ASR Data Collection Guidelines, v3.3 (December 2026; reference implementation Bhili agricultural telephone helpline)
  kind: spec
  link:
- title: Parallel Text Requirements for Tribal-Language MT in Agriculture (NMT Data Collection Guidelines), v3.4 (December 2026; reference implementation Marathi ↔ Bhili)
  kind: spec
  link:
- title: TTS Data Collection Guidelines, v3.5 (December 2026)
  kind: spec
  link:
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
- risk: Test speakers or test sentences leak into training, so scores look better than the model is (ASR guideline v3.3)
  early_sign: A test set not frozen and not audited for shared speakers, voices, audio and near-duplicate texts before use
- risk: Hours pile up from the same few speakers while accuracy on new speakers stalls (ASR guideline v3.3)
  early_sign: Approved minutes per speaker above the cap, or fewer distinct speakers than planned
learnings:
- collect-data-that-mirrors-real-use
- collect-speaker-diversity-before-more-hours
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
- source: initiative_material
  method: document
  date: '2026-12-22'
  ref: 'ASR_Guidelines_v3.3.pdf (ASR Data Collection Guidelines, version 3.3, December 2026), contributed by the initiative anchor'
- source: initiative_material
  method: document
  date: '2026-12-22'
  ref: 'NMT_Guidelines_v3.4.pdf (Parallel Text Requirements for Tribal-Language MT in Agriculture, version 3.4, December 2026), contributed by the initiative anchor'
- source: initiative_material
  method: document
  date: '2026-12-22'
  ref: 'TTS_Guidelines_v3.5.pdf (TTS Data Collection Guidelines, version 3.5, December 2026), contributed by the initiative anchor'
- source: conversation
  method: stated
  date: '2026-12-22'
  ref: 'Anchor, in a chat with Cube: the guidelines are built on learnings from previous adoptions; may be shared with everyone who uses Cube; refer to "the team" and name no individuals; treat items marked "To be confirmed" or "Proposed" as open'
logged_on: '2026-12-02'
last_updated: '2026-12-22'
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

## Data collection guidelines, one per model type (December 2026)

Three guidelines, written by the team from the learnings of previous adoptions, set out how to collect data for each model. Contributed 2026-12-22 by the initiative anchor, who said they may be shared with everyone who uses Cube (recorded as consent level `collective`, as stated in chat; no named approver or date, so consent is not otherwise documented). They are the team's guidance, with a Bhili agricultural helpline (ASR) and Marathi ↔ Bhili (NMT) as reference implementations. Each calls its figures "starting targets" to be reviewed once, in writing, after the first review or the pilot. Their "To be confirmed" and "Proposed" items are listed under [Still open](#still-open-in-the-guidelines).

The guidelines use the same speaker bands as the Raigad deck: 250 hours for languages with fewer than 3 lakh speakers and 350 hours for more than 3 lakh. The Raigad deck table above reads the other way round (250 hrs above 3 lakh, 350 hrs below), and the guidelines' own TTS and NMT volumes (25 h / 35 h; 1,50,000 / 2,50,000 pairs) also give the smaller figure to the smaller band. Confirm which band each figure belongs to before planning; see the conflicts note in the proposal.

### Speech recognition (ASR), v3.3

For fine-tuning an existing multilingual ASR model to a new language and domain. The team calls all procedures mandatory.

- **Volume.** 250 h of approved audio for languages with fewer than 3 lakh speakers, 350 h for more than 3 lakh (figures below use 250 h; scale by 1.4). Record 20–25% above target to allow for QC rejection. About 20 h (~10%) is the test set, taken from within the total.
- **Speakers before hours.** At least 750 unique speakers; max 30 minutes of approved audio per speaker (average about 20 min). Age mix of unique speakers: 6–18 20% (only where relevant), 18–45 40%, 45–60 30%, 60+ 10%. Gender 50:50 in every speech style. Adults: at least 15% in each education band and 10% in each occupation band. Recruit the product's real users, not students; reach elders deliberately; have female coordinators.
- **Content mix.** 45% spontaneous, 45% conversational, 10% read; 70% agriculture and 30% general in every style and in the test set. 50% of total hours over real phone calls at 8 kHz (from spontaneous and conversational speech only; read speech is never recorded by phone), using app-to-app calls through a cloud telephony bridge. Audio at 8 kHz minimum, never upsampled.
- **Environment.** 30% clean, 70% naturally noisy; no one noisy environment above 25% of the noisy portion; noise must be present at recording time.
- **Prompts.** 15,000 unique read sentences, each read by at most 2 speakers, 20–25% from local sources; about 2,500 spontaneous prompts with hints and about 1,000 conversation scenarios per language (both proposed); no topic above 5% of audio; roles and goals for role-plays, never scripts. Domain glossary of 3,000–5,000 terms, each said at least 3 times by at least 3 speakers. Numbers and times written as spoken (tables for Hindi, Marathi, Bhili).
- **Vocabulary.** Track unique-word ratio (15–30%, at least 70,000 unique words by the mid-point) and test-set out-of-vocabulary rate (at most 10% overall, 8% on agriculture speech), not unique-word count alone.
- **Transcription.** One approved spelling standard before transcription; two levels (Level 1 verbatim, Level 2 standardised; train on Level 2); maker, checker, superchecker; spelling agreement at least 95% on double-transcribed samples (5% of training data and the whole test set). Segment to 2–15 s with a standard voice-activity detector.
- **Review rhythm.** Data is reviewed by super reviewers after every 50 approved hours; the first 50 h review acts as the pilot, and the targets are revised once, in writing, after it. Mid-point and completion model checkpoints. If accuracy on unseen speakers stops improving, recruit new speakers and add conversational or spontaneous agriculture speech, not more hours from existing speakers or more read speech.
- **Test set.** About 20 h from at least 60 speakers who appear nowhere else; separate prompt pool; leakage audit (speaker IDs, voice embeddings, audio fingerprints, near-duplicate texts) with zero overlap before freezing; frozen, versioned, evaluated once per final model; results reported by style, domain, dialect, gender, age band and channel with speaker-level confidence intervals.
- **Acceptance.** Approved, transcribed hours; at least 750 speakers (at least 60 in test only); content mix within 3 points; native 8 kHz phone audio; at least 80% of primary districts and all major dialects; test-set out-of-vocabulary and unique-word targets; glossary coverage at least 95%; spelling agreement at least 95%; zero leakage.
- **Evidence the guideline cites (Bhili, about 147 h):** training tweaks moved unseen-speaker word error by under 0.3 points, while 26 extra hours from mostly existing speakers moved it by 0.12; a model tested on sentences it had seen looked about three times better than it was; error was highest on conversational speech (73%) against read (40%); unifying spelling variants cut error from 50.7% to 44.7%.

### Translation (NMT), v3.4

For fine-tuning an existing multilingual translation model for a source ↔ target pair in agriculture, in both directions, with source → target (Marathi → Bhili) primary. The model is adapted, not trained from scratch.

- **Volume.** Gold training pairs: 1,50,000 (fewer than 3 lakh speakers) or 2,50,000 (more than 3 lakh) per language, including a 25K-pair pilot; 1,000-pair development set taken from gold; separate test set of 2,000 segments (1,000 originally in each language) on top. The guideline notes that AI4Bharat advises 500K–1M pairs per language, so funded volume is about 2–4 times the existing Bhili data, and more data may need a project extension if training shows it.
- **Mix.** 70% agriculture, 30% general; 30% conversational, 70% written (20% agriculture conversational, 50% agriculture written, 10% general conversational, 20% general written). Conversational length to match deployment: 49% 1–5 words, 32% 6–12, 19% 13+ words.
- **Variety.** Translate into one reference variety per language (Dehwali for Bhili); a dialect the product must serve on its own is treated as a separate target language. Do not merge related varieties; keep them only as tagged silver data.
- **Glossary.** 25K–29K terms (about 80% single words), at least 95% present in gold data; about 6,500 terms already exist from Dehwali Bhili and vendors source the rest. Local terms for pests, diseases and soil types, never literal translation. Build the glossary before sentences.
- **Translators and checks.** Professional translators only, native speakers of the reference variety; separate validators; no raw machine translation in gold data; 5% of gold and the whole test set checked by 2 independent validators with disagreement at most 10%. Each source sentence labelled clean, difficult vocabulary, context incomplete, ambiguous or profane before translation. Numbers, fractions, times and money written as spoken; keep source units.
- **Test set and evaluation.** No sentence shared with training, exactly or near-duplicate; leakage audit with zero overlap; evaluated once per final model. chrF++ per direction (never averaged), plus human error-category scoring (MQM) on at least 250 segments per direction, term hit-rate and a repetition check. COMET is for information only.
- **Pilot and checkpoints.** 25K-pair pilot comparing IndicTrans2 with LoRA and an LLM with LoRA; mid-point, checkpoint and completion reviews; the targets are revised once in writing after the pilot.
- **Acceptance.** Gold pairs plus 2,000-segment test set; mix within 3 points; conversational length within 5 points per band; no duplicates across splits; all segments tagged with the variety; zero leakage; source → target chrF++ at least 50 (the human-scoring threshold is set after the pilot).
- **Evidence the guideline cites (Marathi ↔ Bhili):** adding a 6,500+ term glossary and 1,140 short phrases raised chrF++ on short phrases by +9.03 (Marathi → Bhili) and +7.21 (Bhili → Marathi), but barely moved full sentences (+0.16 and −0.26), so acceptance is set per direction and the test set needs more sentences containing glossary terms.

### Text to speech (TTS), v3.5

For studio recording by professional voice artists to train TTS models, including new languages. The team says every approved recording will be used to train the model, so a clipped syllable or an inconsistent spelling is learnt as an error.

- **Volume.** 25 h of approved audio per language for fewer than 3 lakh speakers, 35 h for more than 3 lakh: 2 product voices at 10 h each, plus additional speakers at about 2 h each (2–3 speakers, or 7–8). 70% agriculture, 30% general for every speaker.
- **New languages.** First check whether the model already reads the script (Tier A, shared script, or Tier B, new script). Bhili in Devanagari is Tier A. A new language written in any of 13 listed scripts is Tier A. Plan more volume and a longer pilot for Tier B. Before full volume, record a pilot of about 2 h per product voice and check intelligibility with native listeners.
- **Voice artists.** Native speakers with written consent; clear pronunciation; wide range; good voice health; consistent over long sessions. A listening score above 4 out of 5 is recommended; experience over 5 years and age 25–40 are recommended and the commissioner can waive experience in writing. If no professional artists exist, widen the search to community radio presenters, performers and teachers, and run a persona test with 4–5 native-speaker raters. Never book a voice scoring 4 or below.
- **Scripts.** Validated target-language text only, no unreviewed machine translation; one spelling per word in a style sheet; at least 300 takes of one- and two-word affirmations in 4 intonations each; numbers, doses and names written as spoken.
- **Recording.** Mono PCM WAV at 48 kHz, always, even for telephone products (the 8 kHz telephone signal is produced at synthesis); peaks between about −12 and −3 dBFS; no clipping; no processing on masters; room tone below −60 dBFS. The ASR guideline's 44.1 kHz and 8 kHz figures do not apply to TTS studio recording.
- **Agricultural helpline voice-bot profile.** Content types: weather alerts, pest and dosage advice, mandi prices, scheme eligibility, empathetic replies, clarification and fallback prompts, short turns, and general speech. Cue tags in three layers (emotion, style, sounds and pauses) that the artist must perform and the transcript must carry.
- **Take review.** A native-speaker reviewer listens to every take in full and gives accept, quick edit, re-record or reject with a reason code; a batch with more than 10% not accepted is not paid for and is redone; a super reviewer reviews after every 10 approved hours. Only approved hours are paid for.
- **Voice selection and audits.** Structured listening tests (MOS, MUSHRA or CMOS) with native-speaker listeners rather than one reviewer's opinion; objective measures only flag faults.
- **Delivery.** One WAV and one transcript per take, named by script ID, with a per-file manifest and checksums.

### What the three share

Each guideline keeps the test set frozen and apart from training, applies one approved spelling standard before collection, uses a first checkpoint as the pilot and revises its targets once in writing after it, and shares text across ASR, NMT and TTS corpora only where test sentences are never shared with any training set.

## Still open in the guidelines

The anchor asked that every item marked "To be confirmed" or "Proposed" be treated as open and said so when asked. As of these versions:

**ASR v3.3**
- To be confirmed: who shares the agriculture corpus with subdomain tags and target shares (a named person is waiting on this); until then a starting set of subdomains is used.
- To be confirmed: the background noise levels per environment are provisional and are to be checked against earlier recordings before collection starts.
- Proposed, to be confirmed at the first 50 h review: about 2,500 spontaneous prompts and about 1,000 conversation scenarios per language; speaker balance (each speaker at least 30% of talk time) and call length (at least 2 minutes, target 2–3).
- The whole target table is described as starting targets, to be revised once after the first 50 h review.

**NMT v3.4**
- To be confirmed: who shares the full corpus with subdomain tags and target shares.
- To be confirmed: who supplies the Entomological glossary and the CSTT dictionaries to vendors.
- Proposed defaults awaiting confirmation: reference variety (Bhili: Dehwali); general-domain share of 30% where no general corpus exists (review after the pilot); conversational share of 30%; base models compared in the pilot (IndicTrans2 with LoRA, and an LLM with LoRA); licences for BHEPC, AdiBhashaa and COIL-D Agriculture (confirm before relying on them). The gold target volume is marked decided.
- The human-scoring threshold is set only after the pilot.

**TTS v3.5**
- Proposed, applying only after the team confirms them: 8 content types and shares for the agricultural helpline (70% agriculture, 30% general); sentence mix (70% statements, 10% questions, 10% clarification and fallback prompts, 10% short phrases); sentence length (mostly 6–15 words, 3–20 overall, short turns 1–2); every phoneme at least 100 times per voice; at least 300 short-turn takes; the voice-bot cue tag set (5 emotions, 2 style tags, [breath] and [pause]); at least 150 sentences per selected emotion per product voice; the persona test (4–5 raters, highest mean wins if above 4).
- Other decisions still to settle: how an error is counted for the batch rate and what applies between 7% and 10%; master bit depth (24-bit, or 16-bit where allowed); numeric limits for signal-to-noise and loudness and whether a separate trimmed training set is needed; any difference from the AI4Bharat TTS guidelines and which applies; listener numbers and test type for audition and audit panels; who reviews each language; who owns the spelling style sheet and settles disputes; pilot size and the measures that decide full volume; consent wording and its scope for TTS training and synthetic voice use; transfer channel, folder layout and manifest fields; acceptance-criteria text for the work order.

These guidelines are a draft-stage reference for a draft package: say what the team's guidelines set, say which parts are proposed, and do not present proposed values as agreed.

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
