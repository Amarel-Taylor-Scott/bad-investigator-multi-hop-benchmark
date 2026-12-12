# Can the model find the answer in both orders?

We used all 34 US Department of Labor questions in the [publisher inventory](../evidence/source_pairs.json). Two shared an answer. For each question we supplied all 33 distinct answer passages in ascending and descending order of their digest IDs. We sent the original question unchanged. The model could only earn credit for selecting the publisher’s paired answer. Other passages may be useful. The file order is a presentation change on the same source, never a new question.

| Workers AI model | Ascending | Descending | Paired answer in both orders | Different valid choices |
|---|---:|---:|---:|---:|
| gpt-oss-120b | 25/34 | 27/34 | 24/34 | 4 |
| deepseek-v4.1-flash-1017 | 28/34 | 31/34 | 28/34 | 3 |

We sent 136 distinct requests. The provider rate-limited 16 DeepSeek requests. The [first pass](results.json) preserves the missing results. Each of those identical requests succeeded on one later attempt. The table uses the final 136 responses from 152 attempts, with one invalid GPT-OSS reply scored as a miss. We report the two orders together because they share questions. Changes can reflect ordinary run variability as well as order. A causal test would need further repeats within each order.

On the [contract question](https://www.dol.gov/general/migrantworker/recruitment), element a2, GPT-OSS picked the paired passage both times. DeepSeek selected the same other passage twice. This test has a smaller, US-only answer pool than the [two lexical methods](../evidence/README.md#retrieval). The scores are not comparable across pools.

This public, English-only, closed-set test measures passage selection. It cannot establish legal correctness, model quality across languages, how investigators would act or whether a worker received help. The agencies may have published material seen during model training.

## What happens if the order stays fixed?

In a separate [five-run comparison](REPEATS.md), GPT-OSS found the paired answer on every run for 22 of 34 questions. DeepSeek did so for 28. We kept these runs separate from the order comparison.

## Reproduce

Run `python3 selection/measure.py` from the repository root. Compare the output to [results.json](results.json). `python3 selection/measure.py --check-inputs` also refetches registered pages, checks both text hashes, reconstructs every request and compares its digest. It does not contact the model provider. [Parameters](grid.json) include the model IDs and precise instructions. The selection ID is the first eight hexadecimal characters of the answer digest. The check rejects collisions. Responses retained for scoring contain only valid IDs or a missing selection, with a response hash where available. A malformed reply cannot be reconstructed from its hash. No personal case data was used.

The measurement code refuses to overwrite a saved attempt log. Keep any future authorized collection in a separate version. A new model run may differ from the published observations.
