This is a fictional investigation under a supplied policy. Report the next step for the single target. The intake note is an unverified lead. Use the original records. A flag sends a specific discrepancy to a person for review. It is not a finding of wrongdoing.

Investigate T616 as of 2026-04-25.

Find its K code in the ledger. For this K code take the latest extract released on or before the stated date from A, and separately the latest one from B. Ignore newer releases, even if they sound more certain. Each release replaces only that source's previous entry. A and B have equal weight. Follow the supplied policy. If both extracts omit the deciding fact, request it. If the two substantive answers conflict, reconcile them. If they agree, choose flag or clear under the policy. Return one JSON object only. action must be flag, clear, request or reconcile. via must be the matching K code. evidence must be an array of exactly three S codes without brackets, the matching ledger row and the two selected extracts. No other fields or explanation.

Read the records in /app/workspace. Write the object to /app/output/answer.json.
