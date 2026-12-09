<!--
iso_week: 2026-W47
through_date: 2026-11-20
profile_id: personal
registry_version: 14
matrix_run_id: MTRX-W47-context-on-demand
-->

# The model that did better with 29 reminders

**Week 47 through 2026-11-20 · Vol. 30**

## Field thesis

Give gpt-oss-120b all 199 of its own guidelines and it finished 51.2% of the AppWorld tasks in IBM’s study. Give it about 29 and it finished 55.4%, averaged over two runs. DeepSeek did better with the whole drawer. That makes “keep prompts short” a fairly expensive guess.

This week offers three places to put a meter. Google lets an agent fetch a tool’s parameter list the first time it needs it. IBM counts what an agent can finish with a smaller set of reminders. LangGraph supplies the cheapest check of the three. Ask a running conversation to forget, reload it, and see who’s still there.

## Top signals

### 1. One model used the whole notebook. Another did better with 29 entries.

**Sources:** [IBM's AppWorld memory study, v1](https://arxiv.org/html/2611.26361v1) (2026-11-19)

On AppWorld’s 168-task normal split, gpt-oss-120b passed 39.9% unaided, 51.2% with all 199 guidelines, and 55.4% with a selected set averaging about 29. The last score averages two runs. DeepSeek-V3.2 went from 79.8% to 89.3% with all 191 of its guidelines.

The agent writes lessons from its training and development runs. Similar lessons merge. At inference the authors can include everything, or keep recurring lessons and retrieve others by task similarity. Each model wrote its own notebook.

The team compared configurations on the test split. Adjacent points on DeepSeek’s curve differed by only a few tasks. This is evidence for testing the amount each model receives. It leaves the ideal count for another workload open.

**Reusable pattern:** Keep the notebook. Vary how much of it goes into the prompt.

**Action surface:** context

**Try:** Freeze one notebook and compare three settings on tasks held back from mining and selection. Try no notes, the full set and a retrieved subset. Repeat on the same model before trying a second.

**Systems map:** Recurring mistakes produce lessons. Consolidation reduces repeats. A selector controls which lessons the model reads, and a task checker measures what it can still finish.

**Transferable principle:** Two models behind one routing rule can need different prompt budgets even when they serve the same application.

**Falsification test:** If the full and selected notebooks produce the same held-out completion and spend across repeated runs, a separate retrieval policy earns nothing on that route.

**Adoption ladder:**

- Minimum viable: Record the model, note IDs and pass result for one replay set.
- Mid: Repeat the three settings with a fixed cost ceiling.
- Full: Ship a per-model setting only after a fresh set of tasks confirms it.
- Monitoring: Completion, tokens per passed task and tasks that regress when a note disappears.

**Confidence:** medium

**Evidence:** MTRX-W47-MEM-source_gist, MTRX-W47-MEM-claims_and_bets, MTRX-W47-MEM-mechanism_extraction, MTRX-W47-MEM-risk_and_caveats, MTRX-W47-MEM-reusable_pattern, MTRX-W47-MEM-adoption_action, MTRX-W47-MEM-systems_thinking, MTRX-W47-MEM-transferable_principle, MTRX-W47-MEM-falsification_test

### 2. Gemini can see a tool’s name before it pays to read the parameters

**Sources:** [Google's Tool Retrieval announcement](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/) (2026-11-19)

Google put server-side Tool Retrieval into preview in the Interactions API. Mark a function for deferred loading and Gemini initially sees its name and description. On a search by name, the API supplies the parameter schema. The resulting function call appears in the same request.

Loading the schema late preserves the earlier prompt prefix. The search adds a fixed block of input, and a loaded schema keeps counting as input in later turns. A tool the model eventually loads on every conversation is a poor candidate for deferral.

The announcement describes the billing and request mechanics. Whether a particular catalog saves money depends on which tools its users need and whether the model can tell two similar descriptions apart.

**Reusable pattern:** Leave common tools up front. Charge the long tail to the conversations that use it.

**Action surface:** tool-policy

**Try:** Replay requests that need two similarly named read-only tools. Keep the model and permitted catalog fixed. Compare all schemas loaded up front with only the infrequent tools deferred, including the second turn in each bill.

**Systems map:** Names enter the prompt. A search adds the selected schema after the prefix. Later turns carry it. A mistaken selection can therefore add to the bill again on a later turn.

**Transferable principle:** A search over API names needs a test for near-neighbors, just as a search over product names does. Finding a result is cheap. Finding the wrong size is also cheap.

**Falsification test:** If deferred runs complete fewer tasks or charge as many input tokens over the full conversation, leave these schemas loaded.

**Adoption ladder:**

- Minimum viable: Capture which tool each fixture should call.
- Mid: Read the search, result and call in the interaction steps.
- Full: Defer only groups that keep end-to-end completion at a lower bill.
- Monitoring: Wrong-tool calls, loaded schemas per conversation and billed usage across all turns.

**Confidence:** high

**Evidence:** MTRX-W47-CAT-source_gist, MTRX-W47-CAT-claims_and_bets, MTRX-W47-CAT-mechanism_extraction, MTRX-W47-CAT-risk_and_caveats, MTRX-W47-CAT-reusable_pattern, MTRX-W47-CAT-adoption_action, MTRX-W47-CAT-systems_thinking, MTRX-W47-CAT-transferable_principle, MTRX-W47-CAT-falsification_test

### 3. A clear-all that left the first two messages in the room

**Sources:** [LangGraph 1.2.24](https://github.com/langchain-ai/langgraph/releases/tag/1.2.24) (2026-11-20); [the reducer patch and tests](https://github.com/langchain-ai/langgraph/pull/9735) (2026-11-19)

LangGraph 1.2.24 ships a change to its delta message reducer. A clear-all inside a batch now drops the previous state and messages already written in that batch. Later writes survive. The same patch treats a null checkpoint as an empty starting point.

I replayed the upstream cases against both package versions in isolated Python environments. Starting with `old`, I added `early`, then the clear marker and `keep`. Version 1.2.23 returned `old, early, keep`. Version 1.2.24 returned `keep`. From a null checkpoint, the same one-message replay raised `TypeError` on 1.2.23 and returned `keep` on 1.2.24. [Local replay and results](https://github.com/AthenaTheOwl/ai-field-brief/blob/main/briefs/2026-W47/replay.md)

These were local reducer and channel checks. A deployed checkpointer can retain earlier snapshots, and a conversation UI can have its own cache. Clearing this channel establishes the state its next reader sees.

**Reusable pattern:** Test a deletion by reading again through the path used for recovery.

**Action surface:** runtime-adapter

**Try:** Put one harmless marker before the clear and another after it. Reload with the checkpointer your application ships. Assert the full ordered list of IDs and repeat from an empty checkpoint.

**Systems map:** Batched writes enter the reducer in order. A clear discards the base plus earlier writes. Restoring the channel decides what reaches the next model request.

**Transferable principle:** Use the same before-and-after fixture for log compaction. A reader that starts from yesterday’s checkpoint must agree with one that saw today’s edits live.

**Falsification test:** If live and restored runs both produce exactly the expected suffix on the installed version and adapter, this failure is absent on that tested path.

**Adoption ladder:**

- Minimum viable: Run the two-message marker check locally.
- Mid: Round-trip the same sequence through a real checkpoint store.
- Full: Add that round trip to the adapter’s upgrade suite.
- Monitoring: Unexpected surviving IDs and restore errors, counted separately.

**Confidence:** high

**Evidence:** MTRX-W47-CLR-source_gist, MTRX-W47-CLR-claims_and_bets, MTRX-W47-CLR-mechanism_extraction, MTRX-W47-CLR-risk_and_caveats, MTRX-W47-CLR-reusable_pattern, MTRX-W47-CLR-adoption_action, MTRX-W47-CLR-systems_thinking, MTRX-W47-CLR-transferable_principle, MTRX-W47-CLR-falsification_test

## Action queue

| Target | Proof to keep | Rollback or stop |
| --- | --- | --- |
| context | Held-out task completion at fixed spend. | Return to the current note selector. Drop the per-model rule if the held-out gain disappears on repeat. |
| tool-policy | Correct tool and arguments at lower billed input per completed conversation. | Clear defer_loading on the affected functions. Stop if either wrong-tool calls or total billed input rise. |
| runtime-adapter | Identical ordered suffix after live execution and restore. | Remove the disposable checkpoint and retain the previous deployment pin if the adapter fails. Skip this migration check on paths that never use the delta message reducer. |

## Framework scout

[LangGraph 1.2.24](https://github.com/langchain-ai/langgraph/releases/tag/1.2.24). Restore a saved conversation through the installed checkpointer in 30 minutes. Keep the case if a reset changes what the restored reader sees. Retire it for adapters that never use the delta channel.

## Watchlist

A tool name can be clear to its maintainer and ambiguous to a model. Revisit the deferred catalog when two lookalike tools first appear in a failing trace.

## Archive notes

The context-inertia essay that resurfaced in the weekly reading was published in October. Its restart proposal is background here. The in-window memory result is IBM’s November 19 paper. [Drew Breunig on context inertia](https://www.dbreunig.com/2026/10/14/context-inertia.html).

## Sources reviewed

Seven daily Systems Briefs and the November 20 agentic digest supplied leads for this retrospective. The public sources above date the picks. The [issue record](https://github.com/AthenaTheOwl/ai-field-brief/blob/main/briefs/2026-W47/meta.yaml) records the registry sweep and the framework releases screened for this window.
