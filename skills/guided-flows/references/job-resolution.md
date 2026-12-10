# Finding the relevant jobs

Step 3 of a flow, done internally. The goal: from what the person asked and
where they are, the adoption jobs that matter, how they connect, and what the
brain holds for each. Nothing here is shown as a framework to a reader in the
`plain` register.

## 1. From the question to a catalogue job

Search, in this order, and stop when one job clearly fits:

1. **Package job names and approaches.** For the package the journey follows
   (or the use case's package), read the package job names and
   `recommended_approach`: they use the words people use ("contract the
   vendor", "issue the order", "convene the community").
   The package job's `job` is the catalogue job.
2. **Job names and aliases** in `INDEX.md` and `jobs/`.
3. **Terms** (`terms/`), when the question uses an acronym or specialist word.
4. **Job records** whose `name` or `what_why` describes the same work.

Prefer the most specific job: a sub-job (with `parent`) over its parent.
Several jobs can fit (a question about starting one piece of work before
another is settled touches both jobs): keep all that do.

Most seed jobs have no description, `depends_on` or `done_when` yet. Never
fill that in: where the job file is thin, the package job is the source.

If nothing fits, the brain has no job for it: say so as a gap
(SKILL.md § 5).

## 2. Which package

- The journey's `follows_package.slug`, if it has one.
- Otherwise the package whose `use_case` is the journey's use case — as a
  suggestion only ("the draft guide for this kind of work suggests…").
- No journey in the brain: the package for the use case the companion knows,
  or that the question matches, again as a suggestion.
- Check the package's `applies_where` and `not_where` against what you know
  of their context; if it does not fit (or you cannot tell), say so.

## 3. Around the package job

For each relevant package job (`packages/<package>/package-jobs/`):

- **Before it:** its `comes_after`, and theirs one level further. These are
  dependencies: has the journey done them? Look for a job record of that job
  and its `status`, a milestone, or what the person said. A dependency whose
  state matters to the answer and is known from nowhere is a `current step`
  fact still missing: ask (SKILL.md, step 2).
- **After it:** the package jobs whose `comes_after` names it (worked out —
  never stored). That is "what comes next". Package jobs with no link
  between them can run in parallel.
- **Gates:** the package's `gates` whose `after_jobs` include it, with their
  `criteria`. In the `plain` register a gate is "the next sign-off".
- **Who does what:** the package job's `raci` is for that job only. For
  who chairs, decides or signs off something, read the role entries
  (`roles/`) and the package job that sets it up; never carry a role from
  one job's `raci` into another job or meeting.
- **Its own fields:** `time_box`, `raci` (roles), `recommended_approach`,
  `alternatives` (`approach`, `when`), `done_when`, `assets`,
  `known_risks` (`risk`, `early_sign`), `learnings`, `evidence`.

## 4. Where the journey is

Put the journey on the package's sequence from what the person said in this
conversation (the present) and from the record: `gates_passed`, job records
with `status` done or partly done, `milestones`, `stage`. The record may be
out of date: say back what it shows and let them correct it. Where the record
and what they said disagree, go with what they said and note the record may
need updating. The package's own stage of a job is a recommendation; the
journey's record is what happened.

For a health check: the package jobs before the journey's current point that
have no record and no milestone are **open questions** ("is the departmental
order issued? the brain has no record of it"), never failures. A use case's
job set is a thesis.

## 5. Lived experience and learnings

- **Job records of the same job** (or its parent or a sub-job) in every
  journey: `how_executed`, `decisions`, `alternatives`, `setbacks_fixes`,
  `assets_created`, `result`. Check each record's and its journey's
  `provenance.consent_level` before using it; none recorded means use it to
  inform, say consent is not recorded, and keep it out of anything to be
  forwarded.
- **Learnings** whose `job` is the job: `statement`, `strength`,
  `supporting_job_records`, `counter_evidence`, `context_variety`.
- **Precedents to point to:** another journey's record of the same step; the
  organisations that played a role there (from the journey's `organizations`
  edges). Point to what the brain records; never name a person to contact.

## 6. Orientation, guidance or health check

- **Orientation** — they do not know where they are or what is next: place
  them on the sequence and give the next one to three package jobs.
- **Specific guidance** — a question about one step: go deep on that package
  job and its records; only the dependencies that matter for it.
- **Health check** — "are we on track": the whole sequence up to their
  point, open questions, risks with early signs, and the evidence strength
  behind the recommendations.
