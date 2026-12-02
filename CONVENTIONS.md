# Conventions — Cube 2.0 brain

The schema and rules for the Cube 2.0 collective brain. Written so any tool or
teammate can follow them without a particular assistant installed.
`SCHEMA.yml` is the same model in machine-readable form; `MASTERS.md` holds
every controlled vocabulary. Where this file and `SCHEMA.yml` disagree, fix one
of them — never leave both.

This file covers two things: how knowledge is **written** to the brain (most
sections below), and how Cube **answers** from it (see
[Answering from the brain](#answering-from-the-brain)).

## Scope

This brain holds what Cube 2.0, the AI adoption companion, knows about adopting
AI for public good: the catalogue of **jobs** an adopter must get done, the
**use cases** that select them, the **journeys** in which real adopters lived
them (job records, outcomes, insights), the **packages** that make them
repeatable (package jobs, gates, assets, conditions), the **learnings** drawn
across journeys, the organisations, roles and people taking part, and the
**personas** Cube is designed for. It is the brain Cube reads to know, clarify,
do, review, guide and connect.

It does not hold: Cube's own code, routes, tables or
infrastructure; the product and DPG catalogue (capabilities, licences,
copyright); a PMU's task-level project tracking (Cube records meta-level
milestones and dates to learn, not to manage); commercial terms; or anything
personal about people beyond the role they held.

## Schema version

Current schema version: **2**

Every entity file carries `schema_version: N`. A file below the current version
is stale; it is migrated when touched, and in bulk when somebody asks.

### Version history

**Whoever bumps the version must add an entry describing the field-level
mapping from the previous one.** Never bump without it.

- **v2** (2026-12-02): Fields that let Cube answer per persona and at the right
  depth. All additions; nothing renamed or removed, so a v1 file migrates by
  adding the new fields when touched.
  - `journey.summary` (new, str): one plain sentence saying what was
    implemented. The first thing a first-level answer says. v1 journeys: blank
    until written; never generated from `name` alone.
  - `persona.answer_register` (new, str, Master 26): `plain`, `working` or
    `expert`. v1 personas: Influencer → `plain`, Adopter → `plain`, PMU →
    `working`, Orchestrator → `expert`.
  - `persona.avoid_terms` (new, list): framework terms Cube must not use with
    this persona; the plain-language versions live in the
    [term table](#plain-language-versions-of-framework-terms).
  - `persona.typical_roles` (existing in v1 `SCHEMA.yml`, now expected on every
    persona): role slugs that usually indicate this persona, so Cube can infer
    who it is talking to.
  - Master 12 gains `programme management unit` so a PMU can be recorded on a
    journey edge.
- **v1** (2026-12-02): Initial schema — the jobs model: jobs, use cases,
  journeys, job records, packages, package jobs, learnings, organisations,
  roles, people and personas. A gap is a job in a use case's `job_set` with no
  job record in a journey — a prompt, not a failure.

Retire a field over two versions — keep it as an alias, remove it once nothing
reads it.

## Entity types

| Folder | Type | What one entry is |
|---|---|---|
| `jobs/` | `job` | A job, defined once in the shared catalogue. Top-level = seed job; sub-job has a `parent` |
| `use-cases/` | `use_case` | A problem adopters solve with AI, and the job set thought to matter for it |
| `journeys/` | `journey` | One real adoption against a use case |
| `job-records/` | `job_record` | A job as lived in one journey |
| `packages/` | `package` | An executable, opinionated playbook for one use case |
| `package-jobs/` | `package_job` | A job as a package recommends it be executed |
| `learnings/` | `learning` | A pattern across journeys for one job, with its strength |
| `organisations/` | `organisation` | A body taking part in a journey or owning a package |
| `roles/` | `role` | A post or function work is recorded against |
| `people/` | `person` | A named individual holding a role for a period |
| `personas/` | `persona` | A primary user of Cube 2.0, in 6Cs form |
| `activities/` | — | The activity log (entry files + generated monthly digests) |

**One job, three layers.** A job record and a package job each *extend* a job:
they point at it with `job:` and add their own fields. They never change the
job. Defined (job) → lived (job record) → made repeatable (package job).

A `staging/` folder on per-person branches holds things noticed but not yet
approved. It is not part of this schema.

## Slugs and IDs

The file name is the slug, and the slug is the stable ID: lowercase, hyphenated,
derived from the name at creation and never renamed afterwards (retire with
`superseded_by` instead). A Cube ID reads `<folder>/<slug>`, e.g.
`jobs/set-up-the-review-chain`.

- A package job's slug is `<package-slug>--<job-slug>`.
- A job record's slug is `<journey-slug>--<job-slug>`; add `-2`, `-3` if a
  journey did the same job more than once.

Frontmatter references other entities by bare slug; body prose links by
relative path (`[Get the data right](../jobs/get-the-data-right.md)`).

## References run one way

| Stored on | Field | Points at | Not stored on the other side |
|---|---|---|---|
| journey | `use_case` | use case | use case does not list its journeys |
| package | `use_case` | use case | use case does not list its packages |
| journey | `follows_package` | package | package does not list adopters following it |
| job record | `journey`, `job`, `package_job` | journey, job, package job | journey does not list its job records |
| package job | `package`, `job` | package, job | package does not list its jobs |
| learning | `job`, `supporting_journeys` | job, journeys | |
| persona | `typical_roles` | roles | role does not list its personas |

`build_backlinks.py` derives the reverse lists into each page's `## Related`
section. Two pairs are deliberately stored both ways because the schema names
both: a job's `depends_on` / `feeds_into`, and a package job's `comes_after` /
`comes_before`. They must agree; `scripts/local/rules.py` warns when one side
is missing.

**Every slug in a reference field must be a file that exists after the commit.**
Create the entity in the same commit, or leave the name in body prose.

## Unknowns: blank versus `not documented`

- **Blank** (field absent): not yet considered.
- **`not documented`**: someone looked and the source is silent. It satisfies a
  required field, passes vocabulary checks and is never a dangling reference.

Never fill either with a plausible guess. The empty fields are themselves a
finding: dates, effort, outcomes and users reached are what adoption records
most often leave out.

## Time

Every record keeps when something *happened* apart from when it was
*recorded*. A journey logged today about work done in 2025 must not look as if
it started today.

| Field | Means |
|---|---|
| `start_date`, `end_date`, `stage_history[].started/ended`, `milestones[].date`, `gates_passed[].date`, `decisions[].date`, `outcomes[].baseline_date`, `measurements[].date`, `first_seen`, `last_confirmed`, `published`, `created` | When it happened |
| `logged_on` | When this entry was added to the brain. Bookkeeping only |
| `last_updated` | When it was last touched. Bookkeeping only |
| `last_reviewed`, `next_review` | When a person last confirmed it is still true, and when they should next |
| `provenance.contributed_on`, `consent_given_on`, `consent_expires` | When it was shared, and for how long consent holds |

Dates are `YYYY-MM-DD`; `YYYY-MM` or `YYYY` where only that much is known.

## Edges

A reference that carries a role is a list of mappings:

```yaml
organisations:
  - slug: district-administration-nandurbar
    roles: [adopter]
  - slug: karya
    roles: [technology partner]
    note: data collection
raci:
  - slug: nodal-officer
    roles: [accountable]
```

Roles on `journeys.organisations` come from Master 12; on `raci` and `actors`
from Master 18.

## Shared shapes

**Condition** — a typed fact a package or job record can test against a
journey's context, so Cube checks fit instead of asking an adopter to judge
prose:

```yaml
applies_when:
  - { field: adopter_type, operator: "=", value: government }
  - { field: speakers, operator: ">", value: 300000 }
```

`operator` is from Master 25. `field` should name a context field (below);
where a condition needs a fact the context does not hold yet, write it anyway
and keep the prose in the body — those are the context fields to add next.

**Asset** — `{ title, kind, link }`, `kind` from Master 21.

**Provenance** (Cube's consent record, on journeys and job records):

```yaml
provenance:
  contributor: ekstep-foundation        # organisation or person slug, or a name
  source: interview with the Voice and Language AI lead; eight field interviews; the district handbook
  contributed_on: 2026-08-31
  approved_by: not documented
  consent_level: collective             # Master 16
  consent_given_on: not documented
  consent_expires: not documented
```

**Sources** (the brain's own record of where an entry's content came from, on
every entity) — `method` is one of `queried`, `stated`, `derived`, `document`,
`public`; `source` is a `SOURCES.md` id:

```yaml
sources:
  - { source: cube_design_docs, method: document, date: 2026-12-02, ref: "Cube 2.0 brain schema, worked example" }
```

## Journey context

Structured so Cube can match on it and package conditions can test it. Any field
may be `not documented`.

```yaml
context:
  place:          { country, state, district, geography_type }          # Master 15
  people:         { segment, number_to_reach, languages: [], literacy, digital_access }
  adopter:        { adopter_type, level, team_size, technical_capacity } # Masters 13, 14, 23
  infrastructure: { channels: [], connectivity, systems_used: [] }      # Master 24
  regulation:     { data_protection, procurement, sector_rules }
  scale:          { target_users, users_reached: { value, date } }
  resources:      { budget_band, funding_sources: [], time_available }
```

A number without a date goes stale silently: `users_reached` always carries
one.

## Frontmatter by type

Common to every type: `name`, `type`, `schema_version` (all required),
`aliases`, `logged_on`, `last_updated`, `sources`. `SCHEMA.yml` has each type's
full field list with its vocabulary and reference declarations; what needs
saying beyond it:

- **job** — `parent` blank means top-level. `stages: [{stage, weight}]`.
  `job_types`: exactly one on a sub-job. `done_when: [{stage, check}]` — tests
  Cube can check, per stage where they differ. `raci` names roles, never
  people. `seed: true` on the 22 seed jobs. `state` changes only through review.
- **use_case** — `job_set` is a working thesis that prompts, never requires.
  `jobs_left_out: [{slug, note}]` records jobs considered and left out, and why.
  `change_history: [{date, change, proposed_by, approved_by}]` replaces a named
  steward: changes are proposed and approved, with history. Country-agnostic.
- **journey** — `summary` is one plain sentence saying what was implemented,
  written so an Influencer could read it: no framework terms, no IDs (e.g.
  "A voice advisory service that answers farmers' questions in Dehwali
  Bhili"). Leave it blank rather than restating `name`. `stage`, `status` and
  `documentation_maturity` move independently. `status_reason` whenever paused
  or stopped. `follows_package: {slug, version}` is optional. `milestones` are
  meta-level only (RFP published, vendor onboarded), never tasks.
  `gates_passed` only when the followed package has gates. `outcomes[].kind` is
  impact or leading. Cross-journey insights belong in a learning or package,
  not here.
- **job_record** — `job` is the most specific catalogue job that fits; if the
  catalogue lacks one, create the job (as a draft sub-job) in the same commit.
  `decisions: [{choice, reason, by_role, date}]`. `actors` is the RACI as it
  actually happened, by role; parties that are organisations rather than roles
  go in prose.
- **package** — one use case per package. `gates: [{id, name, after_jobs,
  criteria}]` are optional, non-blocking, self-declared checkpoints.
  Recommended timelines only; `published` is the only absolute date.
- **package_job** — sequence is a graph: `comes_after` / `comes_before`, any
  number each way; jobs with no link between them can run in parallel.
  `time_box: {duration, starts}`. `learnings` cite learning records;
  `evidence` cites job records.
- **learning** — `strength` from Master 11; `context_variety` says how varied
  the supporting settings are, in words. Who approves a learning before Cube
  cites it is an open question; `approved_by` holds the answer when there is
  one.
- **organisation** — no role here; roles live on journey edges. `org_type`
  from Master 13 only where a source says so.
- **role / person** — a person holds a role for a period:
  `roles: [{slug, organisation, journey, from, to}]`. Professional only.
- **persona** — the frontmatter holds what Cube design and Cube's answers
  read: `summary`, `confidence` (Master 20), `typical_roles` (role slugs),
  `cube_actions: [{action, use}]` (Master 17), `likely_surface`,
  `answer_register` (Master 26), `avoid_terms`, `must_solve`, `must_enable`,
  `must_work_within`, `user_story`. The body holds the 6Cs and the evidence
  gaps, with `[GAP]` and `[ASSUMPTION]` marked as in the source.

## Answering from the brain

How Cube turns what is in this brain into an answer. Three rules, applied in
order: **depth** (how much to say), **register** (how to say it, per persona),
and **citation** (what may be said at all). The persona changes the wording,
never the facts or the depth.

### 1. Depth: answer the question asked

**First-level exploration questions** — "what has been done on X", "who has
tried Y", "show me voice AI in Maharashtra", "are there examples of Z" — get a
concise, factual answer that helps the user discover relevant implementations
and understand the basic context of each. For each matching journey, give only
the following, where available:

| Say | Taken from |
|---|---|
| What was implemented | journey `summary`; use case `name` |
| Problem addressed | use case `problem` |
| Target users | use case `people_served`; `context.people` (segment, languages) |
| Geography | `context.place` (district, state, country, geography type) |
| Deployment status | journey `stage` and `status`; `context.scale.users_reached` with its date |
| Other relevant context | adopter and main partners (from `organisations` edges), sector, `start_date` |

**Do not proactively provide** deeper analysis: comparisons, similarities,
differences, patterns, implementation models, key learnings, insights, or
detailed explanations of how something was implemented (`how_executed`,
`decisions`, `setbacks_fixes`, package jobs, costs). The user explores these
through subsequent questions.

- **Missing fields:** leave out a field that is blank or `not documented`
  rather than printing "not documented" for it. Only when deployment status or
  geography is missing, say in a few words that it is not recorded. Never fill
  a gap with a guess (rule 1 below).
- **Many matches:** list each journey in a few lines, the most recently
  updated first. Do not group, rank or compare them — grouping is analysis.
- **No matches:** say so plainly, and name the nearest use case if there is
  one; do not stretch an unrelated journey to fit.
- **Follow-up questions** open only what they ask for. "How did Nandurbar
  collect the data?" gets the relevant job records for that journey — not its
  learnings, its package or a comparison with other districts, unless asked.
- **Questions that ask for analysis** ("compare", "what's common", "what
  worked", "how should we do it") get it directly, still under rules 2 and 3.
- *Open:* whether a first-level answer may end with one line naming what the
  user can ask next (e.g. "Ask how it was done or what was learnt"). Until
  decided, do not add it.

### 2. Register: answer as per the persona

Each persona's `answer_register` (Master 26) sets how the answer is worded:

| Persona | `answer_register` | How it reads | A journey at stage Pilot, status active |
|---|---|---|---|
| Influencer | `plain` | Everyday words; no framework terms, IDs or acronyms; short enough to forward; in the regional language when asked | "Being tried in one district, still running" |
| Adopter | `plain` | Plain and decision-oriented; what it means for their department | "A pilot in Nandurbar district, still running" |
| PMU | `working` | Framework terms allowed; names assets and documents they can use | "Stage Pilot, active" |
| Orchestrator | `expert` | Full precision: Cube IDs, evidence strength, documentation maturity, sources | "`journeys/nandurbar-dehwali-bhili` — Pilot, active; documentation maturity growing" |

**Which persona.** Infer it from the user's role (matched against each
persona's `typical_roles`) or, failing that, from how they ask. If it is still
unclear, answer in the `plain` register. Do not ask the user to choose a
persona.

**Avoid terms.** In the `plain` register, never use a persona's
`avoid_terms`; use the plain version below instead.

#### Plain-language versions of framework terms

| Framework term | Say instead (`plain`) |
|---|---|
| Stage Explore | being looked into |
| Stage Define | being planned |
| Stage Pilot | being tried in one place |
| Stage Scale | being rolled out widely |
| Status active / paused / completed / stopped | still running / on hold / finished / stopped |
| Journey | example, or project |
| Use case | problem it solves |
| Job, job record | step, what they did |
| Package | step-by-step guide |
| Work area, job type, gate, RACI | leave out |
| Documentation maturity | leave out |

### 3. Citation: what may be said at all

These hold at every depth and in every register. They gather the "may not be
cited as" rules from `SCHEMA.yml`'s descriptions:

- **Consent first.** Show a journey or job record only if its
  `provenance.consent_level` allows sharing with this user. No recorded consent
  level means not cleared beyond the contributor (rule 8).
- **Every number has a date.** "About 12,000 farmers reached (March 2026)",
  never a bare figure.
- **An active journey's outcomes are interim**, and are described as such.
- **A draft package, or one resting on a single journey, is a hypothesis.**
- **A learning is cited with its strength** and its supporting journeys; an
  `emerging` learning is never stated as established practice.
- **A use case's job set is a thesis**, never a checklist an adopter failed.
- **A persona is a design hypothesis**, never research findings about real
  people.
- **Commercial terms and personal information are out of scope** and are not
  answered from this brain.

## Rules

1. **Blank beats plausible.** A gap can be filled later; a confident guess is
   never questioned again.
2. **Read before writing.** Never overwrite a file you have not read.
3. **One commit per logging event**; schema changes and data changes in
   separate commits.
4. **Never commit** credentials, tokens or keys.
5. **No sensitive personal information.** `people/` covers role and involvement
   only.
6. **Prefer merging to duplicating.** Check `INDEX.md` and run
   `scripts/find_duplicates.py` before creating anything. Near-duplicate use
   cases are the known risk: who decides two journeys share a use case is still
   open.
7. **Don't invent vocabulary.** Propose a `MASTERS.md` addition instead.
8. **Absence is not permission.** No recorded consent level means not cleared
   to share beyond the contributor.
9. **Every activity** — a capture, a decision, a stage change — gets one
   activity entry in the same commit.
10. **Answer at the depth asked.** First-level questions get the facts in
    [Answering from the brain](#answering-from-the-brain), worded for the
    persona; deeper analysis only when asked.

## Activity log format

One entry file per logging event at
`activities/entries/{YYYY-MM}/{YYYY-MM-DDTHHMMSSZ}-{scope}-a1.md`, holding:

```
- {YYYY-MM-DD}: [{type}] {name} — {one-line summary}
```

The monthly `activities/{YYYY-MM}.md` is generated by
`scripts/build_activity_log.py`; never edit it by hand. It records what was
*decided*, and on whose authority — git already records what changed.
