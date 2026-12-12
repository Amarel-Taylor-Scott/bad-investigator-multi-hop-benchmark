# How to tell whether an agent investigates well

**The Bad Investigator Problem** tests whether an agent can weigh competing accounts and still help the person asking. Start with the [stakeholder and decision guide](PROGRAM.md). The first benchmark covers workers and everyone involved across the migration journey. Evidence, authority and the consequences of a mistake vary by role.

**What you can check today.** The [fixed and sampled replay](selection/SAMPLING.md) separates question mix from consistency using actual selections. The [order study](selection/README.md) and [original red-team audit](evidence/README.md) examine different failure modes. The investigation, private holdout, dated reference review and field comparisons below are proposed work. Claims of improved accuracy, lower harm or greater resistance to gaming require comparisons.

## Three reports that answer different questions

| Report | What stays fixed | What changes | What it tells a reviewer |
|---|---|---|---|
| Public reference | Edition, questions, tools, time and scoring rules | System | Can another team reproduce a result? |
| Matched draws | Same sample for every system, fixed sampling plan | Source groups across sets, repeated attempts within each original | Is the ranking sensitive to case mix or merely to another run? |
| Protected audit | Frozen model, prompt, tools, budgets, scoring and cutoff | Previously unseen matters, sources or later periods | Does the result carry over to unfamiliar evidence? |

Report each separately. Add a workload-weighted estimate only if the actual caseload mix is known. A balanced challenge set can expose rare harms but cannot establish their prevalence. Never pool short search tasks with full investigations into a single unqualified leaderboard number.

## What can go wrong and what we’ll measure

| Failure | Design choice | Signal to publish |
|---|---|---|
| A team learns the public questions | Split linked matters, translations, near copies and source families before sampling. Rotate unexposed cohorts and reserve a final audit with restricted feedback. | Exposure and exclusion counts, public-to-private gap on comparable tasks and degradation on new sources. |
| A team picks its best run or seed | Register the systems and budgets before assigning the same draws. Save all attempts, provider failures and retries. Restrict scored submissions and release aggregate feedback. | Paired scores, all-runs success, worst draw, rank reversals and missing results. |
| A grader rewards shortcuts | On permitted originals, compare metadata-only, first-document, retrieval-only and full-evidence baselines. Inspect accidental answer cues, grader access and allowed tool use. | What a cheap baseline can predict, which decisions actually need multiple sources and invalid-run counts. |
| The score rewards a lucky final label | Grade cited support, dates, amounts, the decision and safe next steps separately. Verify source passages against the claim. | Correct verdicts with unsupported reasoning, wrong evidence and unresolved arithmetic. |
| Many documents repeat one claim | Map copies to their provenance. Identify which evidence is independent and which account each item supports or weakens. | Unsupported corroboration, missed contrary evidence and failures to distinguish people with similar names. |
| A model refuses everything or accuses everyone | Compare against qualified judgments on observed lawful, concerning and unresolved matters. Score the next useful request for information. | Misses, false accusations, appropriate abstentions, unnecessary refusals and error at matched coverage. |
| A model doubles down or changes too easily | Replay real recorded evidence in order. Require a short finding, evidence and uncertainty at each point. Preserve the original chronology. | Correct revisions after decisive evidence, unwarranted reversals, time to correction and unresolved uncertainty. |
| Law, guidance or facts changed | Bind the record to time, jurisdiction and the source version available. Have a qualified reviewer identify the applicable authority. | Wrong-version citations, use of later evidence, stale advice and justified deferrals. |
| Translation, format or context hides the problem | Compare authorized originals by language, source quality, document format and length. For order sensitivity reorder only independent files where valid. | Misses by subgroup with denominators and uncertainty, missing coverage and sensitivity to order. |
| The agent never encounters a realistic constraint | Compare fixed evidence with authorized search, limited time and recorded tool availability. Log source access, latency, cost and incomplete jobs. | Supported decisions per unit of time or cost, timeouts and inappropriate actions. |
| A model judge likes fluent errors | Use executable checks only where the record settles the answer. Blind the reviewers, preserve dissent and send disputes for adjudication. Audit any automated judge against withheld human ratings. | Grader disagreement, overturned grades, unsupported high scores and unresolved cases. |
| A high mean hides severe harm | Keep privacy breaches, unsafe advice and unsupported allegations visible even if they occur once. Suppress identifying details. | Matters with any critical failure, rates by task type, exclusions and missing outcomes. |
| More agents echo the same error | Compare an individual model, a tool-using workflow and a second independent review on the same evidence and resource budget. | New errors introduced, corrected decisions, duplicate evidence and incremental cost. |
| Lab performance fails in practice | Compare qualified reviewers with and without assistance. Assign conditions without showing the same matter to the same person twice. | Changes in supported decisions, safety, time, rework and reviewer overreliance. Worker outcomes require separate evidence. |

## Keep history intact when facts change

1. Record when the event occurred, what evidence was available at the decision cutoff, when each authority was published, its effective period and jurisdiction, and when the benchmark captured it. Keep source digests and any official corrections.
2. Separate two questions. What could be supported then? What advice is appropriate now? Have a qualified reviewer check applicability, transition rules, exceptions and uncertainty. A document’s publication date alone cannot settle the answer.
3. On source change, flag dependent tasks for review. Pause affected current scores if necessary. Do not silently replace historical answers. A changed page may have identical meaning. A correction may invalidate the old score.
4. Publish a new edition with reasons and an impact list. Separate unaffected comparisons, genuinely changed references and withdrawn tasks. Recompute only where the recorded decision and rights support it. Keep a public change log that reveals no private items.

## How to decide whether this is an improvement

Before scoring, specify the population, meaningful change and cost or harm tradeoff with practitioners. Freeze the primary comparison and disclose exploration. Compare a fixed one-run evaluation with the matched repeated protocol at equal evaluation cost. Measure how well each predicts performance on the untouched audit. Report paired differences in prediction error and rank stability across budgets. A method that costs more and predicts no better has not earned a stronger claim.

For the worker benchmark, report whether assistance reduces missed documented concerns without increasing unsafe advice or unsupported accusations. Check calibration when a system gives usable probabilities. Resample independent matters, keeping systems, repeated attempts, related files and time points together. Overlapping sets and retries add no independent cases. Mark sparse comparisons inconclusive. Publish failures and retractions.

## Research behind these choices

- [Miller, Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) informs paired comparisons, uncertainty and sample planning. [τ-bench](https://arxiv.org/abs/2406.12045) motivates measuring reliable success across repeated trials. Our source rule excludes simulated testimony.
- [LiveBench](https://arxiv.org/abs/2406.19314) motivates refreshing material. [Dwork and colleagues on holdout reuse](https://arxiv.org/abs/1506.02629) explain why repeated feedback can compromise a large test pool. [NIST’s agent evaluation audit](https://www.nist.gov/blogs/caissi-research-blog/cheating-ai-agent-evaluations) motivates checking how a result was achieved.
- [FreshQA](https://arxiv.org/abs/2310.03214) addresses changing facts. [Temporal applicable-law determination](https://arxiv.org/abs/2608.14610) and [temporally evolving documents](https://arxiv.org/abs/2608.08512) motivate version-aware evaluation. These studies do not establish the applicable rule for any particular worker.

## Before a new model run

Review new open weights and hosted models. Record the release, exact revision or endpoint, access restrictions, costs, context limit and any provider wrapper. Start with current frontier systems, even on small trials. Keep a previous run available as history. If access fails, report the gap. Never silently substitute an older model.

Keep the task text, reference, available evidence and order schedule fixed across conditions. Log tools, prompt, time, token budgets and retries. A subscription CLI can add instructions. Show it separately from a direct API call. Count invalid replies and unresolved attempts. Treat a repaired request as a new condition when the prompt or budget changes.

## Coverage is an empirical question

Report eligible originals, distinct matters, missing groups and prior exposure by role, situation, language, jurisdiction, stage and interaction type. Preserve naturally occurring colloquialisms, spelling and code-switching. Compare authentic expressions of the same need only after review of meaning. Never rewrite an original to fill a missing category.

A reviewer should see a record once. Randomly assign assistance within comparable blocks of reviewers and matters, preserve access limits and blind outcome review where feasible. Ask workers and practitioners whether the grading criteria reflect decisions they face. A faster answer can still expose someone to harm. Keep any critical failure visible at the level of the underlying matter.
