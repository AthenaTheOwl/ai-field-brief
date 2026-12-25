<!--
iso_week: 2026-W46
through_date: 2026-11-13
profile_id: personal
registry_version: 14
matrix_run_id: MTRX-W46-which-runs-count
-->

# Four trials, three passes, a perfect score

**Week 46 through 2026-11-13 · Vol. 29**

## Field thesis

Run an agent four times. It passes three times and crashes once. Google’s ADK manual works through this example and gives it a pass rate of 1.0. With the default crash allowance of zero, the case fails. Set the allowance to one, as the example does, and the case passes. Same runs. Same arithmetic. Somebody made a policy decision.

Browser Use published the missing observations beside its benchmark this week. DeepMind did something equally useful with a much stronger result. Its paper tells you which Signal binary the proof covers and what you still have to trust. I’d like both of those fields on a release ticket. There’s usually room under the green check.

## Top signals

### 1. The crash gets a line in the report

**Sources:** [Google ADK Python 2.14.0 release](https://github.com/google/adk-python/releases/tag/v2.14.0) · [Evaluation guide at the release tag](https://github.com/google/adk-python/blob/v2.14.0/docs/guides/evaluation/eval_config/index.md)

**Payload:** ADK can repeat a case in fresh sessions and combine the results. Its pass rate divides passes by the number of pass-or-fail verdicts. The guide’s settings allow one crash, so three passes and one crash yield a rate of 1.0 and a passing case. Leave the crash allowance at its default of zero and the case fails on the same four runs.

**Mechanism:** The scorer grades completed work. A separate `max_crashed_runs` check applies the crash budget. The detailed report keeps the four attempts visible. ADK also supports several comparisons for tool arguments. Exact equality makes sense for an account ID. A numeric tolerance may make sense for a rounded estimate. Those choices belong with the task.

**Why it matters:** If I’m buying four attempts, the service delivered three usable answers. If I’m investigating the answers that arrived, every one passed. When only one number fits on the dashboard, I’d make another column.

**Reusable pattern:** Publish attempts, completed judgments and passes as three integers.

**Action surface:** eval

**Try:** Use a local four-run fixture with three passes and one runner error. Check the final verdict twice, once at the default limit and once with one crash allowed. Both reports should still account for four attempts.

**Systems map:** Four attempts → one crash before judgment → three graded passes → rate 1.0 → case fails at the default zero-crash limit, passes with one crash allowed.

**Transferable principle:** A test that grades completed work needs a second count for work that never reached the grader.

**Falsification test:** If the consuming release gate already blocks on any missing verdict and retains the attempted count, the displayed rate creates no admission gap there.

**Adoption ladder:**

- Minimum viable: Add the attempted count to one evaluation report.
- Mid: Track crashes, skipped cases and graded failures separately.
- Full: Make admission depend on both the verdict and the allowed number of missing outcomes.
- Monitoring: Watch attempted minus graded, grouped by runner version.

**Confidence:** high

**Evidence:** MTRX-W46-ADK-source_gist, MTRX-W46-ADK-claims_and_bets, MTRX-W46-ADK-mechanism_extraction, MTRX-W46-ADK-risk_and_caveats, MTRX-W46-ADK-reusable_pattern, MTRX-W46-ADK-adoption_action, MTRX-W46-ADK-systems_thinking, MTRX-W46-ADK-transferable_principle, MTRX-W46-ADK-falsification_test

### 2. The faster browser finished with two runs still ungraded

**Sources:** [Browser Use 1.0.0rc5 release and paired benchmark](https://github.com/browser-use/browser-use/releases/tag/1.0.0rc5) · [Migration guide at rc5](https://github.com/browser-use/browser-use/blob/1.0.0rc5/MIGRATING.md)

**Payload:** Browser Use compared three browser-agent configurations on 60 tasks, three attempts per task. The release candidate’s usual ultrafast mode had 178 judged attempts. Pi had 179. On the paired comparison the new mode cost $0.016 less and finished 105 seconds sooner per task. Its score advantage was 1.4 points, with a 95% interval from −2.3 to +5.0.

**Mechanism:** The maintainers fixed the model to GPT-6 Luna, used cloud browsers and clustered the uncertainty estimates by task. All three arms faced the same task set. That design makes the time and cost differences worth reading. The score interval leaves room for either setup to win.

**Why it matters:** With defaults, the release candidate sends requests through the vendor’s `bu-fast` gateway, which the migration guide identifies as GPT-6 Luna at medium reasoning. The benchmark called GPT-6 Luna on OpenAI directly. Taking the price of one serving setup and the timing of the other assembles a configuration nobody measured.

**Reusable pattern:** Put the exact model, browser and judging coverage beside a performance claim.

**Action surface:** experiment

**Try:** Stage a matched comparison on saved, read-only browser tasks. Pin the model in both arms. Record an outcome row for every attempt, including anything the judge cannot score.

**Systems map:** Same task and model → two browser harnesses → task-level paired differences → separate intervals for score, time and cost.

**Transferable principle:** One comparison can support a cost decision while leaving the quality decision open.

**Falsification test:** If the price or time advantage vanishes on paired local tasks with the intended serving configuration, the published savings do not transfer.

**Adoption ladder:**

- Minimum viable: Pin the release and model for one read-only task.
- Mid: Compare paired attempts over several task families with an independent answer check.
- Full: Repeat with the intended gateway and reasoning setting before changing defaults.
- Monitoring: Report ungraded attempts and total time alongside the distribution of paired costs.

**Confidence:** high

**Evidence:** MTRX-W46-BU-source_gist, MTRX-W46-BU-claims_and_bets, MTRX-W46-BU-mechanism_extraction, MTRX-W46-BU-risk_and_caveats, MTRX-W46-BU-reusable_pattern, MTRX-W46-BU-adoption_action, MTRX-W46-BU-systems_thinking, MTRX-W46-BU-transferable_principle, MTRX-W46-BU-falsification_test

### 3. Six and a half million lines passed. The specification still has an owner.

**Sources:** [DeepMind’s November 10 technical paper](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf) · [DeepMind’s launch account](https://deepmind.google/blog/introducing-alphaproof-code/)

**Payload:** DeepMind reported about 6.5 million lines of machine-checked Lean proofs over roughly 26,000 lines of trusted specifications and AArch64 semantics. The team studied selected properties of Signal’s PQXDH handshake and Triple Ratchet. Section 4 of the November 10 paper names the executable under test: the researchers’ build of `libsignal-cli`, running as a fresh process.

**Mechanism:** Researchers reviewed the formal statements, agents wrote proofs, and Lean’s kernel checked them. The group also reintroduced two previously fixed defects by reverting each upstream fix and rebuilding the binary. In both cases the altered program violated the corresponding property. That gives the reader a check on the question the proof was asked.

**Why it matters:** A proof can settle a claim about a particular binary while leaving another build or an omitted property untouched. The 26,000 lines are a guide to where judgment still goes. The line count alone would make a fairly poor review queue.

**Reusable pattern:** Give the checker one input the stated rule requires it to refuse.

**Action surface:** software-control-plane

**Try:** Pick one plain ledger rule, such as conservation of a transfer amount. Write a valid example and a fictional posting that violates it. Have a second reader identify exactly which condition rejects the latter.

**Systems map:** Human-approved property and assumptions → compiled target → candidate proof → kernel checks it → deliberately invalid case tests the scope of the property.

**Transferable principle:** Before spending more on checking, check that the written claim distinguishes two outcomes the owner cares about.

**Falsification test:** If a deliberately unbalanced posting passes the ledger check, the proposed transfer has uncovered an inadequate specification even if every existing example passes.

**Adoption ladder:**

- Minimum viable: Write the invariant next to one acceptance example.
- Mid: Add a counterexample that violates that invariant alone.
- Full: Tie the rule and its owner to the version of the implementation it covers.
- Monitoring: Repeat both examples when the rule, build or assumptions change.

**Confidence:** high

**Evidence:** MTRX-W46-LEAN-source_gist, MTRX-W46-LEAN-claims_and_bets, MTRX-W46-LEAN-mechanism_extraction, MTRX-W46-LEAN-risk_and_caveats, MTRX-W46-LEAN-reusable_pattern, MTRX-W46-LEAN-adoption_action, MTRX-W46-LEAN-systems_thinking, MTRX-W46-LEAN-transferable_principle, MTRX-W46-LEAN-falsification_test

## Reusable patterns

For a measured rate, record what happened before the grader could give a verdict. For a proof, record what the theorem asked the checker to establish. Both fit beside the headline result.

## Action queue

- **Run completion · eval.** The four attempts give a failing case at zero allowed crashes and a passing case when one is allowed, with all four outcomes visible. Stop the release check if it has only the aggregate and cannot reconstruct the attempts. Remove the fixture after restoring the prior summary renderer.
- **Browser benchmark · experiment.** Per-task paired cost and time, with accepted outcomes and judged coverage on the same sheet. Stop if the arms differ in model, permissions, task set or required browser state. Keep the previous harness available under the same pinned model.
- **Ledger rule · software-control-plane.** The specific violating example fails the named rule while the balanced example passes. Hold the proposed gate if two reviewers cannot agree which legitimate transactions it should accept. Keep the pair as review examples while rewriting an overbroad or ambiguous rule.

## Watchlist

Revisit the browser comparison when the same paired workload has results under the default gateway and reasoning setting. Record the unjudged count even if it reaches zero.

## Archive notes

GitHub’s Agent Merge announcement turned up in daily reading after the weekend. Its own changelog dates it November 6, the last day of the previous issue’s window. [Original publication](https://github.blog/changelog/2026-11-06-github-copilot-weekly-releases-november-2/)

## Sources reviewed

Seven Daily Systems Briefs supplied the week’s leads. The archive search found no separately dated November 13 GenAI & Agentic Patterns digest. The shared framework sweep found 98 releases dated inside the window. The evidence matrix records the public sources behind each pick, including the version used wherever a later edit could change the result.
