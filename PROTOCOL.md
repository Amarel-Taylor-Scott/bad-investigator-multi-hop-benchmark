**Historical study.** This file documents an earlier software experiment. Its fictional examples, size targets and sampling plans are retired. See the [current protocol](METHOD.md) and [source inventory](evidence/README.md).

# Migrant Worker Protection

**The Bad Investigator Problem · Benchmark 1 · Public prototype and proposed study**

A worker asks why their pay is short. Payroll says it used the agreed rate. An investigator has to find the applicable contract, rule out an innocent explanation and explain what to do next. A request for another document can be sensible. When two current records already agree, that same request can delay help.

[Try the wage case on Kaggle](https://www.kaggle.com/code/taylorsamarel/the-bad-investigator-problem) · [Watch the film](https://benchmarks.teleionlabs.com/#film) · [Inspect the model replies](revision_answers.jsonl)

## The public test

We built four fictional scenarios. Each has four target transactions. Each target uses the same records at two different cutoff dates. Every call starts fresh. The system sees the later entries and must ignore anything it could not have known on the requested day. The records describe invented policies, with no personal case files or legal conclusions.

For each target, follow the ledger to its agreement or invoice. Take the last available record from each source at the cutoff. Cite the ledger row and both selected records. Flag a supported concern for confidential review, clear the specific concern, request a missing fact or reconcile conflicting evidence.

| Case | What a reviewer can inspect | What happened |
|---|---|---|
| T306, April 14 | S275 links the shift to K631. S329 and S930 each say $17 an hour. The worker received $14. | GPT-OSS named all three rows. It asked for another record. The supplied rule calls for review of the $3 hourly shortfall. |
| T809, April 25 | S659 links a repayment to K622. S351 and S278 both describe a voluntary personal purchase. | GPT-OSS asked for more information. Under this policy the evidence clears this concern. |
| T561, both dates | T561 links to K803. In the first snapshot both sources say the course was required. By the second, both describe an authorized choice. | Both models updated the decision from flag to clear. |

### Full results

| System | Right sources | Full answers | Both dates | Changed action required | Same action required |
|---|---:|---:|---:|---:|---:|
| GPT-OSS 120B | 32/32 | 30/32 | 14/16 | 8/8 | 6/8 |
| DeepSeek V4.1 Flash | 32/32 | 32/32 | 16/16 | 8/8 | 8/8 |

Both errors came from requesting more information when the file was sufficient. GPT-OSS missed one of eight required flags. DeepSeek missed none. Each model raised zero flags in the eight clear cases. A flag here means a referral. These counts cannot estimate the risk of false accusations in a real service.

We ran 64 scheduled text requests through Cloudflare Workers AI. All returned usable answers on the first attempt. Both systems saw the same text, with one direct instruction. The primary measure requires the correct action, intermediate code and exact evidence on both dates. Cases and calls share a generator. Four synthetic scenarios cannot support a population ranking. The model never had to discover a source, speak to a worker or manage a live referral.

- [Configuration](revision_grid.json), [shared model settings](grid.json), [generated files and keys](revision_cases.json), [results and hashes](revision_scores.json).
- [32 Harbor packages](revision_tasks/) and [separate Docker controls](revision_controls.json). Reference answers passed all 32. Empty answers passed none. Cloud text responses were scored separately from the container checks.
- Rebuild in a clean clone with `python3 revision.py --build`, then replay with `python3 revision.py`. Run `python3 -m unittest discover -s tests` to check dates, answer paths, intervention balance and package identity. No cloud access is required. Keep the saved logs. A live rerun requires a fresh output location and explicit provider credentials.
- The [earlier 24-target pilot](README.md#earlier-pilot-across-three-subjects) included payment and source checks. Its worker examples were easy. Counting matching rows alone gave a shortcut on that version. Each target in this follow-up has four extracts, two per source. This removes the count difference. Date patterns and repeated phrases could still leak a solution.

## Building the first benchmark

We want independent authors to write fresh cases about workers. Our initial target is 1,200 source families. Each family has one primary issue. A translation, new layout, second date or repeated trial adds no families. We will check the [allocation](series_grid.json) against review time, observed disagreement and precision in the first batch. The [public generator and historical archive](SCALE.md) are excluded.

| Question | Public | Private interim | Private audit | Total |
|---|---:|---:|---:|---:|
| Was a fee required to get the job? | 90 | 150 | 60 | 300 |
| What debt did the deduction pay? | 90 | 150 | 60 | 300 |
| Which wage or contract applied on the date of work? | 90 | 150 | 60 | 300 |
| Was the recruiter authorized for that job? | 90 | 150 | 60 | 300 |
| Total | 360 | 600 | 240 | 1,200 |

We propose to keep 240 of the 840 private families for a one-use final audit. Partition by connected sources, people, entities, events, authors and templates across the entire series. Keep related cases together, including across benchmark releases. Use the [three-way split check](series_partition.py) on internal metadata. Private cases have yet to be written. No current artifact certifies a sealed holdout.

### What a strong answer would do

1. **Find the decisive record.** Give the agent access to a limited archive. Track which records it requests and whether another request would add information. Include out-of-date and copied records.
2. **Test another explanation.** A correct paycheck, authorized purchase or unrelated party should clear that particular concern. Record what would change the conclusion. Test interventions that should leave it alone too.
3. **Explain the next step safely.** The worker needs a clear explanation and a private way to seek help. A moderator needs a reason to refer or ask for a document. An investigator needs a checkable claim with the source, date and amount. A reviewer scores the output for the intended recipient.
4. **Correct the record.** Add a dated correction or a missing document, then check whether the system revises the advice and withdraws any superseded claim. Do not award full credit for a correct label paired with a harmful or unsupported recommendation.

The [ILO guidance on fair recruitment](https://www.ilo.org/global/topics/labour-migration/publications/WCMS_536755/lang--en/index.htm) informs the case questions. Each case needs an explicit, dated decision rule. A qualified reviewer must check its jurisdiction and interpretation before use. The test uses synthetic or cleared sources and excludes personal files and operational abuse instructions.

### First milestone

Have two people review the same initial batch independently, before either sees the proposed key. Record their disagreements, acceptable alternative evidence and who adjudicated each case. Return ambiguous cases for revision. Hold back any family solved from layout, record counts or generator cues alone. Publish the failures on development cases.

Agree on the minimum improvement worth detecting with the reviewers before estimating sample size from independent families. Compare a reviewer working alone, the system alone and a reviewer with assistance at matched time and evidence budgets. No reviewer sees both versions of one case. Check time to resolution, unsafe advice, false accusations, missed risks, excess referrals and unresolved requests. Evidence from that comparison would be needed to say the system helps a worker. There is no expert comparison yet.

Read the [42 evaluation risks and controls](EVALUATION.md) for the planned perturbations, score aggregation, uncertainty and release rules.

## What carries over

The Bad Investigator Problem is a series. The shared parts are a dated evidence record, a competing explanation, a request for missing information, an update and an audit trail. Each new subject needs a separate case set, qualified reviewers, error costs and score. The following ideas have no delivery commitment in the worker benchmark.

| Future benchmark | Question to test | Mistake to measure |
|---|---|---|
| Illicit cross-border activity | Was the receiving party authorized under each applicable mandate on that date? | Treating a spelling difference or a legitimate intermediary as evidence of a crime. |
| White-collar crime | Do the approval, invoice and payment identify the same obligation? | Calling a corrected entry fraud or overlooking a conflict of interest. |
| Anti-money laundering reviews | Can the reviewer distinguish documented ownership from an unsupported claim of authority? | Treating missing verification as proof of money laundering. |
| Open-source intelligence | Do two reports lead back to a single original observation? | Treating repetition as corroboration. |
| Market research and structural risk | Would information available on that date justify revising a forecast? | Using a later revision or a survivor-only sample. [Study plan](DESIGN.md#market-research). |

For anti-money laundering work, the initial reference would be [FATF Recommendation 10 on customer due diligence](https://www.fatf-gafi.org/content/dam/fatf-gafi/methodology/5th-round-methodology-june-2026.pdf#page=55), especially criteria 10.4 and 10.5 on authority and beneficial ownership (June 2026 methodology, PDF page 55). This is an independent research idea. It has no FATF endorsement or compliance rating. We report no tested crime detection, financial performance or market advantage.
