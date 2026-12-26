# Agent instructions

The contract a coding or research agent reads before acting on
ai-field-brief. This is the public-facing summary; the operating-model
detail lives at `.agents/AGENTS.md`.

## AI Brief OS: evidence-spine rules (non-negotiable)

No digest claim may be published unless it traces to one or more
verified matrix cells.

No matrix cell may be verified unless it has source references.

No action candidate may be promoted unless it has:

- source support (verified cell ids)
- action surface (from `config/action_surface_taxonomy.yaml`)
- test plan
- expected benefit
- risk
- disposition (one of `adopt_now`, `prototype`, `monitor`, `archive`,
  `reject`, `promote_to_os_candidate`)

Quality gates before publish:

- source link exists and resolves
- faithfulness pass completed for every cell that feeds the digest
- no cited cell rests only on `snippet` or `title_only` sources; after
  2026-W52 every source ref records `read_depth` (DEC-MTRX-010)
- duplicate check completed
- no forced action angle: when a source has nothing actionable, it
  belongs in Archive notes, not Top signals
- confidence label present on every digest item (`high`, `medium`,
  `low`)
- source quality score present (per `config/scoring_model.yaml`)
- profile relevance score present (per `config/profiles.yaml`)
- every watchlist item has a revisit trigger
- every Action packet has target surface, proof metric, rollback, and
  kill criterion
- every Scout radar item has an upgrade trigger and a demotion rule

The rule is recorded under DEC-MTRX-001 and lives in
`docs/MATRIX_PLANE_DESIGN.md`. Amending the rule requires a new DEC.

Per DEC-CDCP-020 + DEC-MTRX-007 (this DEC), every Top Signal in the published digest MUST carry:
- systems_map
- transferable_principle
- falsification_test
- adoption_ladder (with minimum_viable / mid_adoption / full_adoption / monitoring_signals)

These are not optional. A Top Signal without all 4 fields is not a Top
Signal; it goes in the Archive notes section. Each Top Signal also
carries a `Confidence` label, an `Evidence` line whose cell ids resolve
against sibling cell-bearing `matrix/*.yaml` files, and an action surface that
resolves against `config/action_surface_taxonomy.yaml`.

`scripts/validate_brief_fields.py` enforces all of the above from
2026-W35 forward. Issues 2026-W20 through 2026-W34 are grandfathered in
that script's `LEGACY_BRIEFS` set; the backfill is tracked under
DEC-PUB-013.

## Three-pass note system

The Matrix Plane pipeline is the join key between sources and the
digest. Each pass maps onto lenses in `config/prompt_lenses.yaml` and
is gated by a role contract under `.agents/roles/`.

- **Pass 1: Structured source note.** Extract title, source,
  source_type, published_at, url, one_sentence_gist, main_claims,
  mechanisms, implementation_details, contradictions, open_questions,
  risks, caveats, notable_terms. Lenses: `source_gist`,
  `claims_and_bets`, `mechanism_extraction`. Role:
  `science.matrix-runner`. Each cell source ref records `read_depth`:
  `full` (whole body read), `partial` (named sections read), `snippet`
  (a search excerpt or third-party abstract) or `title_only`. A source
  whose body could not be fetched stays at `snippet` or `title_only` and
  does not produce a finding on its own.
- **Pass 2: Faithfulness audit.** For every Pass 1 cell, run the
  seven-question check in `prompts/cell_faithfulness.md`: unsupported
  claim, overstated certainty, missing caveat, invented consensus,
  wrong source span, too generic, action recommendation not supported
  by the source. Verdicts: `PASS`, `PATCH_CELL`, `FAIL_CELL`. Role:
  `science.cell-verifier`.
- **Pass 3: Action extraction.** Produce reusable patterns plus
  action candidates with action_type, surface, proposed_action,
  test_plan, success_metric, risk, effort, confidence, disposition.
  Lenses: `reusable_pattern`, `adoption_action`, `risk_and_caveats`.
  Role: `science.matrix-synthesis-editor`.
- **Pass 4: Systems synthesis.** For each Top Signal that promoted
  past the Pass 3 scoring gate, run the three Pass 4 lenses on the
  pick and construct the adoption ladder at synthesis time. Lenses:
  `systems_thinking`, `transferable_principle`, `falsification_test`.
  Synthesis-time construct: `adoption_ladder` (minimum_viable,
  mid_adoption, full_adoption, monitoring_signals). Role:
  `science.matrix-synthesis-editor`. Recorded under DEC-MTRX-007 and
  DEC-CDCP-020.

## Scoring model

Defined in `config/scoring_model.yaml`. Every source item that
survives triage is scored on three axes (source_quality,
profile_relevance, actionability) with four penalties subtracted.
Final score gates promotion:

- `final_score >= 12`: eligible for Top signals
- `final_score in [9, 12)`: drops to Watchlist (with revisit trigger)
- `final_score < 9`: archived

Profile-level overrides land under `config/profiles.yaml` and are
resolved at run time.

## Frontier scout lane

The `frontier-scout` lane is for underfollowed repos, startups,
projects, changelogs, videos, podcasts, and talks that may become useful
before mainstream coverage catches up.

Do not reward obscurity by itself. A scout item needs:

- verified source link
- concrete shipped change, repo diff, working demo, talk, paper, or
  reproducible example
- named action surface
- 30-90 minute test
- proof metric
- kill criterion

Run `source_arbitrage`, `repo_project_scan`, and `action_packet` lenses
before a scout item becomes an Action packet. Items with signal but no
testable action go to Scout radar. Items with no mechanism go to Archive
notes.

## Profiles

Defined in `config/profiles.yaml`. The same corpus is scored under
multiple profiles to surface the difference. Seed profiles:

- `personal`: the user's working profile
- `broad_builder`: a generic builder profile used as a sanity check
- `frontier_scout`: early-signal profile for lesser-known tools and
  projects

A MatrixRun pins to one `profile_id` and records it in the run
record under `ops/run-records/`.

## Repo discipline

- Do not invent a source. Add a candidate to
  `sources/candidates.md`; a human promotes the entry into
  `sources/registry.yaml`.
- Voice rules in `scripts/voice_lint.py` are not optional. Every
  markdown file under the documented globs runs the lint and exits
  clean before commit. Banlist is hard-FAIL.
- The brief is the primary public artifact. The Matrix Plane outputs
  under `briefs/YYYY-WNN/matrix/` are the audit trail. Cells conform to
  `schemas/matrix_cell.schema.json`, enforced by
  `scripts/validate_matrix_cells.py`; when the enum vocabulary lacks a
  word you need, amend the schema under a DEC instead of inventing a
  value (DEC-MTRX-009).
- A force-push, history rewrite, or rollback gets an entry in
  `ops/RESET_LEDGER.md` in the same push.

## Before commit

```powershell
python scripts/voice_lint.py
python scripts/check_no_bom.py
python scripts/spec_check.py
python scripts/validate_schemas.py
python scripts/validate_registry.py
python scripts/validate_decisions.py
python scripts/validate_roles.py
python scripts/validate_tools.py
python scripts/validate_policies.py
python scripts/validate_brief_fields.py
python scripts/validate_editorial_evidence.py
python scripts/validate_matrix_cells.py
```

## Where to look

| If you want to | Read |
|---|---|
| run the weekly brief | `playbook/run-weekly-brief.md` |
| read the digest format | `templates/weekly-brief.md` |
| score a source item | `config/scoring_model.yaml` |
| score for a profile | `config/profiles.yaml` |
| pick an action surface | `config/action_surface_taxonomy.yaml` |
| inspect a matrix cell | `briefs/YYYY-WNN/matrix/` |
| read the operating-model contract | `.agents/AGENTS.md` |
| read a role contract | `.agents/roles/<id>/instructions.md` |
| audit a workflow event | `ops/event-log/YYYY-MM-DD.jsonl` |
| audit a run | `ops/run-records/<run-id>.json` |
