# Cube 2.0 brain

The collective brain behind Cube 2.0, the AI adoption companion: what adopters
must get done to realise an AI use case, how real adoptions lived those jobs,
and the packages that make them repeatable.

**The job is the core.** A use case selects its jobs; a journey records how
each was lived (job records); a package makes them repeatable (package jobs).
One job, three layers: defined, lived, made repeatable.

```
use-cases/ ──job_set──▶ jobs/ ◀──job── job-records/ ──journey──▶ journeys/ ──use_case──▶ use-cases/
                          ▲                                         │
                          └──job── package-jobs/ ──package──▶ packages/ ◀──follows_package
learnings/ ──job──▶ jobs/        organisations/, roles/, people/, personas/ support the rest
```

## Start here

| File | What it is |
|---|---|
| [`CONVENTIONS.md`](CONVENTIONS.md) | Scope, schema version and history, every type's frontmatter, rules |
| [`SCHEMA.yml`](SCHEMA.yml) | The same model, machine-readable — what the scripts check against |
| [`MASTERS.md`](MASTERS.md) | Every controlled vocabulary (stages, work areas, job types, statuses…) |
| [`SOURCES.md`](SOURCES.md), [`SOURCE-SEMANTICS.md`](SOURCE-SEMANTICS.md) | What the brain may consult, and what each source means here |
| [`INDEX.md`](INDEX.md) | Every entity, one line each — check it before creating anything |
| `jobs.md`, `journeys.md`, … | Generated index pages, one per type |

## What it holds today (2 Dec 2026)

Seeded from the Cube 2.0 brain schema doc, its schema map, the Dec 2 meeting
notes and the 6Cs persona doc:

- the **22 seed jobs**, plus two sub-jobs from the worked example;
- eight roles;
- the **four primary-user personas**: Adopter, PMU, Orchestrator, Influencer.

Then fed (2 Dec 2026) from the Low-Resource Language AI material — the
adoption package (V5 and the August rebuild), the district checklist, the
district workshop deck, EkStep's know-how and review decks, the costing
worksheet and the data-safety protocols:

- one use case, **reach people in a low-resource language through voice AI**;
- two journeys, **Nandurbar Dehwali Bhili** (with six job records) and
  **Maharashtra's ten tribal languages**;
- the **adoption package** with its three gates and 17 package jobs;
- seven emerging learnings, eight organisations, five people and twelve more
  roles.

## Checking it

```bash
pip install pyyaml
python3 scripts/validate_wiki.py . --stats     # structure, references, vocabularies, scripts/local/rules.py
python3 scripts/find_duplicates.py .            # near-duplicates before you create something
python3 scripts/sync_schema_vocab.py .          # after editing MASTERS.md
```

After a batch of changes, regenerate the derived pages:
`build_rollups.py`, `build_backlinks.py`, `build_index.py`,
`build_activity_log.py` (CI does this on every push to `main`).

`scripts/` is the company-brain-capture skill's core, vendored unmodified at the
version in `.skill-vendor.json` — never edit it in place. This brain's own
checks live in [`scripts/local/rules.py`](scripts/local/rules.py).
