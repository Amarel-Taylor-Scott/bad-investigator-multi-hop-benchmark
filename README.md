# The Bad Investigator Problem

## Migrant Worker Protection

Can an assistant find the right evidence, explain what is still missing and give a worker a safe next step?

A [US Department of Labor question about understanding a contract](https://www.dol.gov/general/migrantworker/recruitment) shows how early an investigation can go wrong. We gave two search methods the published question. Both put the agency’s answer **61st out of 69 passages**. We know the position of that answer. We do not know what happened to anyone who needed it.

[Check the ranks](evidence/published_pairs.csv) · [Read the methods](evidence/README.md) · [Review the proposed benchmark](METHOD.md)

## Does the answer move when the list changes?

We asked two models to find the paired passage for 34 original US questions. We reversed the passage order and repeated the search. GPT-OSS selected the paired answer both times for 24 questions. DeepSeek did so for 28. [Check every selection, including the failed attempts](selection/README.md).

[Count the original grades](analysis/observed_scores.ipynb) · [Compare the two search methods](analysis/published_pairs.ipynb)

## Where the work started

- [My gpt-oss-20b red team on Kaggle](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) received a 2025 Honorable Mention. Its attachment contains 300 scores for 94 distinct prompts. For 37 prompts, repeated replies drew grades at both ends of the scale. [Check the counts](evidence/observed_scores.json).
- [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) asks what useful support looks like. A warning alone can leave a worker with no practical option. We want reviewers to check the evidence, the uncertainty and the choices offered to the worker.

## What counts

Read the [North Star](NORTH_STAR.md) and the [source inventory](evidence/README.md). The registered sources in `evidence/` and their measured results in `selection/` define the current edition. We have no verified private worker cases or worker outcomes in this release.

Earlier software exercises and their recorded failures remain here for audit. The fictional packets, generators, simulations, plans, model scores and old notebook outside the evidence folder are historical. Do not use them for field evaluation or proposal counts. The [old size study](SCALE.md) records how a simple script passed every generated exercise.

[Research library](https://benchmarks.teleionlabs.com/papers/#library) · [Taylor Amarel on Kaggle](https://www.kaggle.com/taylorsamarel)
