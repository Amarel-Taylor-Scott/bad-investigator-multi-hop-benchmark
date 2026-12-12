# Does the same search give the same answer five times?

DeepSeek picked the US Department of Labor’s paired answer more often overall. On the [question about understanding a contract](https://www.dol.gov/general/migrantworker/recruitment#a2), it missed the paired answer on every run. GPT-OSS picked it on four runs and missed it on the fourth. A single run would have hidden that variation.

## What we measured

On December 12, 2026, we sent 34 original US questions to each model five times through Cloudflare Workers AI. Each request contained the same 33 published answer passages in ascending order of their IDs. Two questions share an answer. We fixed the request body and temperature at the settings in [the original comparison](grid.json). All 340 new calls returned valid passage IDs. There were no retries. The [earlier two-order comparison](README.md) has separate logs and scores.

| System | Paired answer selected | Correct in all five runs | Sometimes correct | Never correct |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 127/170 | 22/34 | 6/34 | 6/34 |
| DeepSeek V4.1 Flash 1017 | 141/170 | 28/34 | 1/34 | 5/34 |

For each question we divided the number of correct selections by five, then averaged the 34 fractions. Every question had the same number of runs, so the mean equals the overall fraction of correct selections. The last three columns count questions. A model gets no credit for a different answer in the pairing test, even if the passage might also help.

| How many runs found the paired answer? | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS questions | 6 | 1 | 1 | 2 | 2 | 22 |
| DeepSeek questions | 5 | 1 | 0 | 0 | 0 | 28 |

| Correct selections out of 34 | [Run 1](round-1.jsonl) | [Run 2](round-2.jsonl) | [Run 3](round-3.jsonl) | [Run 4](round-4.jsonl) | [Run 5](round-5.jsonl) |
|---|---:|---:|---:|---:|---:|
| GPT-OSS | 28 | 26 | 23 | 25 | 25 |
| DeepSeek | 28 | 28 | 28 | 29 | 28 |

## Reproduce the counts

Run `python3 selection/trials.py` from the repository root and compare the output with [the recorded counts](repeated_results.json). The script verifies every planned trial against the earlier request digests and the issuer’s [question and answer pairs](../evidence/source_pairs.json). To reconstruct requests from the registered pages, run `python3 selection/measure.py --check-inputs`. Neither command sends model requests.

The [plan](trial_grid.json) fixes the order and repeat count. We sorted questions by digest, alternating systems within each question. The collector called the existing request function with a fresh copy for each attempt. The [retry log](trial_retries.jsonl) is empty. The only permitted retry was one repeat after an HTTP 429 response. An invalid choice or a final service failure would score zero, with its own failure count.

The records retain the requested model ID, timestamp, request digest and selected answer ID. They cannot establish the provider’s internal model build, caching or statistical independence. These are public, English-language questions. The result measures repeatability on this collection. It cannot establish whether a worker received sound advice, whether answer order caused the earlier changes or whether one model is a better investigator.
