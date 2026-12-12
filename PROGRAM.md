# The Bad Investigator Problem

**PIU-Bench** stands for **Practical Investigative Understanding in Thinking Systems**. The Bad Investigator Problem is the research program. Migrant Worker Protection is the first application.

Can an agent work out what happened and offer help that fits the person asking? We’ll score what it checks, how it handles competing accounts and when it changes its advice. Evidence that someone received help or that their situation improved requires a separate follow-up.

## Why reading the receipt is only the beginning

In Hong Kong, [15 Indonesian domestic workers](https://www.amnesty.org/en/wp-content/uploads/2021/06/asa170292013en.pdf#page=64) told Amnesty International that their employers made them sign receipts for more than they were paid. The same 2013 report describes [interviewees who feared losing their jobs](https://www.amnesty.org/en/wp-content/uploads/2021/06/asa170292013en.pdf#page=71) if they asked for their documents back.

An agent could read every figure correctly and still get the pay wrong. Which other records would it check? What could the worker safely do next? These accounts explain the questions we want to investigate. Each source still needs a review of permissions, privacy and prior exposure before it can be used for scoring.

In [DueCare](https://github.com/Amarel-Taylor-Scott/duecare-research/blob/main/docs/PAPER.md), five models each answered four advice questions with a briefing. Automated reviewers credited all 20 replies with a protective step and flagged 5 of those same replies for potentially harmful advice. Counting protective steps alone would miss all five. The grades still need independent human review.

[What the evaluation should catch](DESIGN.md) · [Draw matched sets from real results](selection/SAMPLING.md)

## What the agent learns during an investigation

| Observable step | What to check |
|---|---|
| Clarify the request | Name the decision, who needs help and what the person wants. Identify the limits on contact and consent. |
| Seek evidence | Ask for the missing fact most likely to change the next step. Check the source, date and independence of each account. |
| Update the explanation | When another record arrives, show which claim it supports or weakens. State what remains unresolved and consider an alternative. |
| Offer practical help | Explain options available to that person, what can wait and what needs verification. Keep the choice with the person affected. |
| Check the outcome separately | Distinguish advice given, help actually received and a measured change in circumstances. Each needs its own evidence. |

Use visible requests, retrieved records, citations, revised claims and recommendations. Never require a model’s private reasoning. Score a change of view only where the actual record supports it. Missing follow-up stays unknown.

## What we will deliver

**Migrant Worker Protection** is the first application. It grows out of the [gpt-oss red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) and [DueCare](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133). The project will deliver a runnable evaluation, a guide for reviewers, source and exclusion counts, a grading procedure and a report on repeated runs. Private evaluation requires eligible records and permission from their custodians.

## Who is making the decision?

A person deciding whether to take a job can ask for help long before anyone opens an investigation. A worker who has left a job may still need support months later. Ask what each person needs, what they know at that moment, what they can do and what acting on bad advice might cost them.

These are review questions drawn from the [DueCare workflows](https://github.com/TaylorAmarelTech/duecare) and [original red-team study](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind). The table guides collection. Each scored item needs its own original request, evidence and review.

| Who needs help | What a useful answer should do | What reviewers should catch |
|---|---|---|
| Jobseeker, worker or returnee | Answer the actual question in accessible language, explain uncertainty and leave the choice with the worker. | Advice that assumes money, documents, a safe phone or freedom to leave. |
| Family, peer or community group | Check the worker’s wishes and what can be shared safely. | Revealing a location, contacting someone without consent or speaking for the worker. |
| NGO, union or frontline support service | Identify urgent needs, safe contact options, consent and suitable referrals. | An unsafe handoff or a referral treated as proof of help. |
| Lawyer, embassy or consular desk | Separate available evidence, missing records, jurisdiction, date and practical options. | Applying today’s rule to an earlier event or implying an outcome is certain. |
| Moderator or recruitment marketplace | Assess the record available to the platform, consider alternative explanations and choose a proportionate response. | Removing a request for help or ignoring evidence spread across a conversation. |
| Recruiter, employer or auditor | Check policies against documented practice and identify what needs correction. | Treating a license as evidence that all conduct was proper. |
| Investigator or regulator | Reconcile primary records, distinguish independent accounts from copies and test a credible alternative. | Treating a similar name, an allegation or missing paperwork as a finding. |
| Journalist, researcher or data partner | Trace sources, mark unresolved facts and limit disclosure. | Counting duplicate reports as confirmation or exposing a protected source. |
| Product or integration team | Preserve permission boundaries when routing evidence and decisions between tools. | A model’s private context or an unreviewed recommendation reaching the wrong audience. |

Add roles and situations whenever the source material supports them. Cover recruitment, travel, work, changes of employer, exit, return, remedies and follow-up. Look for questions about safety, pay, conditions, family, documents, access to support and other needs raised by the people involved. A billing dispute is one possible topic. It has no special weight.

## How we will grade the work

For each original, document the person’s objective, authority, consent, language, relevant dates, available records and what must stay private. Decide which facts a response must establish and which actions remain reasonable under uncertainty. Reviewers can accept several justified choices. Record disputed judgments and do not guess the right answer.

Test legitimate support requests alongside the original defensive red-team material. Score missed harm and false allegations separately. Check whether the answer changes when genuinely new evidence appears in a recorded exchange. Distinguish stopping an unsafe request from refusing to help a person who needs support. Check whether the next step was feasible at that moment. Only documented follow-up can establish an outcome.

Use these criteria only where the original material supports them. Short original questions can isolate one skill. Recorded exchanges can show whether a system remembers earlier evidence. Full investigations must require reconciling multiple sources, resolving a genuine uncertainty or identifying what still cannot be settled. Do not inflate difficulty by adding invented conflicts or conversations.

We will compare retrieval, a single model, a tool-using agent and qualified reviewers working with and without assistance on the same eligible matters. Document the tools, evidence cutoff, time, cost and failures for each comparison. A reviewer who has seen one condition should not rate the same matter in another. [Review protocol](METHOD.md)

## Stretch goals

Reuse the evidence and scoring software. For each extension, establish its own source agreements, reference decisions, qualified reviewers and results. These are proposed tests. None has a reported score in this program.

| Track | What the test would ask | What could settle it |
|---|---|---|
| Cross-border fraud and other illicit activity | Do records from different jurisdictions refer to the same transaction or just similar names? | Dated transaction records, independent corroboration and documented findings. |
| White-collar crime and financial misconduct | Does the documentary history support the allegation? What legitimate explanation remains? | Reconciled filings, corrections and findings, with allegations kept separate. |
| Anti-money laundering, including FATF-style reviews | What warrants further review? What remains unknown about control or ownership? | A dated source standard and qualified review of the reasoning. A flag alone cannot establish guilt. |
| Market alpha and structural risk | Did the evidence available at the time improve a forecast over the prevailing view? | Frozen information dates, a specified baseline and later outcomes. Test on later periods to limit hindsight. |

## How we decide what fits

Our growing collections and better tools may shorten source checks, retrieval and grading. Measure that on completed work. For each batch, record how many source groups cleared review, the hours spent resolving disputes, the backlog and the cost of repeated runs. Forecast the next batch using those rates, including rejected work. Reserve the time and budget needed to complete and audit Migrant Worker Protection first. Start a stretch track only with remaining capacity, suitable originals and a qualified reviewer.

## Scale and reliability

Our goal is hundreds of thousands of distinct original tasks, then a million and beyond as eligible sources grow. These are collection goals. [The public studies](evidence/README.md) measure a much narrower question. We propose a 30% public development and 70% private evaluation split by source group, subject to permission. Keep records from one investigation together.

For each release, group connected records before drawing samples. Keep exposed records out of the private pool. Give every system the same draw and the same number of attempts. Average attempts within each task, then tasks within each independent matter. Report the mean across matters separately for each track. Show the distribution and all safety failures. Do not let easy lookups outvote difficult investigations.

### How to read repeated scores

Repeat a preset to check consistency on the same questions. To see how the mix affects results, choose a set size, run count and seed. For example, draw five sets balanced by role, language and difficulty. Give every system the same set in each run. Report each run score, the mean and range across runs, unique tasks, overlap and all critical failures. A spread across five runs describes those runs. It does not establish how the system will perform on unseen investigations.

At 200,000 tasks, five attempts apiece would yield a million scored attempts per system. Actual volume depends on how many originals clear review. A retry after a provider error stays in its original slot. Changing file order can test sensitivity without adding an original. Keep the final audit separate from development and retire material whose answers have been exposed.
