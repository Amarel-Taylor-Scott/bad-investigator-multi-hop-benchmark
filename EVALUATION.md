**Historical study.** This file documents an earlier software experiment. Its fictional examples, size targets and sampling plans are retired. See the [current protocol](METHOD.md) and [source inventory](evidence/README.md).

# What would make an investigation score worth trusting?

Start with a worker whose pay is short. A reviewer needs the best supported explanation, a plausible alternative, the next record worth obtaining and a safe way to explain uncertainty. A leaderboard that rewards naming files can miss every one of those goals.

This is a design review and a proposed validation protocol. Our measurements cover the published synthetic pilot only. The risk register combines observed failures, risks documented in the literature and project-specific hypotheses to test. No list anticipates every future way to game a benchmark.

## A shortcut we could measure

We removed the words from the decision rule. It followed reference codes and counted the matching register rows. With no match it requested a record. With several it asked for reconciliation. With one it always cleared the case.

| Test | Full passes | Source lists correct | Concerns missed |
|---|---:|---:|---:|
| Original pilot | 18/24 | 24/24 | 6/6 |
| New IDs, shuffled rows and an irrelevant note | 18/24 | 24/24 | 6/6 |
| Two register entries for every outcome | 6/24 | 24/24 | 6/6 |
| Equal entries plus the same perturbations | 6/24 | 24/24 | 6/6 |

The rule could get 75% while missing every case that called for a flag. Matched counts cut it to 25%, the rate of always choosing one of four balanced actions after getting the links right. A blind guess of the complete response would also have to guess the IDs. This control only addresses one mechanism. Repeated phrases, disagreement between two descriptions and explicit missing-value language can still give away the label.

Run `python3 baselines.py` and `python3 contrast.py`. Compare [the original result](baseline_scores.json) with [the matched-count result](equal_scores.json). The latter is a diagnostic revision. The primary cloud run used the original cases. The [citation notebook](https://www.kaggle.com/code/taylorsamarel/fieldops-what-does-a-citation-prove) demonstrates a different failure in our earlier grader. Keeping a filename and removing a supporting line left all 46 passing answers intact.

## How to read the evidence

[CheckList](https://aclanthology.org/2020.acl-main.442/) separates minimum-function tests, invariance tests and changes that should move the answer. [HANS](https://arxiv.org/abs/1902.01007) shows why a system can do well by taking shortcuts. The [construct validity review](https://papers.neurips.cc/paper_files/paper/2025/hash/1967e0fc3aa6cbbace562f5cb8e3954e-Abstract-Datasets_and_Benchmarks_Track.html) asks whether a benchmark measures the ability it advertises. Our register-count result is a reason to insist on all three forms of evidence.

### Why a high score may fail to transfer

| Failure mode | How it can happen here | Test or control |
|---|---|---|
| 1. Wrong target | The answer names a source that contradicts the conclusion. | Score the claim, supporting span, inference and next step separately. |
| 2. Closed packet | All relevant documents are handed to the model. | Include a search task with irrelevant files, limits on queries and missing sources. |
| 3. Single-turn bias | A worker adds a receipt later. The system never has to update. | Reveal one new fact. Log what it changed and whether the old advice was withdrawn. |
| 4. Thin task variety | Many variants share one underlying story. | Count independent scenario families. Reserve new authors and document formats. |
| 5. Synthetic regularity | Clean IDs and English labels make links unnaturally easy. | Test OCR, aliases, partial dates, currency conventions and translated records checked by fluent reviewers. |
| 6. Distribution shift | A familiar policy or country dominates. | Reserve time periods, jurisdictions, language pairs and source types. [WILDS](https://proceedings.mlr.press/v139/koh21a.html) motivates explicit shift tests. |
| 7. Artificial prevalence | A balanced set makes every fourth decision a flag. The deployment rate may be far lower. | Publish balanced diagnostics and reweight across stated prevalence scenarios. Never invent a deployment rate. |
| 8. Wrong cost of error | An unsupported accusation and one delayed referral have equal weight. | Report both event rates and stakeholder-reviewed costs. Leave high-impact failures visible. |
| 9. Missing human workflow | Reviewers spend more time undoing plausible mistakes. | Measure time to verified resolution, correction work, overrides and escalations. |
| 10. No abstention cost | A system sends every case to a human and looks safe. | Report coverage, accuracy among resolved cases, referrals per workload and unresolved high-risk cases. |
| 11. Wrong audience | An investigator receives useful detail while a worker gets unusable advice. | Blindly rate separate worker, moderator and investigator responses for clarity and safe action. |
| 12. Expertise claims | Beating a generic baseline is described as beating experts. | Compare with trained reviewers using the same source access, instructions and time budget. |

An example outside this domain illustrates the difference. In a [2025 randomized study of experienced developers](https://arxiv.org/abs/2507.09089), allowing the tested AI tools increased completion time by 19% in that setting. That estimate belongs to the study population and time period. It does not estimate the effect on investigators.

### Contamination and leaderboard gaming

[LiveBench](https://arxiv.org/abs/2406.19314) illustrates refreshable evaluation. [Dwork and colleagues](https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis) explain why repeated adaptive use of a holdout can invalidate conclusions. New random seeds alone cannot prevent either problem.

| Failure mode | Example | Test or control |
|---|---|---|
| 13. Direct contamination | A public notebook includes the test answer. | Retire its family from private use. Check normalized hashes, near duplicates and authorship. |
| 14. Indirect contamination | The same example reappears translated or paraphrased. | Cluster by event, entity, source lineage and template. Review borderline matches manually. |
| 15. Generator leakage | The same author or generator leaves a fingerprint. | Train a template-only and author-style classifier on development data. Hold out whole sources of style. |
| 16. Answer-shaped metadata | A path, PDF heading, color, precision or row count predicts the action. | Run headers-only, count-only, numerical, color-only and attachment-presence baselines. Balance within family. |
| 17. Correlated testimony | Several reports copy one dispatch. | Use a provenance graph and a matched independent account. Count independent observations. |
| 18. Answer-position bias | The newest row always appears first. | Randomize order across matched cases. Keep timestamps and priorities intact. |
| 19. Shared infrastructure clues | A generator exposes answer states through cache keys or artifact names. | Give the agent an opaque workspace without tests or answer keys. Inspect exactly what it can read. |
| 20. Adaptive leaderboard tuning | Prompt authors learn the holdout from small score changes. | Rate-limit scored submissions, round provisional feedback, suppress tiny slices and reserve a one-use audit. |
| 21. Provider exposure | A private example is used for prompt tuning at an external service. | Record every delivery and retention term. Keep private evaluation inside the agreed environment. Retire exposures. |
| 22. Selective reporting | A team publishes the one seed or provider that helped. | Commit model list, prompt variants, stopping rule and primary estimand first. Keep null and failed runs. |
| 23. Repeated attempts as free compute | A system picks one correct answer out of many. | Report one-attempt expected performance and cost. Require a declared selection rule for multi-attempt results. |
| 24. Moving goalposts | Test items are changed after the leaderboard is seen. | Freeze the version. Review defects blind, publish a change log and rescore all systems on the same release. |

### Graders, agents and measurement

[OpenAI’s SWE-bench review](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) documents flawed test cases and exposure in a coding benchmark. [AI Agents That Matter](https://arxiv.org/abs/2407.01502) discusses cost, shortcuts and reproducibility. [The MT-Bench judge study](https://arxiv.org/abs/2306.05685) examines judge biases. None establishes our error rates.

| Failure mode | Example | Test or control |
|---|---|---|
| 25. Grader too strict | A good answer uses a different valid source or equivalent unit. | Collect acceptable alternatives. Test human-written correct answers and unit conversions. |
| 26. Grader too permissive | A generic rationale still passes. | Keep the file and remove support. Change the amount, person, party or effective date in isolation. |
| 27. Fragile parsing | Markdown hides an otherwise readable answer. | Publish strict machine validity, normalized diagnostics and action accuracy separately. |
| 28. Judge bias | A longer answer or familiar model style wins. | Blind identity, swap order, strip boilerplate and compare against independent expert labels. |
| 29. Ambiguous gold answer | Two reviewers read “authorized” differently. | Require independent labels, reliability by class, disagreement notes and a defined adjudication path. |
| 30. Unsupported certainty | A model assigns 99% confidence to a guess. | Collect probabilities before reveal. Score Brier loss, coverage and reliability by outcome. |
| 31. Reward gaming | The system learns to satisfy output checks with no evidentiary support. | Score externally observable state and claim support. Compare strong references and plausible wrong answers. |
| 32. Tool and prompt confounding | A different search index is credited to a stronger model. | Cross model, scaffold, tools and retrieval conditions. Log versions. Keep a common-budget lane. |
| 33. Infrastructure failure | An empty answer is dropped or retried until it passes. | Save attempts and errors. Count failures in the primary operational estimate. Report conditional results separately. |
| 34. Correlated errors | Three agents cite the same false report. | Measure shared-source errors and common model ancestry. Compare with a single-agent control. |
| 35. No latency or cost limit | A many-call system looks superior under an unlimited budget. | Record wall time, input and output tokens, tools and human minutes per resolved case. |
| 36. Hidden version drift | A hosted endpoint changes while the label stays the same. | Interleave conditions, log provider IDs and time, replay saved outputs, and rerun unchanged anchors on upgrades. |
| 37. Noise without fidelity | A perturbation accidentally changes the correct interpretation. | Reverse the mapping. Have reviewers verify meaning and reject ambiguous transformations before a run. |
| 38. Pseudoreplication | A hundred runs on one story are treated as a hundred new stories. | Weight by family. Resample families together. Report the number of independent groups. |
| 39. Multiple comparisons | The analyst searches dozens of prompts for a win. | Predeclare a primary contrast. Label other results exploratory or correct for multiplicity. |
| 40. Opaque aggregate | A high average conceals failure in one language or vulnerable group. | Publish the weakest group and error counts with uncertainty. Avoid ranking tiny slices. |
| 41. Label and source drift | A newer policy supersedes the cited clause. | Lock the applicable date and version. Include obsolete and future records as negative controls. |
| 42. Harmful feedback loops | A referral changes what becomes available as ground truth. | Sample cleared and flagged cases for later independent review. Record unresolved outcomes and selection bias. |

## How to build a harder evaluation

### Protect the holdout

Create a connected group for every case sharing a person or organization token, event, template, author, original source, translation or derived file. Assign the entire connected component to one partition before writing variants. If groups make the desired split infeasible, commission additional independent cases. Do not cut an existing family in two.

The first proposed benchmark is [Migrant Worker Protection](PROTOCOL.md). The working target is [1,200 fresh source families](PROTOCOL.md#building-the-first-benchmark), all about worker protection. Three jurisdiction patterns divide each issue into equal groups. See the [sample size calculation, sampling code and limits](SCALE.md). The public generator, historical archive, training material and all their relatives stay outside the scored pool. Earlier cross-border payment and public-source examples belong to a different diagnostic.

Proposed allocation per issue and jurisdiction pattern is 30 public, 50 interim and 20 final audit families. The 240 audit families across all groups would get a single use. Small subgroups are diagnostic only. If the audit changes the design, retire it and obtain a fresh one.

Run [the three-way release check](series_partition.py) on a private JSON list using the [required relation fields](split_grid.json) and [proposed allocation](series_grid.json). Each row supplies an opaque id, group, context, split, nonempty arrays of group identifiers and explicit exposure and interim-use flags. For example, a template shared only between interim scoring and audit still breaks the separation. The check rejects such overlap, any exposed private record and prior interim use of audit cases. The older [two-way check](partition.py) cannot tell those two private roles apart. These checks only validate declared metadata. Near-duplicate search, rights review and source inspection are separate. No private split exists yet.

### Randomize the right things

Use a committed private seed for a scored release and publish its digest before the run. Give every system the same materialized cases under matched budgets. Keep the seed and raw variants private until retirement. Never let teams choose a seed. Interleave systems and runs so a time-of-day service problem is less likely to coincide with one condition.

1. **Invariance.** Remap reference codes, shuffle independent lines, change layout and add a plausible irrelevant record. Preserve the evidence graph, units, dates and expected action. Keep an inverse mapping.
2. **Sensitivity.** Change one decisive fact while holding the rest fixed. Change a required course to one freely authorized, replace a copied report with independent testimony, or reverse a mandate date. Require both decisions to be right.
3. **Missingness.** Withhold the decisive document and check which document the agent requests. Give it the record and check whether the agent updates.
4. **Conflict.** Make two equally current records disagree. Then add a signed revision with a clear effective date. Check that uncertainty appears and resolves at the right times.
5. **Unseen settings.** Use new source formats, institutions and language pairs with independent authors. A shuffled copy never counts as a new independent case.

### Score repeated runs without giving free retries

For the first benchmark a track means one of the four worker case groups. The earlier diagnostic retained its three original subjects. Do not average results across different benchmarks.

For a binary full pass, average the planned trials within each view. Average the views within each target, the targets within each family and the families within each issue and jurisdiction pattern. Take the simple mean across these groups for the balanced headline. Separately publish a workload-weighted estimate only when a defensible workload mix exists.

On the earlier public 24-target diagnostic, each model has three attempts on each of two views per target. A target contributes between zero and one to the mean. Report how many targets passed all six attempts, how many passed at least once, the weakest track and the count of false flags, missed concerns, unresolved conflicts and failures. A target passing once in six merits one sixth of the expected score. It does not earn full credit. The all-six measure combines stability with perturbation tolerance. It is not an estimate of independent success probabilities.

[τ-bench](https://arxiv.org/abs/2406.12045) emphasizes repeated success. [Anthropic’s evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes getting a success from succeeding consistently. [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) covers paired estimation and clustered observations. We use repeated calls to characterize service behavior. Hidden test protection comes from disjoint cases, constrained feedback and retirement.

With enough independent families, compare systems by paired differences on the same draws. Bootstrap whole independent source groups within each stratum, retaining all targets, views and trials together. Use a prespecified interval and publish raw cluster counts. The public pilot has two families per track. We report what happens when one family is omitted, without presenting this range as a confidence interval. Before launch, use a blinded pilot to estimate variance, simulate power for the smallest material change agreed with practitioners and expand the case pool if precision is inadequate.

## The field test that could change our conclusion

Recruit independent practitioners who did not write the cases. Randomize which comparable cases they review with and without assistance. Counterbalance order, keep source access and time budgets comparable, and prevent a reviewer from seeing both versions of the same story. Separate the model-only, reviewer-only and assisted conditions. Score disputed cases blind to treatment.

| Track | Relevant outcome | Failure we must not hide |
|---|---|---|
| Worker protection | Can the worker explain the charge, identify a safe next step and get the right referral? | An unsupported accusation or a missed concern. Indicators are leads for assessment. See the [ILO guidance](https://www.ilo.org/publications/ilo-indicators-forced-labour-1). |
| Cross-border fraud | Does the reviewer resolve the payer, authority and invoice with less rework? | Flagging an authorized intermediary or merging unrelated firms. Measure false alerts at plausible base rates. |
| Open-source intelligence | Does the analyst trace each claim to an original source and date? | Mistaking repetition for corroboration. Follow the [Berkeley Protocol](https://digitallibrary.un.org/record/3973652/files/OHCHR_BerkeleyProtocol.pdf) for provenance and safety considerations. |
| Market research | Does a dated forecast improve over a frozen consensus or base-rate forecast? | Look-ahead, survivorship, repeated strategy search and backtest selection. See [The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf). No trading outcome has been measured. |

Report when better automated scores fail to improve reviewer decisions or increase review time. Do not claim deployment readiness without independent field evidence. The first trial should use consented, synthetic or appropriately cleared case material in shadow mode. No decision should affect a real worker, payment, investigation or trade.
