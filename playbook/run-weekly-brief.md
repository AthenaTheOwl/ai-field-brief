# playbook: run a weekly brief

The operating contract for a Claude or Codex agent running the manual
weekly pass. Read this top-to-bottom before starting.

## Inputs

- `sources/registry.yaml`: the active source list.
- `templates/weekly-brief.md`: the Brief OS digest format.
- `config/profiles.yaml`: profile registry; pin the run to one.
- `config/scoring_model.yaml`: three-axis score plus penalties; gates
  promotion to Top signals / Watchlist / Archive.
- `config/action_surface_taxonomy.yaml`: canonical action surfaces;
  every action candidate cites one.
- `config/prompt_lenses.yaml`: Pass 1 / Pass 2 / Pass 3 lens map.
- `sources/scout-radar.md`: frontier-scout promotion rules and
  runtime/framework watch lanes.
- `briefs/INDEX.md`: index of past briefs.
- Last 2 brief markdown files under `briefs/YYYY-WNN/` for continuity.
- `scripts/voice_lint.py`: voice rules the brief must pass.
- `AGENTS.md`: evidence-spine rules and quality gates.
- `VOICE.md` and `prompts/editorial_contract.md`: the author's voice
  and the evidence/reasoning checks shared by the lenses.

## Steps

1. **Determine ISO week.** Today's date, ISO 8601 calendar. Folder is
   `briefs/YYYY-WNN/`. If the folder exists, halt and ask the human
   whether to overwrite or append.

   An explicit request to revise existing issues authorises that revision.
   Treat it as an editorial pass: preserve the issue's date and scope,
   compare against the original, and record corrections in a new review
   note. Keep original run and event records intact.

   Start with `python scripts/cadence_check.py --today YYYY-MM-DD --json`.
   It reports missing canonical issues from the first issue through the
   most recent Friday, so a fresh issue cannot hide an older gap. A due
   week is listed as pending until more than the cadence window (default
   8 days) has passed since the Sunday before it, then as missing; a week
   before a later issue is missing at once. Pending does not keep the
   gate green: the freshness check still fails once the newest
   `through_date` is more than the window old, which for a Friday-through
   issue is the Sunday nine days later. A folder needs both `brief.md`
   and `meta.yaml` to count. Record deliberate misses
   in `briefs/SKIPS.yaml`; naming an old published week does not waive
   future freshness. A catch-up keeps its actual generation date and
   describes its real sweep scope.

2. **Sweep sources.** For each `status: active` source in
   `sources/registry.yaml`, fetch the homepage / archive / RSS surface
   and capture posts published since the previous brief's
   `meta.yaml.through_date` (or the last 7 days if this is the first
   run). Some sources will 403 or rate-limit; record the failure in
   `meta.yaml` and continue. Do not block on a single source.

   Always run a framework-runtime scout pass. At minimum check the
   active registry entries for LangChain Blog, LangGraph, LangSmith,
   OpenAI Agents SDK, Google ADK, Google Developers AI Blog, AWS
   Bedrock AgentCore, Strands Agents, the MCP spec, Cloudflare Agents,
   LlamaIndex, CrewAI, E2B, Braintrust, Langfuse, and AgentOps. For each
   candidate, record which runtime primitive changed: execution,
   memory, identity, tool gateway, observability, artifact store, eval
   gate, stop rule, human approval, or sandbox grant. If fewer than five
   primary links survive this pass, say so in `meta.yaml`; do not pad
   the issue with secondary summaries.

3. **Triage.** For each captured item, decide:
   - Include in *This week*: material change, substantive piece,
     primary-source signal.
   - Mention in *Worth your time*, useful but not the week's pattern.
   - Note for the *Watchlist*: open question worth tracking.
   - Drop: not worth the reader's attention.

   The rubric is informal in v1; spec 0005 (R-EXT) lands the scored
   version.

4. **Matrix cell production (Pass 1: Structured source note).**
   For each captured source item that survived triage, apply every
   `required: true` lens from `config/prompt_lenses.yaml` (and any
   optional lens the profile selects) to produce one matrix cell per
   source-item-lens pair. Pass 1 lenses: `source_gist`,
   `claims_and_bets`, `mechanism_extraction`. Each cell records:
   source-item id, lens id, extraction mode, answer text, source
   refs (every claim cites a span), confidence (`high`/`medium`/
   `low`), and `faithfulness_status: not_checked`. Each source ref also
   records `read_depth`: `full` (whole body read), `partial` (named
   sections read), `snippet` (a search excerpt or third-party abstract)
   or `title_only`. A source whose body could not be fetched stays at
   `snippet` or `title_only` and does not produce a finding on its own.
   Cells land in the run-evidence path so the brief generation can
   reference them later. The cell shape matches `schemas/matrix_cell.schema.json`;
   the lens prompts live at `prompts/lenses/`. This step pins to the
   `science.matrix-runner` role; see
   `.agents/roles/science.matrix-runner/instructions.md` for the
   run-time contract.

5. **Cell faithfulness verification (Pass 2: Faithfulness audit).**
   Read every cell from step 4 against the source body. Apply the
   seven-question check in `prompts/cell_faithfulness.md`:
   unsupported claim, overstated certainty, missing caveat, invented
   consensus, wrong source span, too generic, action recommendation
   not supported by the source. Each cell receives one verdict:
   `PASS`, `PATCH_CELL`, or `FAIL_CELL`. Patched cells move to
   `verified`; failed cells drop. This step pins to the
   `science.cell-verifier` role.

6. **Theme and row synthesis (Pass 3: Action extraction).**
   Cluster verified cells by theme and draft row summaries from cell
   evidence. Apply the Pass 3 lenses: `reusable_pattern`,
   `adoption_action`, `risk_and_caveats`. Score each promoted item
   against `config/scoring_model.yaml` under the active profile from
   `config/profiles.yaml`. Apply the score thresholds:

   - `final_score >= 12`: eligible for Top signals
   - `final_score in [9, 12)`: drops to Watchlist with a revisit
     trigger
   - `final_score < 9`: Archive notes (kept searchable, not
     surfaced)

   Every sentence in a row summary, theme cluster, or action
   candidate carries an inline cell-id reference. Action candidates
   that cannot point at a verified cell drop. Action candidates
   without all six required fields (source support, action surface,
   test plan, expected benefit, risk, disposition) drop. The action
   surface must resolve against `config/action_surface_taxonomy.yaml`.
   This step pins to the `science.matrix-synthesis-editor` role and
   produces the input the brief author pulls from in step 7.

7. **Synthesize.** Draft `briefs/YYYY-WNN/brief.md` against
   `templates/weekly-brief.md`, drawing on the row summaries from
   step 6. The template's Brief OS sections (Field thesis, Top
   signals (per-pick Source / Payload / Mechanism / Why it matters /
   Reusable pattern / Action surface / Try / Confidence / Evidence),
   Reusable patterns, Action queue, Watchlist, Archive notes,
   Sources reviewed) are the contract. Each Top signal carries an
   `Evidence:` line listing the verified cell ids it leans on and a
   `Confidence:` label. Each watchlist item carries a revisit
   trigger. The opening Field thesis names the pattern; the picks
   earn their place with comment, not link-dumps.

   If the week's theme touches agent frameworks, include a
   framework-runtime scout section. Keep it to a short table: source,
   primitive changed, why it matters, and a 30-90 minute test the
   portfolio can run. Scout items without a test stay in Archive notes.

8. **Faithfulness audit (per cell).** Before voice-lint, re-read
   each pick with these questions:

   - Did we overstate? Is there a claim that goes beyond what the
     source supports?
   - Did we drop a caveat? Did the source include conditions that we
     lost?
   - Does every claim have a source link? "Per Anthropic's blog"
     without a link is not citation.
   - Did we invent consensus? Are we describing one analyst's take as
     if it were a field thesis?
   - Did we mistake hype for mechanism? Is the "what changed" a
     specific behavior change, or a narrative claim wearing the same
     clothes?

   For each pick that fails any of these, fix before voice-lint. If a
   claim can't be backed by a source link, drop it.

   This pass takes 10-15 minutes per brief. Not optional. Captured as
   DEC-PUB-004.

9. **Voice pass.** Run `python scripts/voice_lint.py`. Fix every FAIL.
   Re-read the draft top-to-bottom: does the rhythm sound like a
   considered weekly letter, or like an aggregator?

   Apply `prompts/editorial_contract.md` before the final voice read.
   Keep real dry asides and deliberate cadence. Put a necessary evidence
   limit into the existing sentence when possible. Do not import another
   writer's headings, stories or mannerisms to satisfy a form checker.

10. **Meta log.** Write `briefs/YYYY-WNN/meta.yaml`: sources reviewed,
    items captured per source, items included, failures during sweep,
    notes for next run.

11. **Update the index.** Add the new row to `briefs/INDEX.md`. Newest
    first.

12. **Verify.** Run the gates:
    ```
    python scripts/spec_check.py
    python scripts/voice_lint.py
    python scripts/validate_schemas.py
    python scripts/validate_registry.py
    python scripts/validate_brief_fields.py
    python scripts/validate_editorial_evidence.py
    python scripts/validate_matrix_cells.py
    ```
    All must be green. `validate_brief_fields` is the one that reads the
    brief you just wrote: it checks every Top signal for a Source line, a
    taxonomy-valid action surface, the four systems-thinking fields, an
    adoption ladder naming all four rungs, a Confidence label, and an
    Evidence line whose cell ids resolve against `matrix/cells.yaml`.
    Fix the brief; do not add the week to `LEGACY_BRIEFS`.

13. **Pause for human review.** Output a short summary: sources swept,
    items included, surprises, any sources to add. The human reads
    `brief.md` + `meta.yaml`, edits voice, then approves.

14. **Emit run evidence.** Before commit, write the Run record and
    event ledger for this run:
    ```
    python scripts/finalize_run.py \
        --brief briefs/YYYY-WNN/ \
        --gates "voice_lint:passed,spec_check:passed,check_no_bom:passed,validate_schemas:passed,validate_registry:passed,validate_decisions:passed"
    ```
    The CLI writes `ops/run-records/<run-id>.json` and
    `ops/event-ledger/<run-id>.jsonl`. The validator gate
    `scripts/validate_run_evidence.py` will catch any malformed
    record before the push lands.

15. **Commit.** Match the existing commit-message style. One commit
    per brief; subject `brief 2026-WNN: <one-line frame>`. The Run
    record and event ledger go in the same commit as the brief.

## What this playbook is not

- Not a fixed template. The shape under `templates/weekly-brief.md` is
  a suggestion. The author varies cadence to match the week.
- Not automated. Cron + Inngest land with spec 0003. Until then, the
  agent runs on a human's "go".
- Not silent. Every brief logs its sweep + decisions in `meta.yaml`.

## Style reference

The shape is taken loosely from Farnam Street's *Brain Food*, Ben
Thompson's day-after notes, and Simon Willison's roundups, slow news
letters that earn the reader's attention by saying less and saying it
better. The structural rules in `scripts/voice_lint.py` exist so an
agent's first-draft tone never lands on AI-cadence.
