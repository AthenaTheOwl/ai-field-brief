<!--
iso_week: 2026-W45
through_date: 2026-11-06
profile_id: personal
registry_version: 14
matrix_run_id: MTRX-W45-three-denominators
-->

# Eighty cents a bug bought 6.2% coverage

**Week 45 through 2026-11-06 · Vol. 28**

## Field thesis

At an hour per product area, Codex with GPT-6.1 Sol and Playwright MCP found a labeled bug for $0.80 on average. Switch Sol to Terra and that falls to $0.53, with 82.7 matches across the suite against Sol’s 86.3. Momentic’s Mo got 269.3 matches at $2.67 each. Those prices leave out the sandbox and the grader. Momentic used list-price tokens plus estimated browser time for Codex, and reported session spend for Mo.

Before signing a release I’d ask to see the list all three missed. Before buying a router I’d ask what a correct answer costs. Before changing a long-running agent client I’d ask how long the operator waits for the first token. This week the choice of unit changes what looks like a bargain.

## Top signals

### 1. Cheap findings leave an expensive question

**Sources:** [Momentic’s launch-day results and grading rules](https://github.com/momentic-ai/qa-bench/blob/a4dc8987edab813482e5f849c9a85eb7780f6979/README.md) · [Per-area results at the November 2 commit](https://github.com/momentic-ai/qa-bench/blob/a4dc8987edab813482e5f849c9a85eb7780f6979/results/2026-11-02.csv) · [Momentic’s account of the setup](https://momentic.ai/blog/qa-bench)

**Payload:** At 60 minutes per area, Mo averaged 269.3 matches against 1,396 labeled bugs across four apps. Codex with GPT-6.1 Sol and Playwright MCP averaged 86.3, and the Terra setup with the same browser tool averaged 82.7. Those are totals across 20 areas, with runs averaged within each area. An hour for the whole suite would buy a different experiment.

**Mechanism:** The grader matches reports to known bugs and rejected claims. Mo reached 19.3% recall and 84.2% precision. Codex reached 6.2% and 86.0%. A report that matches neither list stays unclassified and drops out of the precision calculation. A reader who treats 86% as the fraction of all submitted reports worth acting on has quietly given the grader a promotion. The published cost columns use list-price tokens plus estimated browser time for Codex, and the reported session spend for Mo. Sandbox and grading costs sit outside both.

**Why it matters:** Momentic built the benchmark and sells Mo. The benchmark compares complete setups, with different browser tooling and reporting obligations. Even at the narrow published prices, Terra buys nearly as many matches as Sol with the same browser tool and a lower average cost per match. For a release decision, the remaining list of known bugs matters more than either price.

**Reusable pattern:** Keep the inventory of known faults alongside the invoice for finding them.

**Action surface:** eval

**Try:** Give two QA setups the same seeded UI build and 30 minutes each. Blind the reviewer to the setup. Keep unmatched reports in a separate review queue.

**Systems map:** Seeded defects → product areas visited → reports written → grader matches → dollars per match and fraction of seeds recovered.

**Transferable principle:** A lower inspection cost can reward a short tour of the easy shelves. Keep the list of locations the inspector had a chance to visit.

**Falsification test:** If the cheaper setup recovers the same distinct seeds, including the high-consequence ones, at the same time limit on held-out areas, it wins both comparisons there.

**Adoption ladder:**

- Minimum viable: Pick one reversible UI regression with a known broken state.
- Mid: Seed a second area and rotate which setup sees it first.
- Full: Require coverage by area and severity before using an exploratory run to sign a release.
- Monitoring: Count matched seeds, unclassified reports, duplicate findings and reviewer minutes.

**Confidence:** high

**Evidence:** MTRX-W45-MOM-source_gist, MTRX-W45-MOM-claims_and_bets, MTRX-W45-MOM-mechanism_extraction, MTRX-W45-MOM-risk_and_caveats, MTRX-W45-MOM-reusable_pattern, MTRX-W45-MOM-adoption_action, MTRX-W45-MOM-systems_thinking, MTRX-W45-MOM-transferable_principle, MTRX-W45-MOM-falsification_test

### 2. The router had to beat a model already at fifty for fifty

**Sources:** [Google Developers’ routing experiment](https://developers.googleblog.com/en/cost-per-task-using-cheap-classifiers-to-route-across-gemini-models-and-thinking-levels/)

**Payload:** Google’s comparison used 50 short, automatically graded coding questions. Gemini 3.8 Flash on low thinking answered all 50 correctly. A Jev classifier routing between Flash-Lite and low-thinking Flash also answered all 50 correctly, with lower reported cost and response time. The simpler baseline had already settled the accuracy contest.

**Mechanism:** A length-and-keyword rule agreed with the authors’ difficulty labels on 15 of the 16 prompts used to design it. Frozen, it agreed on 70.6% of the next 34. A long traceback can contain a one-step question. On the answer sheet the rule-based router finished at 48 of 50.

**Why it matters:** One run per setup on short prompts leaves room for a reversal. An agent that sends a large shared prefix can lose cache savings as it changes models. Price the classifier, retries and cache misses against correct answers before buying a new moving part.

**Reusable pattern:** Put the cheapest single configuration that meets the quality bar on the same scorecard as the router.

**Action surface:** experiment

**Try:** Replay a frozen mix of short extractions and long, shared-prefix tasks through the current model and a candidate router. Use identical expected answers and include the classifier charge.

**Systems map:** Prompt shape → routing choice → model and cache used → answer graded → total spend divided by accepted answers.

**Transferable principle:** Sorting work earns its keep only when the saving exceeds the cost of classifying and sending it onward.

**Falsification test:** If the low-thinking baseline costs less per accepted answer after warm-cache runs, the short-prompt result gives this workload no reason to add the router.

**Adoption ladder:**

- Minimum viable: Price one representative batch through a single model.
- Mid: Hold out a second batch before tuning the routing rule.
- Full: Report cost and correctness separately for short and shared-prefix traffic.
- Monitoring: Watch wrong cheap answers, unnecessary escalations, cache reads and total time.

**Confidence:** high

**Evidence:** MTRX-W45-ROUTE-source_gist, MTRX-W45-ROUTE-claims_and_bets, MTRX-W45-ROUTE-mechanism_extraction, MTRX-W45-ROUTE-risk_and_caveats, MTRX-W45-ROUTE-reusable_pattern, MTRX-W45-ROUTE-adoption_action, MTRX-W45-ROUTE-systems_thinking, MTRX-W45-ROUTE-transferable_principle, MTRX-W45-ROUTE-falsification_test

### 3. Claude can receive a smaller envelope and read the same letter

**Sources:** [Anthropic’s November 2 launch note](https://claude.com/resources/articles/message-threads) · [Messages API thread recovery contract](https://platform.claude.com/docs/en/build-with-claude/message-threads)

**Payload:** Anthropic’s public beta lets a client send the new messages and the previous response ID on the next turn. In Claude Code, Anthropic reported roughly 35% lower median time to first token on requests with 500,000 to one million tokens. Claude still reads the conversation each turn. Token usage stays the same.

**Mechanism:** The server holds the previous conversation in memory. At launch Anthropic documented five minutes of idle time before expiry. A client that keeps the transcript can send the full conversation again. Tool results belong in that transcript. Rerunning a tool to rediscover yesterday’s result is a different operation.

**Why it matters:** A transport saving belongs on a latency chart. The recovery bill belongs to whoever writes the client. A short thread ID is a pleasant thing to keep until it becomes the only thing you kept.

**Reusable pattern:** Test the long request that follows an idle gap as well as the small request that follows a busy turn.

**Action surface:** runtime-adapter

**Try:** Use a synthetic two-turn transcript on an approved endpoint. Record request bytes, time to first token and input tokens. Have a local stub return a thread-not-found error after the first turn and count any repeated tool calls.

**Systems map:** Full first turn → server-held transcript → delta on continuation → smaller upload. Expiry → replay saved messages and results → new thread.

**Transferable principle:** A short-lived server handle can save a trip across the network. Recovery still needs an owner with a durable copy.

**Falsification test:** If a representative session spends its time generating the answer, or expires between most turns, the reported first-token gain may buy little end-to-end time.

**Adoption ladder:**

- Minimum viable: Measure two adjacent turns with one harmless tool result.
- Mid: Compare a continuous session with one forced expiry.
- Full: Exercise recovery in the same client that handles tool calls.
- Monitoring: Count full replays, duplicate side effects, first-token delay and billed tokens.

**Confidence:** high

**Evidence:** MTRX-W45-THREAD-source_gist, MTRX-W45-THREAD-claims_and_bets, MTRX-W45-THREAD-mechanism_extraction, MTRX-W45-THREAD-risk_and_caveats, MTRX-W45-THREAD-reusable_pattern, MTRX-W45-THREAD-adoption_action, MTRX-W45-THREAD-systems_thinking, MTRX-W45-THREAD-transferable_principle, MTRX-W45-THREAD-falsification_test

## Framework-runtime scout

**LangGraph gave a late answer somewhere to fail.** LangGraph’s Python SDK 0.4.14 exposes `strict_resume` on thread runs. On a supporting server, a second tab answering an interrupt already handled by the first receives an error and the thread keeps its state. An older server can ignore the flag. Spend 30 minutes answering one synthetic interrupt from two tabs. Promote the flag after observing both the rejected second answer and the unchanged thread. Drop the proposal for any deployed server that silently accepts it. [Release](https://github.com/langchain-ai/langgraph/releases/tag/sdk%3D%3D0.4.14) · [Implementation note](https://github.com/langchain-ai/langgraph/pull/9599)

**Confidence:** high

**Evidence:** MTRX-W45-LG-scout

## Reusable patterns

Price the output the operator accepts. Cost per matched bug rewards a cheap first pass. A release owner also buys coverage of the known faults. Keep input tokens and network bytes in separate columns for the same reason.

## Action queue

- **Browser QA · eval.** Distinct seeded defects recovered per area and dollars per confirmed match. Stop when the seed labels have leaked to an agent or a reviewer cannot distinguish a match from a new report. Retire the seeding fixture after the comparison.
- **Model routing · experiment.** Total spend per correct answer, with accuracy and latency by task class. Drop the router if it misses a required answer or costs more on held-out traffic with equivalent correctness. Route all requests back to the fixed baseline.
- **Thread recovery · runtime-adapter.** Median first-token delay for uninterrupted sessions and zero repeated tool executions on replay. Stop if the client cannot reconstruct a prior result without repeating its side effect. Send full histories using the ordinary request path.

## Watchlist

Revisit thread adoption when the client can show how often users return after the idle window. A fast median on adjacent turns leaves that question open.

## Archive notes

The RAG composition study mentioned in the weekly reading appeared in October. The two November 2 releases and the November 3 routing study have their own dates inside this issue’s window. [Original publication](https://arxiv.org/abs/2610.29722)

## Sources reviewed

Seven Daily Systems Briefs and the November 6 GenAI & Agentic Patterns digest supplied leads for this retrospective. The shared framework sweep found 80 releases dated inside the window. The evidence matrix records the public sources behind each pick, including the version used wherever a later edit could change the result.
