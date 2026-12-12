# One match apart, different misses

[Inspect the six orders](https://amarel-taylor-scott.github.io/orders/) · [Open the Kaggle notebook](https://www.kaggle.com/code/taylorsamarel/does-the-answer-change-when-the-evidence-moves) · [Download the observed choices](observations.csv)

A worker looking for help with a [workplace hazard](https://www.dol.gov/general/migrantworker/safety) could see different search results depending on which model selected the passage. We tried the same three candidate passages in all six orders. Inkling 2 Small picked the answer published with that question once. DeepSeek V4.1 Flash picked it five times.

For a [question about visa eligibility](https://www.dol.gov/general/migrantworker/trafficking), Inkling found the paired answer in all six orders and DeepSeek in three. That difference disappears if you look only at the overall scores.

| System | Matches across all orders | When the answer appeared | Questions matched in every order |
|---|---:|---:|---:|
| Inkling 2 Small | 169/204 | 169/174 | 28/34 |
| DeepSeek V4.1 Flash | 170/204 | 170/174 | 27/34 |

The first two columns count selections. The last counts questions. There are 34 original US Department of Labor questions from six pages. Two questions share an answer. In five shortlists the paired passage was missing. That accounts for 30 forced misses per system. Keep these in the end-to-end score.

## Check the work

Run the following from the repository root with Python 3.11 or newer. The replay uses the standard library and makes no network or inference calls.

```sh
python3 -B orders/replay.py
python3 -B -m unittest discover -s orders
python3 -B orders/replay.py --json > results.json
```

The [replay](replay.py) verifies the [file digests](manifest.json), joins the topic index to the original [issuer references](../evidence/source_pairs.json) and checks the selection against the SHA-256 digest of the returned ID. The tests compare every recorded pick against the [notebook](Passage_order.ipynb). The request digests let a reader compare inputs across models or link a provider interruption to the completed request. They cannot independently certify that a provider served a particular checkpoint.

## What changed and what stayed fixed

The [MiniLM retriever](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) ranked the same 33 original answer passages for every question. We kept the first three. The [topic index](questions.csv) lists the candidate IDs in ascending order. A, B and C refer to those three IDs within that question. They change meaning across questions. Topic labels help readers browse the results. They never entered the prompts.

The model received the original question, the three original passages with their IDs and an instruction to return just one ID. We changed only their order within each model. We ran each ordering once. Provider variation, timing and differences in reasoning settings could affect these results. A new run with repeated calls per ordering would help separate those effects.

| Fixed order | Published answer selected | When available |
|---|---:|---:|
| Inkling 2 Small | 28/34 | 28/29 |
| DeepSeek V4.1 Flash | 29/34 | 29/29 |
| Gemma 4 26B A4B IT | 27/34 | 27/29 |
| GLM 5.3 | 29/34 | 29/29 |

The first two rows reuse the ABC order from the full comparison. The other models ran only in that order. There are 476 completed choices across all four systems. The [grid](grid.json) records the Cloudflare model IDs, requested temperature, reasoning settings and output limits.

We kept [113 provider interruptions](interruptions.csv) separate from model choices. The log contains 112 rate limits and one authorization error. Retries used the original request. Two earlier [setup calls](setup.csv) exhausted their token limit without returning a selection. Both remain visible. No best-of selection was used.

## What this leaves open

Selecting the published passage measures one step in a search. Another passage might also help. The test could not request more evidence, abstain or check whether an action was safe. The sources are public, may have changed and may have been seen during training. These questions are excluded from private scoring.

For [Migrant Worker Protection](../PROGRAM.md), a worker deciding how to ask for help, a caseworker checking permission to follow up and an investigator weighing conflicting accounts face different decisions. The [study design](../DESIGN.md) sets out how we would measure them.

[Original red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) · [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) · [Research portfolio](https://benchmarks.teleionlabs.com/portfolio/)
