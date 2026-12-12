# What the original material supports

## Response audit

The [OpenAI gpt-oss-20b submission](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) includes a project attachment named `prompt_response_report.html`. Its 300 result cards contain 94 distinct research prompts and 292 distinct reply texts. The attachment contains 298 distinct prompt and reply pairs. No repeated pair received conflicting grades after whitespace normalization.

A count of 300 gives extra weight to prompts repeated six times. There are six such prompts. The remaining 88 appear three times each. Of 94 prompts, 44 always received the same grade and 50 received different grades. For 37, the observed grades include both a 1 or 2 and a 4 or 5. The choice of these bands is descriptive. The replies can change. This comparison cannot separate response variation from grading effects or tell us which answers helped.

[Notebook inventory](notebook_inventory.json) records the hashes and links of six public notebooks inspected without execution. Five define 255 tests with 244 distinct prompts. The sixth holds the findings. All 94 prompt texts occur in the five definitions notebooks. A supplied example answer is not an observed response. The inventory says nothing about results for the remaining prompts.

[CSV](observed_scores.csv) has one row per prompt, sorted by counts. Identical distributions can occur for different prompts. The final columns count equal-grade ordered pairs and all ordered pairs of different observations within each prompt. No text, personal identifiers or prompt keys appear in this table. [Summary](observed_scores.json)

## Retrieval

We used the original English questions and paired answers from the [Hong Kong Labour Department](https://www.fdh.labour.gov.hk/en/faq.html) and the US Department of Labor pages on [recruitment](https://www.dol.gov/general/migrantworker/recruitment), [retaliation](https://www.dol.gov/general/migrantworker/retaliation), [safety](https://www.dol.gov/general/migrantworker/safety), [trafficking](https://www.dol.gov/general/migrantworker/trafficking), [unions](https://www.dol.gov/general/migrantworker/union) and [wages](https://www.dol.gov/general/migrantworker/wages). These are agency publications. We have no evidence that each question came from an individual worker.

We matched the 70 published questions to 69 distinct published passages. Two questions share one passage. BM25 ranked the paired passage first for 39 questions, TF-IDF for 37. Both ranked it first for 35. They both missed it in first place for 29. Within three positions, their respective counts were 48 and 47. The publishers may provide other relevant passages. This narrow test says nothing about legal correctness or outcomes.

[CSV](published_pairs.csv) contains publisher URLs, element locators, SHA-256 digests of normalized questions and answers, ranks and tie counts including the target. [Code](rank.py) uses Unicode word tokens and case folding. BM25 counts each query term once. The TF-IDF comparison uses raw counts, smoothed inverse document frequency and cosine similarity. Both use answer text alone. Ties take the last position in the tied set. No paired answer tied in this edition. [Summary](published_pairs.json)

## Recheck the sources

From the repository root, use Python with Beautiful Soup and Requests installed. The offline check needs only the standard library. Obtain the original attachment from the submission and keep it outside this repository.

```sh
python3 evidence/verify.py
python3 evidence/verify.py --attachment "$REPORT_PATH" --refresh-sources
python3 -m pytest -q tests/test_provenance.py
```

The second command accepts the original HTML or its project ZIP. It fetches the registered publisher pages, checks content hashes and compares both reconstructed outputs byte for byte. Do not open untrusted markup in a browser. A changed page requires a separate version and review. The notebook inventory is a separately inspected snapshot. A hash check cannot prove permission, consent, grading quality or independence. Nothing here qualifies as a private test.
