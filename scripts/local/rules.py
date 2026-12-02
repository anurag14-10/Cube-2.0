"""Cube 2.0 brain checks the declarative rules engine cannot express.

Loaded by scripts/validate_wiki.py, which calls check(wiki) and reports what it
returns in the same run. Everything here reaches INSIDE a value: a stage weight
in a list of mappings, a field in a journey's context, an operator in a
condition, the two halves of a sequence link. Top-level vocabularies,
references and required fields are SCHEMA.yml's job, not this file's.

Returns (severity, code, path, message) tuples; severity is "error" or "warn".
"""

from __future__ import annotations

import re

DATE = re.compile(r"^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$")

# Fields that hold a date wherever they appear, at any depth.
DATE_KEYS = {
    "start_date", "end_date", "started", "ended", "date", "baseline_date",
    "first_seen", "last_confirmed", "published", "created", "last_reviewed",
    "next_review", "logged_on", "last_updated", "contributed_on",
    "consent_given_on", "consent_expires", "superseded_on", "from", "to",
}

# (folder, path to a list of mappings or a mapping, key, master)
NESTED_VOCAB = [
    ("jobs", "stages", "stage", "1"),
    ("jobs", "stages", "weight", "4"),
    ("jobs", "done_when", "stage", "1"),
    ("jobs", "reusable_assets", "kind", "21"),
    ("journeys", "stage_history", "stage", "1"),
    ("journeys", "outcomes", "kind", "22"),
    ("journeys", "context.place", "geography_type", "15"),
    ("journeys", "context.adopter", "adopter_type", "13"),
    ("journeys", "context.adopter", "level", "14"),
    ("journeys", "context.adopter", "technical_capacity", "23"),
    ("journeys", "context.infrastructure", "channels", "24"),
    ("journeys", "provenance", "consent_level", "16"),
    ("job-records", "assets_created", "kind", "21"),
    ("job-records", "provenance", "consent_level", "16"),
    ("job-records", "applies_when", "operator", "25"),
    ("job-records", "fails_when", "operator", "25"),
    ("packages", "assets", "kind", "21"),
    ("packages", "applies_where", "operator", "25"),
    ("packages", "not_where", "operator", "25"),
    ("package-jobs", "assets", "kind", "21"),
    ("package-jobs", "applies_when", "operator", "25"),
    ("personas", "cube_actions", "action", "17"),
]

# Links the schema stores in both directions; each side must name the other.
SYMMETRIC = [
    ("jobs", "depends_on", "feeds_into"),
    ("package-jobs", "comes_after", "comes_before"),
]


def _sentinel(wiki) -> str:
    return wiki.model.unknown_sentinel or ""


def _at(fm: dict, path: str):
    value = fm
    for part in path.split("."):
        if not isinstance(value, dict):
            return None
        value = value.get(part)
    return value


def _entries(value) -> list[dict]:
    if isinstance(value, dict):
        return [value]
    if isinstance(value, list):
        return [v for v in value if isinstance(v, dict)]
    return []


def _walk(value, prefix=""):
    if isinstance(value, dict):
        for k, v in value.items():
            yield from _walk(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _walk(v, f"{prefix}[{i}]")
    else:
        yield prefix, value


def _rel(wiki, entity) -> str:
    return str(entity.path.relative_to(wiki.root))


def check(wiki):
    out = []
    sentinel = _sentinel(wiki)
    vocab = wiki.vocabularies
    ents = {k: e for k, e in wiki.entities.items() if not e.broken}

    for (folder, slug), e in sorted(ents.items()):
        fm, rel = e.frontmatter, _rel(wiki, e)

        # Nested vocabularies.
        for f, path, key, master in NESTED_VOCAB:
            if f != folder:
                continue
            allowed = vocab.get(master) or set()
            for entry in _entries(_at(fm, path)):
                values = entry.get(key)
                for v in values if isinstance(values, list) else [values]:
                    if v in (None, "") or v == sentinel:
                        continue
                    if str(v) not in allowed:
                        out.append(("warn", "nested-vocabulary-violation", rel,
                                    f"`{path}.{key}: {v}` is not in MASTERS.md master {master}"))

        # Dates, anywhere in the frontmatter.
        for where, v in _walk(fm):
            leaf = re.sub(r"\[\d+\]$", "", where).rsplit(".", 1)[-1]
            if leaf in DATE_KEYS and v not in (None, "") and str(v) != sentinel:
                if not DATE.match(str(v)):
                    out.append(("warn", "unreadable-date", rel,
                                f"`{where}: {v}` is not YYYY, YYYY-MM or YYYY-MM-DD"))

        # A sub-job does exactly one kind of work.
        if folder == "jobs":
            parent = fm.get("parent")
            types = fm.get("job_types") or []
            if parent and parent != sentinel and isinstance(types, list) and len(types) > 1:
                out.append(("warn", "sub-job-multiple-types", rel,
                            f"a sub-job takes exactly one job type; has {', '.join(map(str, types))}"))

        # A record of a package job must belong to the package its journey follows.
        if folder == "job-records" and fm.get("package_job"):
            pj = ents.get(("package-jobs", str(fm["package_job"])))
            jr = ents.get(("journeys", str(fm.get("journey") or "")))
            followed = _at(jr.frontmatter, "follows_package.slug") if jr else None
            if pj and jr and followed and pj.frontmatter.get("package") != followed:
                out.append(("warn", "package-job-outside-followed-package", rel,
                            f"package job `{fm['package_job']}` is from "
                            f"`{pj.frontmatter.get('package')}`, but the journey follows `{followed}`"))
            if pj and pj.frontmatter.get("job") != fm.get("job"):
                out.append(("warn", "package-job-different-job", rel,
                            f"records job `{fm.get('job')}` but its package job is for "
                            f"`{pj.frontmatter.get('job')}`"))

        # A package's gates may only sit after its own package jobs.
        if folder == "packages":
            for gate in _entries(fm.get("gates")):
                after_jobs = gate.get("after_jobs")
                if not isinstance(after_jobs, list):
                    continue  # blank, or the unknown sentinel
                for after in after_jobs:
                    pj = ents.get(("package-jobs", str(after)))
                    if pj is None:
                        out.append(("error", "gate-after-unknown-job", rel,
                                    f"gate `{gate.get('id')}` sits after `{after}`, which is not a package job"))
                    elif pj.frontmatter.get("package") != slug:
                        out.append(("warn", "gate-after-foreign-job", rel,
                                    f"gate `{gate.get('id')}` sits after `{after}`, from another package"))

        # A package job's sequence stays inside its package.
        if folder == "package-jobs":
            for field in ("comes_after", "comes_before"):
                for other in fm.get(field) or []:
                    pj = ents.get(("package-jobs", str(other)))
                    if pj and pj.frontmatter.get("package") != fm.get("package"):
                        out.append(("warn", "sequence-crosses-packages", rel,
                                    f"`{field}` names `{other}`, from another package"))

    # Both halves of a two-way link.
    for folder, a, b in SYMMETRIC:
        for (f, slug), e in sorted(ents.items()):
            if f != folder:
                continue
            for field, mirror in ((a, b), (b, a)):
                for other in e.frontmatter.get(field) or []:
                    target = ents.get((folder, str(other)))
                    if target and slug not in (target.frontmatter.get(mirror) or []):
                        out.append(("warn", "one-sided-link", _rel(wiki, e),
                                    f"`{field}` names `{other}`, whose `{mirror}` does not name `{slug}`"))
    return out
