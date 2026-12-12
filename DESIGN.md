**Historical study.** This file documents an earlier software experiment. Its fictional examples, size targets and sampling plans are retired. See the [current protocol](METHOD.md) and [source inventory](evidence/README.md).

# How to test an investigator

This document describes the original three-subject pilot. [Migrant Worker Protection](PROTOCOL.md) is the first full benchmark proposed under The Bad Investigator Problem. Future financial studies would need independent review and separate funding.

The first explanation can be sincere and still be wrong. Ask what else would explain the same observation, then find the source that separates those explanations.

## Worked example

In the fictional training case, payroll describes a voluntary class. Target T926 links through row S812 to invoice K230. Row S229 identifies a required course. Under the supplied policy the employer pays for that course, so a reviewer should look into the deduction. A worker needs a plain explanation of the discrepancy and a way to request a confidential review.

Follow T640 in the same records and the result changes. The register shows an authorized choice. T954 lacks an allocation. T259 points to conflicting entries. The next steps are to clear this charge, request the missing invoice and ask the record owners to reconcile their accounts, respectively.

## Protocol

Six fictional scenarios each supply four related targets. The source packet stays fixed within a scenario. The question changes which reference to follow. A correct answer selects one action and returns the intermediate code and the exact set of evidence IDs. The inventory counts as evidence when the needed record is absent. When equally current records conflict, both must be cited. Extra keys, duplicate IDs, duplicate JSON fields and prose around the JSON fail the strict check.

All calls used the same rendered packet, response schema, temperature and token limit across instructions. Each request was independent. The comparison prompt asks for an alternative explanation alongside a reference check and a reminder about repeated claims. It cannot isolate the effect of any one of these changes. We scored the first complete response per request. One empty reply was retried.

An initial instruction trial stopped after 23 logged attempts because “intermediate reference” could refer to several different identifiers. We clarified which field takes a K code and which takes S codes. We excluded the exploratory trial, then ran both conditions on all cases. The cases are exposed, including to the provider. A new assessment needs fresh authors, templates and entities.

The file-based replay checks saved request and answer hashes. It makes no claim that the hosted model is immutable. A new live run requires explicit configuration of the Cloudflare account and inference token and a fresh copy of this project without a populated response log. The separate Docker run tests controls, without running the cloud models in Harbor.

## What this pilot leaves open

- The pilot supplies all records as text. It omits the harder search problem. We want agents to request one more document, explain why and update their conclusion after it arrives.
- Exact source identifiers can point to the right page for a wrong reason. Future cases should require a quote, a claim it supports, the strongest alternative and an action appropriate to the reader. Annotate them independently before testing.
- Compare the same evidence and time budget across a model, a multi-step agent and experienced reviewers. Record false accusations, missed concerns, unsupported certainty, referrals and costs separately. Group uncertainty estimates by scenario family. We have no human baseline yet.
- In worker protection, ask whether the reply helps a worker, a moderator or an investigator take the next safe step. In cross-border fraud, test ordinary shared addresses, authorized intermediaries and corrected transfers. In open-source intelligence, trace claims to their original public source and account for copies. Use fictional or cleared materials without identifying individuals.

## Market research

This is a possible future benchmark. Freeze a dated set of public filings, operational reports, regulatory events and supplier updates. Exclude later revisions. Record the contemporaneous consensus and a simple base-rate forecast before showing the model the case.

Ask for a forecast of a defined operational outcome, the evidence for the strongest competing explanation and what would reverse the forecast. Compare calibration and Brier scores on later outcomes. Separate investigation quality from any claim about investment returns. A return study would need a separate preregistered design, time-correct data, transaction costs and a benchmark. We report no market scores, expert comparison or trading result.
