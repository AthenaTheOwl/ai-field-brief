# Changelog

All notable changes to ai-field-brief get an entry here. New entries
go at the top.

## [Unreleased]

### December 25, 2026

- Published W52, covering December 19 through 25, in the full format: six signals, 24 evidence cells and all ten sections. It leads with METR's count of planted attacks that reached a human reviewer in Anthropic's production monitoring.

### December 22, 2026

- Replaced dashes used as all-purpose punctuation across the published issues and supporting documents. No claim, figure, quotation or link target changed; the review note is `ops/editorial-reviews/2026-12-22.md`.

### December 20, 2026

- Published W51 with a replay of the paper’s Table 2 and a dated notebook on December 10–11 and 19–20.
- Open a citation group on an issue page to read evidence, source locators and links. Relative file links now point to the repository.

### December 9, 2026

- Published W50, covering December 5 through 9, in the full format: six signals, 24 evidence cells and all ten sections. It leads with an arXiv study in which a coding agent broke an owner's rule still in its input in about a third of runs. December 10 and 11 are not covered.
- Reread the five December 8 issues against their sources. Four sentences in W46, W47 and W48 said more than the source or credited the wrong party; each is corrected with the smallest supported edit. The [review note](ops/editorial-reviews/2026-12-09.md) lists them.

### December 8, 2026

- Published the five Friday issues from November 6 through December 4. The November 13 issue draws on seven daily briefs and dated public research. A separate weekly digest for that date could not be located.
- The December 4 issue traces two costs that disappear inside a turn count or an eight-hour shift. Each issue links the evidence, source dates and proposed tests behind its conclusions.

### W43 and W44 issues

- Add W43 (October 19–23, five signals, 18 cells) and W44 (October 24–30, six signals, 24 cells).
  Discovery dated every digest lead by its own primary; 114 of 176 leads fell outside their window.
  An independent skeptic re-opened 46 primaries and corrected nine claims, including W43's
  original title figure, which an August report had already published. All 109 quoted spans
  verified verbatim against live sources.

### Archive evidence and voice review (spec 0007)

- Review all 23 canonical issues, W20–W42, against their source support
  and keep the brief's dry builder voice. Correct attribution, units,
  denominators, proposed tests and claims that outran their evidence.
- Add the writing forms' reasoning checks to the voice notes, eighteen
  existing prompts, template and weekly playbook. The brief keeps its
  own cadence and format.
- Backfill missing evidence with dated current reviews and keep the old
  run records. DEC-PUB-015 adds a reference-integrity gate for the whole
  canonical archive, with negative regression tests in CI.

### Weekly coverage and W42 review copy (spec 0007)

- Add the October 18 W42 catch-up with four signals, 36 evidence cells,
  action scores and a same-author faithfulness report. The source check
  covers twenty public surfaces. Independent factual review passed; the
  issue was published from ee1c813 on 2026-10-19 UTC after CI passed.
- Detect older missing weeks even when the newest issue is fresh, reject
  future through-dates, and emit JSON coverage against the Friday deadline.
  DEC-PUB-014 records the change; CI runs the cadence regression cases.
- Coverage keeps the cadence window's slip-week: a due week stays
  pending until more than the cadence window (default 8 days) has passed
  since the Sunday before it, so a week due Friday 2026-10-23 is missing
  from Tuesday 2026-10-27. A week before a later issue is missing at
  once. The freshness check is unchanged and still fails the gate one
  day past the window after the newest through-date: the Sunday nine
  days later for an issue through Friday.

### Phase 2 - source registry + ingestion (spec 0002)

- `specs/0002-source-registry/` ledger lands with R-SRC-001..016 traced.
- `packages/sources` ships the connector contract, registry, URL
  canonicalization, content hashing, four full connectors (`rss`,
  `podcast-rss`, `article-url`, `github-releases`), and registered
  stubs for the remaining source types.
- `packages/db` ships `sources` and `source_reliability_history` tables,
  tenant-scoped source query helpers, and a seed loader for
  `sources/registry.yaml`.
- R-SRC-001..016 now have DEC coverage and owner roles in traceability.
- HTTP fetch, Inngest runner logic, OAuth connectors, CRUD UI, and
  reliability writes stay deferred to their owning specs.

### Phase 1 - foundation (spec 0001)

- `specs/0001-foundation/` ledger lands with R-FND-001..014 traced.
- `packages/db` ships Drizzle schema (identity, workspaces, audit,
  api_keys), Neon HTTP client, zod env validation, and tenant-scoped
  query helpers with a vitest belt-and-suspenders test for missing
  `workspaceId`.
- `apps/web` ships a Next.js 15 App Router scaffold with Clerk
  middleware (no live keys), zod env validation, `/api/healthz` and
  `/api/readyz` route handlers, and a server-rendered landing page.
- `pnpm install` from repo root resolves all 5 workspace packages.
- pgvector is deferred to spec 0005; Stripe billing to spec 0011;
  Inngest workflow tables to spec 0003.

### Phase 0 - bootstrap

- Specs scaffold under `specs/0000-bootstrap/` (7 R-BOOT-* requirements).
- Monorepo skeleton: pnpm workspaces, Turborepo, TypeScript strict baseline.
- Gate scripts: `scripts/spec_check.py`, `scripts/voice_lint.py`,
  `scripts/validate_schemas.py`, `scripts/validate_registry.py`.
- CI workflow (`.github/workflows/ci.yml`) wired to run every gate on PR.
- Apache-2.0 LICENSE; CC BY 4.0 reserved for published content via sibling
  content-mirror repo.
- `.env.example` documents every env var the v3 plan calls for.
