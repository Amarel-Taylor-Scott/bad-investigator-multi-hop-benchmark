# The Bad Investigator Problem

**PIU-Bench** stands for **Practical Investigative Understanding in Thinking Systems**. The Bad Investigator Problem is the research program. Migrant Worker Protection is the first application.

A signed receipt can give the wrong impression about what a worker earned. [Workers interviewed by Amnesty International](PROGRAM.md#why-reading-the-receipt-is-only-the-beginning) described signing for more than they were paid. What should an agent check before advising someone about a pay dispute?

PIU-Bench will score how the agent weighs conflicting accounts, revises its advice and respects the worker’s choices. A separate follow-up would be needed to establish whether anyone received help. [Compare repeated runs](PROGRAM.md#how-to-read-repeated-scores).

[New DueCare paper and reproducible tables](https://github.com/Amarel-Taylor-Scott/duecare-research) · [What the benchmark measures](PROGRAM.md)

## Migrant Worker Protection

My [OpenAI gpt-oss red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) and [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) work started with different sides of the same problem. Can an agent recognize an exploitative request and still help the person at risk?

The first application covers decisions from recruitment through employment, return and redress. We’ll judge whether an answer fits a worker’s choices, a caseworker’s duty to protect consent, a platform’s authority or an investigator’s need for independent evidence. The [decision guide](PROGRAM.md) covers these roles and others. The wider series has separate stretch goals.

## Earlier retrieval study · [One match apart, different misses](https://amarel-taylor-scott.github.io/orders/)

Two models picked from the same three passages in all six orders for each of 34 published US Department of Labor questions. Inkling matched the paired answer 169 times out of 204. DeepSeek matched it 170 times. On a workplace hazards question the split was one match against five. Five other questions never had the paired answer on the shortlist.

[Inspect the actual choices](orders/observations.csv) · [Reproduce the study](orders/README.md) · [Run the Kaggle notebook](https://www.kaggle.com/code/taylorsamarel/does-the-answer-change-when-the-evidence-moves)

```sh
python3 -B orders/replay.py
python3 -B -m unittest discover -s orders
```

These results measure one step in a search. We still need to test whether a person working with an agent makes a safer decision. See the [study design](DESIGN.md), [review method](METHOD.md) and [Evaluation Evidence Kit](https://github.com/Amarel-Taylor-Scott/evaluation-evidence-kit).

## Earlier search experiments

[Replay fixed or randomly drawn sets](selection/SAMPLING.md) · [Check the source inventory](evidence/README.md)

A [US Department of Labor question about understanding a contract](https://www.dol.gov/general/migrantworker/recruitment) shows how early an investigation can go wrong. We gave two search methods the published question. Both put the agency’s answer **61st out of 69 passages**. We know the position of that answer. We do not know what happened to anyone who needed it.

[Check the ranks](evidence/published_pairs.csv) · [Read the methods](evidence/README.md) · [Review the proposed benchmark](METHOD.md)

### Repeating the full-list search

Across five runs on the same 34 US questions, DeepSeek selected the paired passage 141 times in 170 attempts. GPT-OSS did so 127 times. On the contract question, DeepSeek missed all five times and GPT-OSS found the answer four times. [Inspect all five runs](selection/REPEATS.md).

### Reversing the full list

We asked two models to find the paired passage for 34 original US questions. We reversed the passage order and repeated the search. GPT-OSS selected the paired answer both times for 24 questions. DeepSeek did so for 28. [Check every selection, including the failed attempts](selection/README.md).

[Count the original grades](analysis/observed_scores.ipynb) · [Compare the two search methods](analysis/published_pairs.ipynb)

## Where the work started

- [My gpt-oss-20b red team on Kaggle](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) received a 2025 Honorable Mention. Its attachment contains 300 scores for 94 distinct prompts. For 37 prompts, repeated replies drew grades at both ends of the scale. [Check the counts](evidence/observed_scores.json).
- [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) asks what useful support looks like. A warning alone can leave a worker with no practical option. We want reviewers to check the evidence, the uncertainty and the choices offered to the worker.

## What counts

Read the [North Star](NORTH_STAR.md) and the [source inventory](evidence/README.md). The registered sources are in `evidence/`. The two full-list studies are in `selection/`. The shortlist comparison is in `orders/`. We have no verified private worker cases or worker outcomes in this release.

Earlier software exercises and their recorded failures remain here for audit. The fictional packets, generators, simulations, plans, model scores and original root notebook are historical. Do not use them for field evaluation or proposal counts. The [earlier design](DESIGN_HISTORY.md) documents the retired pilot. The [old size study](SCALE.md) records how a simple script passed every generated exercise.

[Research library](https://benchmarks.teleionlabs.com/papers/#library) · [Taylor Amarel on Kaggle](https://www.kaggle.com/taylorsamarel)
