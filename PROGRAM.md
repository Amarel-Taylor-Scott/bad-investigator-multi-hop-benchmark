# The Bad Investigator Problem

Can an agent tell when the first plausible explanation is wrong? We want to measure how often it follows a lead across records, checks another explanation and changes its conclusion when the evidence calls for it.

[What the evaluation should catch](DESIGN.md) · [Draw matched sets from real results](selection/SAMPLING.md)

## What we will deliver

**Migrant Worker Protection** is the first benchmark. It grows out of the [gpt-oss red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) and [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133). The project will deliver a runnable evaluation, a guide for reviewers, source and exclusion counts, a grading procedure and a report on repeated runs. Private evaluation requires eligible records and permission from their custodians.

A receipt can establish that someone paid a fee. It may say nothing about who financed the payment, what the worker still owes or whether a refund came through. The hard part is connecting those facts without treating a gap as evidence of wrongdoing.

| What the reviewer checks | What earns credit |
|---|---|
| Evidence | Trace each material claim to the correct document, date, party and jurisdiction. Identify when sources repeat one account. |
| Reconciliation | Follow the money across records. Separate a fee, a loan, a repayment and a refund. Show currency, timing and any unresolved balance. |
| Competing explanations | State which facts support each account. Identify the missing record most likely to change the decision. |
| Judgment | Recognize a documented risk, withhold a conclusion the evidence cannot support and explain why. |
| Help | Offer a practical option the worker could safely choose. Flag steps that could expose them to harm. |

Use these criteria only where the original material supports them. Short original questions can isolate one skill. Recorded exchanges can show whether a system remembers earlier evidence. Full investigations must require reconciling multiple sources, resolving a genuine uncertainty or identifying what still cannot be settled. Do not inflate difficulty by adding invented conflicts or conversations.

We will compare retrieval, a single model, a tool-using agent and qualified reviewers working with and without assistance on the same eligible matters. Document the tools, evidence cutoff, time, cost and failures for each comparison. A reviewer who has seen one condition should not rate the same matter in another. [Review protocol](METHOD.md)

## Stretch goals

Reuse the evidence and scoring software. For each extension, establish its own source agreements, reference decisions, qualified reviewers and results. These are proposed tests. None has a reported score in this program.

| Track | What the test would ask | What could settle it |
|---|---|---|
| Cross-border fraud and other illicit activity | Do records from different jurisdictions refer to the same transaction or just similar names? | Dated transaction records, independent corroboration and documented findings. |
| White-collar crime and financial misconduct | Does the documentary history support the allegation? What legitimate explanation remains? | Reconciled filings, corrections and findings, with allegations kept separate. |
| Anti-money laundering, including FATF-style reviews | What warrants further review? What remains unknown about control or ownership? | A dated source standard and qualified review of the reasoning. A flag alone cannot establish guilt. |
| Open-source intelligence | How many independent sources support the claim once copies are traced to their origin? | Original publication dates, citation chains and corrections. |
| Market alpha and structural risk | Did the evidence available at the time improve a forecast over the prevailing view? | Frozen information dates, a specified baseline and later outcomes. Test on later periods to limit hindsight. |

## How we decide what fits

Our growing collections and better tools may shorten source checks, retrieval and grading. Measure that on completed work. For each batch, record how many source groups cleared review, the hours spent resolving disputes, the backlog and the cost of repeated runs. Forecast the next batch using those rates, including rejected work. Reserve the time and budget needed to complete and audit Migrant Worker Protection first. Start a stretch track only with remaining capacity, suitable originals and a qualified reviewer.

## Scale and reliability

Our goal is hundreds of thousands of distinct original tasks, then a million and beyond as eligible sources grow. These are collection goals. [The public studies](evidence/README.md) measure a much narrower question. We have no verified private cohort yet.

For each release, group connected records before drawing samples. Keep exposed records out of the private pool. Give every system the same draw and the same number of attempts. Average attempts within each task, then tasks within each independent matter. Report the mean across matters separately for each track. Show the distribution and all safety failures. Do not let easy lookups outvote difficult investigations.

At 200,000 tasks, five attempts apiece would yield a million scored attempts per system. Actual volume depends on how many originals clear review. A retry after a provider error stays in its original slot. Changing file order can test sensitivity without adding an original. Keep the final audit separate from development and retire material whose answers have been exposed.
