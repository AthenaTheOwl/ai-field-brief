<!--
iso_week: 2026-W51
through_date: 2026-12-18
profile_id: personal
registry_version: 14
matrix_run_id: MTRX-W51-second-column
-->

# The single agent got a second draft

**Week 51 through December 18, 2026 · Vol. 34**

## Field thesis

A team of Sonnet 5 agents scored 77.3 on a document-research benchmark. The single agent it started from scored 69.3. Give somebody time to work on the single agent, too, and it scores 79.0. The team did exactly as well in both comparisons. Its sales pitch had a rough afternoon.

Two papers from December 12–18 put a number on the comparison a builder might skip. For a team of agents, it’s a fair shot at the same job in one context. For an automated judge, it’s a second case where one fact changes the correct answer. I’d put both in the acceptance test before adding another worker or buying another judge.

## Top signals

### 1. Four apparent wins disappear when both sides get design time

**Sources:** [Luyten et al., December 17, Table 2](https://arxiv.org/html/2612.28759v1#S3.T2) · [Same-workflow controls, Table 3](https://arxiv.org/html/2612.28759v1#S3.T3)

**Payload:** Cambridge and Google Cloud AI researchers compared a starting single agent, a tuned single agent and a team. I recounted the seven hand-designed comparisons in Table 2. The team had the higher published score in four of seven against the starting agent and zero of seven against the tuned one. Five of the seven published intervals for team minus tuned single include zero. A lower point estimate alone settles little about those five.

**Mechanism:** On BrowseComp-Plus, the team can give separate workers their own research contexts. The hand-designed single agent gets to improve its search routine, too. Switching to that control moves Sonnet 5 from 69.3 to 79.0. The team stays at 77.3. The authors’ paired interval for team minus tuned single runs from −3.9 to +0.4 points.

**Why it matters:** The survey in the same table favors a team on one Gemini task. Gemini 3.8 Flash scored 56.0 on AutomationBench with the selected team and 47.2 with the selected single agent. When the authors ran that team's workflow in one context, it scored 55.5. I'd keep the workflow. Whether to pay for separate contexts is a second decision.

The paper also offers a reason to pay. At the nominal 1× budget on BrowseComp-Plus, the Qwen3-235B team scored 31.7 against the base agent's 17.5 across 120 queries. Their mean costs were $0.37 and $0.52 per query respectively. That is a different experiment, on a different model, with a team worth testing. [Budget comparison, Table 4](https://arxiv.org/html/2612.28759v1#S4.T4)

**Reusable pattern:** Keep the original agent, a tuned single agent and the proposed team in the design review. If the team wins, give the single agent the team's sequence of steps.

**Action surface:** experiment

**Try:** Choose a search job with a known answer. Give both designs the same tools, engineering time and spending ceiling. Keep a fresh query set for the decision. Record accepted answers, cost per query and elapsed time for each design.

**Systems map:** A second worker brings a fresh context and usually a handoff. A better search instruction can travel with either design. Running the same sequence in one context lets the team earn its handoff separately.

**Transferable principle:** Before buying a second document reviewer, give the first reviewer the checklist that made the two-reviewer process work. Then count the errors the second reviewer still catches.

**Falsification test:** Keep the team if it repeatedly finds answers the tuned single agent misses on held-out queries at the agreed cost and deadline.

**Adoption ladder:**

- Minimum viable: Recount the two controls in the published table.
- Mid: Run both designs on the same saved questions.
- Full: Repeat the comparison on each model tier that serves the queue.
- Monitoring: Keep accepted answers, dollars per query and the fraction past deadline by tier.

**Confidence:** high

**Evidence:** MTRX-W51-TEAM-source_gist, MTRX-W51-TEAM-claims_and_bets, MTRX-W51-TEAM-mechanism_extraction, MTRX-W51-TEAM-reusable_pattern, MTRX-W51-TEAM-adoption_action, MTRX-W51-TEAM-risk_and_caveats, MTRX-W51-TEAM-systems_thinking, MTRX-W51-TEAM-transferable_principle, MTRX-W51-TEAM-falsification_test

### 2. A judge can get the refund right for the wrong reason

**Sources:** [Zhu et al., C-Bench, December 16, scoring and Table 5](https://arxiv.org/html/2612.25888v1#S2.T5) · [State and prompting experiments, Table 7](https://arxiv.org/html/2612.25888v1#S4.T7)

**Payload:** On C-Bench, Claude Opus 4.8 led the tested judges on individual verdicts at 81.08%. Gemini 3.1 Pro led on getting both sides of a contrast pair right at 18.58%. Table 5 averages each metric equally across four domains. The item column covers the full set. Only paired cases enter the pair column.

**Mechanism:** The authors change one fact that controls whether a rule applies. The same action can satisfy an active rule, violate it, or have no applicable rule at that step. A judge that gives the same answer to both sides can collect one correct verdict and zero correct pairs.

**Why it matters:** Hold the judge fixed. Gemini's pair score goes from 18.6% to 20.1% with a structured prompt, then to 61.2% in a separate experiment that hands it the correct accumulated state. Somebody has to supply that state in the real system. The experiment measures what the judge can do once it has it. A stale order record is still a stale order record.

**Reusable pattern:** Take a real dispute and write its nearest neighbor. For a refund review, put a prior refund on one copy of the order and leave the other eligible. Ask for a verdict and the event that determined it.

**Action surface:** eval

**Try:** Have a domain owner label both versions. Score the judge first on the normal event history, then with the owner's reconstructed state beside it. Keep a separate tally for cases where the rule is inactive.

**Systems map:** An order event changes which policy applies. The judge has to recover the event and then apply the policy. Supplying the state by hand narrows down which of those jobs needs work.

**Transferable principle:** A scheduling assistant should distinguish a room that was booked from one whose booking was later canceled. The same proposed meeting gives the pair a common test.

**Falsification test:** If the judge still misses both versions with independently checked state supplied, investigate its reading of the rule before building another state extractor.

**Adoption ladder:**

- Minimum viable: Change one dated event in a closed order and have the owner label the pair.
- Mid: Score pairs from several policy transitions alongside ordinary cases.
- Full: Require both sides to pass for transitions that authorize a payment.
- Monitoring: Record wrong verdicts on inactive rules and the age of the state used.

**Confidence:** high

**Evidence:** MTRX-W51-PAIR-source_gist, MTRX-W51-PAIR-claims_and_bets, MTRX-W51-PAIR-mechanism_extraction, MTRX-W51-PAIR-reusable_pattern, MTRX-W51-PAIR-adoption_action, MTRX-W51-PAIR-risk_and_caveats, MTRX-W51-PAIR-systems_thinking, MTRX-W51-PAIR-transferable_principle, MTRX-W51-PAIR-falsification_test

## Reusable patterns

Run this issue's [table replay](../../scripts/replay_w51_comparisons.py) from the repository root with `python scripts/replay_w51_comparisons.py`. It reads the [16 published rows](evidence/table-2.csv) offline. Across both designs, 10 of 15 team scores exceed the starting agent and three exceed the tuned agent. Two of those three have a published interval wholly above zero. The survey's missing Gemini team result stays blank. These are counts of reported comparisons, with some models and tasks appearing more than once. No model was rerun.

## Action queue

**First, experiment · prototype.** If someone is asking to add a worker, give them a saved question the current agent missed. Ask them to bring back the tuned single-agent trace alongside the team's. The seven hand-designed comparisons are a quick rehearsal for reading those traces.

**Then, eval · prototype.** If an automated judge already signs off on refunds, have the policy owner pick a completed dispute and change its decisive event. Check whether the judge changes its answer for the right reason before letting it approve another class of cases.

## Action packets

| Target and surface | First trial | Proof metric | Rollback | Kill criterion |
|---|---|---|---|---|
| Search-job design review · experiment | In 45 minutes, select failed queries, freeze their answers and set the allowance for each arm. | Accepted answers, dollars per query and deadline misses on the same holdout. | Keep today's routing. | Discard a comparison if one arm saw the holdout during tuning. |
| Refund review queue · eval | In 30 minutes, have an owner label two versions of one closed order and replay the judge. | Both verdicts correct on the pair, with results split by whether the state was supplied. | Keep the existing human sign-off. | Exclude a pair if two reviewers cannot agree which event changes the ruling. |

## Framework-runtime scout

| Shipped change | What to check in 30–60 minutes |
|---|---|
| [Claude Agent SDK Python 0.2.194, December 15](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.194) · stop rule | The opt-in `wait_for_background_agents` lets `receive_response()` read past the first result for an outstanding subagent. Try the same delayed worker with the option on and off. Require the child's result before the application closes the client. A background shell command was still stopped in the maintainers’ separate test. [Implementation and test notes, merged December 11](https://github.com/anthropics/claude-agent-sdk-python/pull/1620) |
| [Deep Agents Code 0.2.27, December 17](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.27) · checkpoint lookup | A tool sub-run can leave a checkpoint without the owning agent's name. Resume a saved thread by ID with one such checkpoint on top. The client should recover the most recent named checkpoint, as the picker already could. [Lookup change](https://github.com/langchain-ai/deepagents/pull/8569) |
| [Microsoft Agent Framework Python 1.29.0, December 18](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0) · stop rule | Set a rate for one model and inspect the stop reason. Token and cost checks happen after an outer pass, which can overshoot. Child-agent usage needs separate accounting. [Budget implementation](https://github.com/microsoft/agent-framework/pull/10823) |

**Confidence:** high

I installed the released Python SDK and ran its [tagged background-response tests](https://github.com/anthropics/claude-agent-sdk-python/blob/v0.2.194/tests/test_receive_response_background.py). All 73 cases passed with scripted messages and no live model. That checks the client's handling of those events. The delayed-shell result above comes from the maintainer's separate CLI test.

**Evidence:** MTRX-W51-SDK-source_gist, MTRX-W51-THREAD-source_gist, MTRX-W51-BUDGET-source_gist

## Scout radar

**Background receipts · runtime-adapter · medium.** A client can collect the parent's answer and close while a child owes another result. Promote the SDK trial if switching on the wait recovers a missing child result in a workload you run. Drop it from the queue if the application never launches background subagents. The shell-command case gets its own test.

## Watchlist

Anthropic estimated that the share of its agent output tokens spent on tasks a person would need at least a workweek to do rose from about 4% in March to about 70% in October. This is the distribution of output tokens inside one lab. A few large jobs can change it. Revisit when a team publishes accepted outputs, human review time and cost for matched long-running jobs with and without delegation. **Confidence:** medium. [Anthropic’s internal study, December 15](https://www.anthropic.com/institute/scaling-agents)

**Evidence:** MTRX-W51-LAB-source_gist

## Archive notes

The W49 issue priced a turn and a developer hour. Those are inputs to this week's design trial. Reuse the old cost accounting when comparing the two arms. A worker that returns a correct answer after the deadline still deserves a row on the invoice. [Week 49](../2026-W49/brief.md)

## Sources reviewed

The December 18 weekly digest and daily systems and AI briefs for all seven dates supplied leads. The two studies were checked against their versioned tables and the runtime changes against releases and implementation notes. The [source record](meta.yaml) gives coverage and feed failures. The [evidence cells](matrix/cells.yaml) and [action scores](matrix/action-candidates.yaml) keep the authors’ measurements alongside the proposed local tests.

## Notebook

### December 10–11 · One help desk ticket will do

The [December 9 issue](../2026-W50/brief.md) went out on Wednesday. On Thursday [Claude Code](https://github.com/anthropics/claude-code/releases/tag/v2.1.345) added a way to resume a failed workflow and skip agents that had finished. The same day [LangGraph 1.3.2](https://github.com/langchain-ai/langgraph/releases/tag/1.3.2) fixed a case several floors down. A child graph could do some work, stop on a request to drain and leave [too little saved state](https://github.com/langchain-ai/langgraph/pull/10088) to tell the next run where to start.

Give the first step a fake ticket desk. Have it open a ticket, stop the job during the second step and resume. Count tickets at the desk. The green check beside the worker has no idea how many you bought.

**Evidence:** MTRX-W51-RESUME-source_gist

On Friday [Deep Agents Code](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.21) changed [where a newly enabled tool enters the conversation](https://github.com/langchain-ai/deepagents/pull/7900) on supported backends. It can come in after the first call, leaving the original list alone. Save the requests on either side of activation. Compare the shared prefix and then look at the cache bill.

**Evidence:** MTRX-W51-TOOLS-source_gist

### December 19–20 · Two quiet dashboards

Saturday’s [LiteLLM 1.114.2](https://github.com/BerriAI/litellm/releases/tag/v1.114.2) gives that last test a wrinkle. In the 1.114 line [prompt cache alerts and spend reconciliation](https://github.com/BerriAI/litellm/pull/59822) each have a switch. Both ship off. A peaceful first morning comes standard.

**Evidence:** MTRX-W51-ALERTS-source_gist

Sunday I’d put one question ahead of the approve button. Which of these three things did the agent do?

In [OpenAI’s December 18 study](https://openai.com/index/human-oversight-of-ai-research/), 94 researchers fielded 540 questions about recent sessions. On the questions they attempted, they picked the right answer 45% of the time. Restrict that to the decisions they’d given a seven out of seven for importance and it was 51%. The agent had disclosed only 60% of those decisions. A reviewer has a decent excuse for missing a choice nobody showed them.

For the refund pair above, let the reviewer name the event that determined eligibility, with “can’t tell from this screen” as an option. Then show the event log. I’d count the screens that left the event out before I started grading the reviewers.

**Evidence:** MTRX-W51-RECALL-source_gist
