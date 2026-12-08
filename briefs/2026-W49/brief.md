<!--
iso_week: 2026-W49
through_date: 2026-12-04
profile_id: personal
registry_version: 14
matrix_run_id: MTRX-W49-price-the-comparison
-->

# Eight hours, two compute bills

**Week 49 through December 4, 2026 · Vol. 32**

## Field thesis

The developers in METR’s pilot could stop their clocks and leave the GPUs running. Berkeley researchers found a similar wrinkle in the unit printed on an agent trace. With the model held fixed, 1.3 times as many turns could cost 2.1 times as much. The person planning the shift and the person paying the invoice both have a fair question. The experiment needs two columns to answer them.

This catch-up covers November 28 through December 4. The Strands CLI supplies a way to put a spending constraint into the comparison. A small Microsoft holdout shows what still has to happen after a candidate clears it.

## Top signals

### 1. A second turn is a poor unit of account

**Sources:** [HarnessTax, Pan et al., December 3](https://arxiv.org/html/2612.05657v1) · [Freehand, December 1](https://arxiv.org/html/2612.02442v1)

**Payload:** On Terminal-Bench 4.0, Claude Code used 1.3 times as many main-agent turns as Pi with Fable 5 and cost 2.1 times as much per run on average. Pan and colleagues tested eight models across four coding benchmarks. The extra turns explain only part of that particular bill.

**Mechanism:** The harness assembles each request. It chooses the tools to describe, the history to carry and the output to send back on the next turn. In the authors’ component tests, capping tool output cut cost with both tested GPT-5.6 models. Shortening tool descriptions produced no detectable cost change in their Terminal-Bench 2.0 test.

**Why it matters:** The paper's 1.33× median price ratio comes from 36 comparisons meeting its similarity rule across three benchmarks. Narrow the equivalence band from ten percentage points to five and only nine comparisons qualify. Calling all the pairs interchangeable would buy more certainty than the experiment supplies.

Freehand reported a higher score than each frontier model’s first-party harness in all 11 settings it tested, alongside 49% lower aggregate mean cost per task. The advantage reversed on the lower-tier models. That team changed the whole harness, so these results give a reason to repeat the comparison at each model tier and leave the contribution of any one component open.

**Reusable pattern:** Price all the requests needed to finish the task. A tool result that returns on the next six turns has six opportunities to appear on the bill.

**Action surface:** cost

**Try:** Take a set of completed coding jobs with known acceptance tests. On saved traces, price the input, cached input and output separately for each call. Select one verbose tool for a paired replay with bounded output, keeping the full result available to read on demand.

**Systems map:** One long tool response becomes part of the next request. The number of subsequent turns, the cache policy and the output the model writes determine the charge.

**Transferable principle:** A retrieval service can do the same accounting for passages carried into a follow-up. Savings depend on how many follow-ups need the passage.

**Falsification test:** Keep the present tool output if the bounded version fails an acceptance test the control passes, or saves no money at the same completion rate.

**Adoption ladder:**

- Minimum viable: Reprice one archived trace with its recorded cache usage.
- Mid: Replay a fixed task set with the two output policies.
- Full: Apply the limit to tools that pass a held-out comparison.
- Monitoring: Track dollars per accepted change, failures and requests to read the full output.

**Confidence:** high

**Evidence:** MTRX-W49-TAX-source_gist, MTRX-W49-TAX-claims_and_bets, MTRX-W49-TAX-mechanism_extraction, MTRX-W49-TAX-reusable_pattern, MTRX-W49-TAX-adoption_action, MTRX-W49-TAX-risk_and_caveats, MTRX-W49-TAX-systems_thinking, MTRX-W49-TAX-transferable_principle, MTRX-W49-TAX-falsification_test

### 2. Eight developer hours bought two different amounts of compute

**Sources:** [METR, November 30](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)

**Payload:** METR assigned 17 developers to Fable 5 or Opus 4.6 and analyzed 14, seven per group. Each had eight active hours to shorten one fine-tuning script while preserving the trained weights within tolerance. The Fable group reached the Opus group’s eight-hour performance after about 4.4 active hours. The estimated speed-up was 1.81×, with a 95% interval of 0.98–3.70×.

**Mechanism:** Participants could pause the human timer while an agent or training job ran. They had unlimited token credits. Median token spend at list prices was $665 with Fable and $113 with Opus. That is the token line alone. GPU time belongs on another line.

**Why it matters:** At equal compute expenditure over the range both groups reached, METR’s performance estimates were similar and uncertain. Equal active hours answers the staffing question. A buyer working to a compute ceiling needs the other comparison.

One task, three exclusions and wide intervals limit the claim. Nobody was asked to minimize expenditure. The pilot compared whole working arrangements, and its autonomous arm used a different scaffold from the human groups.

**Reusable pattern:** Choose the scarce input first. A team with a fixed shift and a team with a fixed compute allowance can reasonably buy different tools.

**Action surface:** experiment

**Try:** Rescore one existing work queue twice. Set the first cutoff by recorded human minutes and the second by total compute spend. At each cutoff, count only results that pass the original acceptance check.

**Systems map:** The human pauses the clock during machine work. The machine keeps spending. Two teams can finish the same shift having bought different numbers of attempts.

**Transferable principle:** A design shop comparing two CAD tools can hold engineer hours fixed and still buy different amounts of overnight rendering.

**Falsification test:** If neither the ordering nor the accepted output changes when the same jobs are compared under the two cutoffs, a second budget view adds little for that queue.

**Adoption ladder:**

- Minimum viable: Recover active minutes and compute charges for one closed job.
- Mid: Compare both cutoffs on one repeatable class of work.
- Full: Use the binding resource to set the budget for that class.
- Monitoring: Count excluded jobs, unresolved outcomes and unpriced background work.

**Confidence:** medium

**Evidence:** MTRX-W49-PILOT-source_gist, MTRX-W49-PILOT-claims_and_bets, MTRX-W49-PILOT-mechanism_extraction, MTRX-W49-PILOT-reusable_pattern, MTRX-W49-PILOT-adoption_action, MTRX-W49-PILOT-risk_and_caveats, MTRX-W49-PILOT-systems_thinking, MTRX-W49-PILOT-transferable_principle, MTRX-W49-PILOT-falsification_test

### 3. A candidate now has to say what it can spend relative to the baseline

**Sources:** [Strands harness CLI 0.6.1, November 30](https://github.com/strands-agents/harness-sdk/releases/tag/harness-cli/v0.6.1) · [Strands evaluator change #687](https://github.com/strands-agents/evals/pull/687) · [Microsoft Foundry, December 2](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/agent-optimizer-in-microsoft-foundry-from-evaluation-to-a-better-agent/4576836)

**Payload:** Strands harness CLI 0.6.1 accepts constraints relative to the current agent. A token allowance of 1.2 times baseline can travel from the CLI into the evaluator. The budget prompt now asks for a maximum rollout count, a value that the underlying plan already supported.

**Mechanism:** The CLI used to reject relative expressions before they reached the evaluator. Now the evaluator can set a bound from the baseline’s mean on the training cases. During search it can rank candidates by how far they miss. At final selection it uses the baseline’s validation mean when available. If no finalist qualifies, the baseline ships.

**Why it matters:** Microsoft’s Foundry walkthrough supplies the quality side. Its tool-free agent summarized synthetic notes. Twelve examples informed tuning. On six separate holdout cases the baseline passed two and the selected revision passed five. A single example still failed. That row is where I'd start reading.

The Strands release shows a constraint reaching the optimizer. Its PR describes a check of the CLI flags without a paid run. Microsoft's six-case result belongs to its own example. Neither project measured this combination on a reader's workload.

**Reusable pattern:** Express a candidate’s resource allowance against a measured control, then give the winner a separate set of cases.

**Action surface:** eval

**Try:** Use a saved baseline with known token counts. Pass one candidate just inside the allowance and one just outside through the evaluator, then score any surviving candidate against cases withheld from tuning.

**Systems map:** The baseline sets the allowance on the comparison set. Search can keep an over-budget candidate in view while it looks for a better one. The final selection can retain the original agent when every finalist misses.

**Transferable principle:** A packing algorithm can cap boxes per order against the current packer and still need a separate check for breakage on glassware.

**Falsification test:** If an over-limit candidate wins, or a passing aggregate hides a required case failure, the proposed admission rule has failed.

**Adoption ladder:**

- Minimum viable: Check the arithmetic on two saved candidates near the limit.
- Mid: Run one bounded comparison with fixed holdout cases.
- Full: Require the accepted artifact and its baseline version before promotion.
- Monitoring: Watch tokens per case, total rollouts and the identities of lost cases.

**Confidence:** high

**Evidence:** MTRX-W49-BOUND-source_gist, MTRX-W49-BOUND-claims_and_bets, MTRX-W49-BOUND-mechanism_extraction, MTRX-W49-BOUND-reusable_pattern, MTRX-W49-BOUND-adoption_action, MTRX-W49-BOUND-risk_and_caveats, MTRX-W49-BOUND-systems_thinking, MTRX-W49-BOUND-transferable_principle, MTRX-W49-BOUND-falsification_test

## Reusable patterns

Save the trace that explains the invoice. A count of calls misses their sizes. A count of developer minutes misses work that ran while the clock was paused. Keep the individual cases too. Five passes out of six tells the person shipping the next version exactly how many responses still need reading.

## Action queue

**cost · prototype.** Lower total cost for the same accepted tasks, including failed attempts. Restore the previous output limit. Stop on the first lost acceptance case until the omitted output is understood.

**experiment · prototype.** Accepted outputs per fixed allowance of developer hours and per fixed allowance of total compute. Keep the existing routing rule while the second view runs offline. Stop the comparison if the historical records omit background compute or review time.

**eval · prototype.** Reject the over-limit fixture and preserve every required holdout case. Remove the candidate from consideration and keep the approved agent version. Stop if the evaluator cannot identify the baseline or distinguish tuning from holdout inputs.

## Framework-runtime scout

[Strands CLI 0.6.1](https://github.com/strands-agents/harness-sdk/releases/tag/harness-cli/v0.6.1) shipped the budget change on November 30. The evaluator [1.13.2 package](https://pypi.org/project/strands-agents-evals/1.13.2/) and the [CLI patch](https://github.com/strands-agents/harness-sdk/pull/6650) can be checked separately. Allow 30 minutes for the two saved candidates in signal 3. Promote the trial when an over-budget finalist loses to the eligible baseline in the saved validation fixture. Drop it if the target runtime cannot recover the reference measurement.

## Watchlist

Repeat the harness comparison on a weaker model that serves real traffic. The Freehand result changes direction there. Revisit when matched traces for that tier include both cost and the same acceptance tests.

## Archive notes

The weekend daily notes turned up an older healthcare configuration and preview builds. Their appearance in a new roundup supplied no new in-window measurement for this comparison.

## Sources reviewed

Discovery used seven daily Systems Briefs and the December 4 weekly AI digest. The shared catch-up sweep reached 208 of 222 registry surfaces. Release records dated inside this week supplied the Strands lead. Primary checks included the two papers, the METR pilot, [Microsoft’s worked example](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/agent-optimizer-in-microsoft-foundry-from-evaluation-to-a-better-agent/4576836), the published Strands packages and their implementation notes. The proposed portfolio trials are still on paper.
