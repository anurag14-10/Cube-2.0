# Conventions — Cube 2.0 brain

The schema and rules for the Cube 2.0 collective brain. Written so any tool or
teammate can follow them without a particular assistant installed.
`SCHEMA.yml` is the same model in machine-readable form; `MASTERS.md` holds
every controlled vocabulary. Where this file and `SCHEMA.yml` disagree, fix one
of them — never leave both.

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

Current schema version: **1**

Every entity file carries `schema_version: N`. A file below the current version
is stale; it is migrated when touched, and in bulk when somebody asks.

### Version history

**Whoever bumps the version must add an entry describing the field-level
mapping from the previous one.** Never bump without it.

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
- **journey** — `stage`, `status` and `documentation_maturity` move
  independently. `status_reason` whenever paused or stopped. `follows_package:
  {slug, version}` is optional. `milestones` are meta-level only (RFP published,
  vendor onboarded), never tasks. `gates_passed` only when the followed package
  has gates. `outcomes[].kind` is impact or leading. Cross-journey insights
  belong in a learning or package, not here.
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
- **persona** — the frontmatter holds what Cube design reads (`cube_actions:
  [{action, use}]`, `must_solve`, `must_enable`, `must_work_within`,
  `user_story`, `confidence`); the body holds the 6Cs and the evidence gaps,
  with `[GAP]` and `[ASSUMPTION]` marked as in the source.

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

## Activity log format

One entry file per logging event at
`activities/entries/{YYYY-MM}/{YYYY-MM-DDTHHMMSSZ}-{scope}-a1.md`, holding:

```
- {YYYY-MM-DD}: [{type}] {name} — {one-line summary}
```

The monthly `activities/{YYYY-MM}.md` is generated by
`scripts/build_activity_log.py`; never edit it by hand. It records what was
*decided*, and on whose authority — git already records what changed.
