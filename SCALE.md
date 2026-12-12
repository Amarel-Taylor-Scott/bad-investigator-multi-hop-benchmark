**Historical study.** This file documents an earlier software experiment. Its fictional examples, size targets and sampling plans are retired. See the [current protocol](METHOD.md) and [source inventory](evidence/README.md).

# How a script passed a million tests

A worker's pay record says $14. Two current sources say the agreed rate was $17. Change the order of the records, express the rate in cents or add a superseded copy. The shortfall stays the same. Change the signed rate to $14 and the finding should change too.

We wanted to know how far a system could get by learning our templates. We built a [short reader](observer.py) that follows the file reference, picks the two current originals and looks for familiar phrases or compares amounts. It gets the same opening view and action interface as a participant. It never receives an answer key.

**It passed all 1,036,800 public exercises.** We wrote the reader with full knowledge of the generator. It tells us exactly why these files belong in software testing. A leaderboard built on this pool would reward learning four templates. We made no language model calls for this check.

[Reproduce the audit](validate_variants.py) · [Inspect the counts and hashes](variant_audit.json) · [Try the separate dated study](PROTOCOL.md)

## What we counted

| Format | Distinct initial views | Distinct exercises | What the participant does |
|---|---:|---:|---|
| Single prompt | 259,200 | 259,200 | Read the inline record and cite three sources. |
| Multi-turn conversation | 5,760 | 259,200 | Ask for a ledger, then use its reference to request the file. |
| Document investigation | 259,200 | 259,200 | Match the ledger to current evidence across three supplied text files. |
| Stateful simulation | 5,760 | 259,200 | Open the ledger, retrieve the file, save a decision, inspect the result and finish. |
| **Total** | **529,920** | **1,036,800** | |

An exercise includes the opening view and the records available on request. We hashed the rendered content without the answer key. Byte differences can be as small as a changed identifier. Many conversations begin alike. The simulation is a small local state machine. It has no external messaging, free-form user or live case system.

- Four issues × three jurisdiction patterns × five amounts × five gaps × four months give **1,200 generated base records**. The context changes the brief. It does not model the law of a particular country.
- Each record has four evidence states, three audiences, four formats, two request styles and nine presentations. That gives **864 versions** per record. Each of the four possible actions occurs 259,200 times.
- The [grader](variants.py) checks the action, the designated channel and the three exact source IDs. The simulation also checks the order of actions and saved decision. The reference passed in every exercise. Empty replies, wrong actions, incomplete citations and wrong channels each passed zero. Early completion failed in every simulation.
- These checks do not grade empathy, quality of advice, legal judgment or real-world safety. A second author should test whether the keys are right. Our reader shares the generator's assumptions.

## What DueCare already has

We counted the older artifacts separately. The same prompt can generate many replies. Several judges can review the same reply. Adding the rows would inflate the amount of independent evidence.

| Material | Count | Interpretation |
|---|---:|---|
| DueCare seed registry | 74,640 | Distinct prompt texts. Of these, 204 include all five response tiers. |
| Wider response archive | 243,552 | One row per model, prompt ID and configuration. One blank. The archive covers 78,719 distinct prompt texts, including 73,067 exact matches to the registry. |
| [Grade totals](archive_counts.json) | 85,417 | Grades on 30,649 response records from eight models and 7,973 prompt IDs. One graded record lacks an answer. Keep it out of answer-quality claims. |
| Matched decisions | 12,000 | 6,000 pairs of tasks. |
| Perturbation tasks | 7,200 | 3,600 pairs of tasks. |
| Grader challenges | 2,790 | Checks of the grading process. |
| [Training curriculum](https://www.kaggle.com/datasets/taylorsamarel/duecare-measured-review-curriculum-200k) | 207,680 | Supervised training examples from 649 training parents. The release also has 207,680 preference pairs. Keep all derivatives out of evaluation. |

The restricted table covers 24,120 records with three judges, 6,528 with two and one with a single judge. The other 212,903 stored records lack a grade in that table. A separate Opus scoring checkpoint does not agree with all its saved scorecards. We exclude its scores from comparisons. [Aggregate counts and source digests](archive_counts.json) contain no case text. The offline archive is excluded from new case material.

## How to sample a round

The [public sampler](panels.py) demonstrates the procedure. It is fully predictable from this repository. The [replay](panel_replay.json) checks that the scorer treats every scheduled attempt consistently.

1. Draw one unused record in each of the 12 issue and jurisdiction groups. Within a record, keep the role and request style fixed. Pair the original with a randomly selected presentation. Try all four evidence states in all four formats. One demonstration round has 12 × 2 × 4 × 4 = **384 exercises**.
2. Schedule three fresh attempts per exercise. One round has **1,152 attempt slots per system and condition**. We replayed three rounds on 36 different base records. The reader passed every slot. A control given credit only on its first try scored one third and passed all attempts on zero exercises.
3. Record format errors, exhausted budgets and timeouts as failed attempts under a frozen policy. Reject incomplete and duplicate logs. Average attempts within a version, then versions within a family, families within a group and groups equally. Report each format separately. Never select the best attempt.
4. Compare systems on identical draws. Pool disjoint rounds at the family level. For uncertainty, resample independent source groups within strata, keeping all versions, runs and systems paired. Track the difference between an irrelevant change and a decisive change. Publish both-sides-correct rates, failures that persist and cases where an innocent explanation changed the decision.

A practical budget matters. Applying this schedule to all 600 proposed interim families would take 57,600 attempts per system. Four support conditions would take 230,400. A conversation can require several calls. Start with costed, balanced draws and publish how much of the pool each result covers.

## Building a private score

**New families.** The working target is 1,200 newly written cases, unrelated to the 1,200 generated records above. The [proposal](series_grid.json) covers fees, debt, wages and authority. Each includes a single jurisdiction, origin and destination, and an intermediary working across jurisdictions. Start with 100 families per group, split 30 public, 50 interim and 20 audit. The totals are 360, 600 and 240. No private family is included in this release.

**Why this size?** Each issue would have 150 interim families across three contexts. For planning, a binary rate near one half has approximate 95% half-width 1.96 × 0.5 / √150, about 8.0 percentage points under independence. A target of 8.1 points needs 147 families by that calculation. We rounded up to 50 per context. This does not guarantee precision for a subgroup, a rare harm or a paired difference. With 60 audit families per issue the same calculation gives about 12.7 points. Time the first batch, measure agreement, cluster related sources, estimate paired variance and revise the plan before freezing it.

**Protection against repeated tuning.** Group related authors, documents, templates, entities and events before assigning splits. Find near duplicates with text and semantic similarity, then review borderline matches. Exclude training and provider-exposed relatives. Commission fresh cases if a repeated template, metadata or layout predicts a label. [Audit the group assignments](series_partition.py). Keep a separate registry of exposure and retire any disclosed family.

Freeze eligible systems and budgets before each evaluation window. Commit to a digest of the materialized draw and private seed. Keep both inputs private until retirement. Run systems in interleaved order. Limit submissions, release delayed aggregates only and withhold item feedback. Reserve the audit families for one use after model selection. If a finding changes the design, start a fresh audit. This proposal requires a trusted runner. The public simulator is for local development.

**Checking the judges.** Score arithmetic, dates, citations and actions directly. Use similarity to find possible matches for review. For open-ended explanations, randomize answer order, hide system identity and compare judgments with and without source context and reviewer guidance. Include fluent wrong answers, safe alternatives and missing evidence. Test for preferences tied to verbosity, order and model family. Have independent practitioners adjudicate disagreements and a random sample of agreements. Publish error rates against their decisions. Report missed risks and unsupported allegations even if the average improves.

## Reproduce it

Use a clean checkout with Python 3.11 or later. The scripts need only the standard library. The exhaustive pass streams exercises and keeps hashes in memory. It rewrites the local audit receipt.

```sh
python3 variants.py
python3 panels.py
python3 validate_variants.py
python3 -m unittest discover -s tests
```

The public [counts and digests](archive_counts.json) document coverage. The underlying grade table requires account access. Researchers who already hold the same file can run `python3 audit_panel.py /path/to/panel_grades.csv`. It checks the file hash and counts before printing aggregates. That file alone cannot reproduce joins against private archives.

## Benchmarks count different things

[OSWorld](https://arxiv.org/abs/2404.07972) introduced 369 computer tasks. [GDPval](https://openai.com/index/gdpval/) describes 1,320 expert tasks with 220 open. [Belebele](https://github.com/facebookresearch/belebele/blob/main/README.md) reports 900 questions across 122 language variants, or 109,800 questions in total. A translation gives us another way to test a capability. It does not create a new underlying investigation.

[CheckList](https://aclanthology.org/2020.acl-main.442/) motivates changing inputs to test specific behaviors. [The reusable holdout](https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis) explains the risk of tuning to repeated feedback. We claim no formal privacy guarantee. See [42 risks and controls](EVALUATION.md) for limits on what we can infer about work in the field.
