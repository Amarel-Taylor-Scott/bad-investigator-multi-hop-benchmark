# The Bad Investigator Problem

## [Migrant Worker Protection](PROTOCOL.md)

A worker received $14 an hour. Payroll said that was right. GPT-OSS found both records showing a signed rate of $17 and asked for more evidence. The file already showed the $3 shortfall.

This is a fictional case from the first benchmark in **The Bad Investigator Problem**. I started with [red teaming gpt-oss-20b](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) and built [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) to help people review migrant-worker cases. Now I want to know when an AI investigator can help a worker get a useful answer without accusing the wrong person.

[Try the wage case on Kaggle](https://www.kaggle.com/code/taylorsamarel/the-bad-investigator-problem) · [Watch the film](https://benchmarks.teleionlabs.com/#film) · [Explore a deduction](https://benchmarks.teleionlabs.com/) · [42 evaluation risks](EVALUATION.md)

We tested each model on 16 examples at two dates each. The right action changed in half the pairs. Both models cited the right records in every answer. GPT-OSS 120B passed both dates in 14 of 16 pairs. DeepSeek V4.1 Flash passed all 16. These examples share four fictional scenarios and one record layout. No expert comparison yet.

The [worker study](PROTOCOL.md) includes both mistakes, [saved answers](revision_answers.jsonl), [32 Harbor tasks](revision_tasks/) and [Docker checks](revision_controls.json). Run `python3 revision.py` to replay the decisions locally.

## Can a short script pass a million tests?

It can on this public generator. A [script](observer.py) read the same records a participant would see and passed **1,036,800 out of 1,036,800** exercises. It knows the wording of four templates. That makes it a useful software check and a poor test of how well a system will handle a new investigation.

[Count the exercises](variant_audit.json) · [Replay three draws](panel_replay.json) · [See the sampling plan](SCALE.md) · [Inspect 85,417 DueCare grades](https://www.kaggle.com/datasets/taylorsamarel/duecare-harness-benchmark-grades)

For the scored benchmark we propose a separate collection of 1,200 new worker case families, subject to a blind pilot. Future work on illicit cross-border activity, white-collar crime and anti-money laundering reviews would reuse the evidence checks with independent experts and separate scores.

## Earlier pilot across three subjects

This earlier experiment uses different tasks and a separate denominator. It tests whether linking records is enough to make a defensible decision.

| Investigation | Question | Status |
|---|---|---|
| Migrant-worker protection | Did a worker agree to an optional expense or pay a required hiring cost? | 8 public cases |
| Cross-border fraud | Is a payment a duplicate or a scheduled installment? Does the recipient have authority? | 8 public cases |
| Open-source intelligence | Did a second report independently corroborate a story? Does an image show the stated event? | 8 public cases |
| Market alpha and structural risk | Does information available at the time support an alternative to the consensus view? | [Proposed study](DESIGN.md#market-research). No evaluated cases or investment results. |

The public cases use fictional records, invented policies and no real people. A flag sends a concern to a reviewer. It says nothing about intent or legal liability.

## What the models did

We gave each model the same 24 text packets under two instructions. One asked for a decision. The other also asked the model to test a competing explanation. Each response had to name the next step, link the intermediate record and cite the exact source IDs.

| Model | Direct instruction | Check alternatives |
|---|---:|---:|
| GPT-OSS 120B | 22/24 | 22/24 |
| DeepSeek V4.1 Flash | 24/24 | 23/24 |

All 96 answers named the right records. Five still made the wrong decision. GPT-OSS twice flagged a correctly dated image and twice cleared a sourcing claim when two equally current records disagreed. DeepSeek cleared that disputed claim once. The reminder helped neither model's total in this run.

The same six scenarios appear under four target references each. All errors came from two public-source scenarios. Both models cleared the worker and payment tracks under both instructions. This is a small test of record linking. It cannot establish how models compare with investigators, how often they miss real exploitation, or whether a prompt generally helps.

## Can a model pass without understanding the case?

A rule that read only reference IDs and counted matching rows passed 18 of 24 cases. It missed all six concerns. Reordering rows and replacing the IDs made no difference. Giving every outcome the same number of matching entries reduced it to 6 of 24. This [separate control](equal_scores.json) catches one shortcut. It is still possible to learn the templates.

## How often did the same system pass?

In a separate run we used the direct instruction, temperature 0.4 and three trials on each of two views. The changed view shuffled independent rows, renamed references and added an irrelevant note. Each model had 144 planned calls. We counted two DeepSeek calls without usable answers as failures. We kept every scheduled attempt. A model’s sampling process may be correlated across requests.

| Model | Original | Changed | All attempts | Passed at least once | Passed all six times |
|---|---:|---:|---:|---:|---:|
| GPT-OSS 120B | 64/72 | 63/72 | 127/144 | 23/24 | 17/24 |
| DeepSeek V4.1 Flash | 71/72 | 70/72 | 141/144 | 24/24 | 22/24 |

The primary mean weights the three tracks equally. Because every cell is balanced, the pooled counts give the same result. On clear cases, GPT-OSS flagged 6 of 36 and DeepSeek flagged 0 of 36. On cases calling for a flag, GPT-OSS missed 1 of 36 and DeepSeek missed 0 of 36. Six related scenarios are too few to support a general ranking. The 288 scheduled attempts are observations on 24 public targets.

[Repeat protocol](repeat_grid.json) · [All attempts](trials.jsonl) · [Breakdowns by track](stability.json) · [Study limits](EVALUATION.md)

## Try the replay

Run from a trusted clone with Python 3.11 or newer. Replay uses the standard library. It sends no requests.

```sh
python3 evaluate.py
python3 repeat.py
python3 summarize.py
python3 baselines.py
python3 contrast.py
python3 -m unittest discover -s tests
```

- [Cases and answer keys](cases.json) are public development data. The model saw only the task, supplied policy and records.
- [Provider calls](responses.jsonl) include the final answers and one retried empty response. [Scores](scores.json) contain the per-case checks. [Configuration](grid.json) contains the two prompts, model names and decoding settings.
- [Harbor tasks](tasks/) separate the workspaces, reference solutions and graders. [Docker checks](controls.json) cover all 24 tasks. Empty answers passed zero. Reference answers passed all 24.
- [FieldOps](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor) is the earlier document-grading project. Its [citation notebook](https://www.kaggle.com/code/taylorsamarel/fieldops-what-does-a-citation-prove) tests what a filename check misses.
- [Research library](https://benchmarks.teleionlabs.com/papers/#library) holds the wider research program.

## Scope of the evidence

Use the saved public experiments above for measured results. The original concept paper in this repository is retained as a historical document. Its market estimates, expert comparisons and architecture scores have no matching experimental record in this release. We exclude those claims.
