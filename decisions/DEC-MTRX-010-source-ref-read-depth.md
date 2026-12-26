---
id: DEC-MTRX-010-source-ref-read-depth
spec: specs/0012-prompt-matrix-plane/
requirement: R-MTRX-020
date: 2026-12-26
status: approved
reversible: true
decision: |
  Add an optional `read_depth` to each matrix cell source ref, with the
  values `full`, `partial`, `snippet` and `title_only`. The editorial
  evidence gate rejects a cited cell whose refs are all `snippet` or
  `title_only`, rejects an unknown value, and requires the field on every
  ref of a cited cell for issues after 2026-W52.
alternatives:
  - label: put the depth in `ref_type` or `warnings`
    rejected_because: |
      `ref_type` says how a span is located, not how much of the source
      was read. `warnings` is free text that no gate can rely on.
  - label: require the field on every issue and backfill the archive
    rejected_because: |
      The depth at which an old source was read was not recorded. Filling
      it in now would invent review history.
  - label: fail a cell that has any snippet or title ref
    rejected_because: |
      A cell read in full from one source may cite a second source seen
      only as a headline. The claim still rests on text that was read.
rationale: |
  A cell written from a search excerpt or a headline looked the same as
  one written from the full text. A typed field makes the difference
  visible to the verifier and lets a deterministic rule stop a cell that
  rests only on unread sources. Issues up to and including 2026-W52
  predate the field and keep passing unchanged.
evidence:
  - kind: doc
    ref: schemas/matrix_cell.schema.json
  - kind: doc
    ref: scripts/validate_editorial_evidence.py
  - kind: doc
    ref: prompts/cell_faithfulness.md
rollback: |
  `git revert` the commit that added this record. Cells written since then
  that carry `read_depth` must have the field removed, because the schema
  does not allow unknown source ref keys.
owner: science.cell-verifier
---

## decision

Each matrix cell source ref may record `read_depth`: `full` (the whole
body was read), `partial` (named sections were read), `snippet` (only a
search excerpt or third-party abstract was seen) or `title_only`. A cited
cell resting only on the last two fails. Issues after 2026-W52 must record
the field on every ref of a cited cell.

## alternatives

- **Reuse `ref_type` or `warnings`.** One means something else and the
  other is free text.
- **Require it everywhere and backfill.** The old depth was not recorded.
- **Fail on any unread ref.** A headline cited beside a fully read source
  does not weaken the text that was read.

## rationale

Reference integrity alone cannot tell a claim read from the source from one
read off a search result. The field is declared by the author; the gate
checks what was declared and does not verify it.

The read depth labels and the wording of the faithfulness checks are
adapted from the public repository `3orionkings/ai-product-team` (MIT,
copyright 2026 Emmanuel Benami): `agents/source-researcher.md` lines 36-40,
`agents/claim-checker.md` lines 33-38 and
`skills/aipt-method-evidence-and-lineage/SKILL.md` line 53.

## evidence

- `schemas/matrix_cell.schema.json`
- `scripts/validate_editorial_evidence.py`
- `prompts/cell_faithfulness.md`

## rollback

Revert the commit, then remove `read_depth` from any cell written after it.
