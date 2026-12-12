# Replay a fixed set or draw several sets

[Try the interactive report](https://benchmarks.teleionlabs.com/#draws)

**Use the fixed set to compare reports. Use repeated draws to see how much the mix of questions matters.** These commands replay [340 observed selections](REPEATS.md). They make no API calls. Choosing a new seed reuses recorded outcomes. A fresh inference study would need new model calls and a separate log.

| Question | Command from the repository root |
|---|---|
| How did both systems do on all 34 US questions? | `python3 selection/draws.py` |
| What happens on five matched sets of twelve? | `python3 selection/draws.py --mode sample` |
| What if I use just the first observed run? | `python3 selection/draws.py --runs 1` |
| Can I draw nonoverlapping sets? | `python3 selection/draws.py --mode sample --sets 3 --questions 10 --disjoint --seed studyA` |
| Can I draw new sets and keep a reproducible record? | `python3 selection/draws.py --mode sample --sets 8 --questions 16 --runs 5 --fresh > report.json` |

Use the seed in the last report with `--seed` to reproduce those sets. Set `--runs` from one to five. Using fewer runs takes the first rounds in chronological order. There is no best-run option. The exact settings live in [the sampling grid](sampling_grid.json).

## How the two views differ

**Fixed.** Every US publisher question gets equal weight, including two questions that share an answer. The score is the average of each question’s observed success fraction. This is the comparison to cite for the entire public pool.

**Sampled.** The draw groups questions by the publisher’s answer digest. We rank groups by SHA-256 of seed, zero-based draw index and group digest joined with vertical bars. Within a selected group we rank the question digests the same way and take the first. Each group contributes one question per draw. The two systems use identical question IDs and rounds. A draw can contain up to 33 questions. The grouped sample gives the shared answer less weight than the full question list. The two views estimate different quantities.

Sets can overlap by default. Use `--disjoint` when you need distinct answer groups across sets. A shared publisher passage is a grouping rule for this demonstration. It cannot certify independent investigations. A private study would group related matters before sampling and keep the draw confidential.

## What to report

Include the edition, seed, complete draws, run count, per-set scores, paired difference, set mean, range, distinct questions, reused slots and the average over distinct questions. The fixed and sampled reports also count questions that always, sometimes or never succeeded. The paired difference uses the second model minus the first on the same draw.

With the default sample settings, 60 slots cover 27 unique questions. GPT-OSS has a set mean of 107/150 and a distinct-question mean of 104/135. DeepSeek has 121/150 and 116/135 respectively. These are exact fractions of the selected results. Overlap changes how much each question contributes. The observed range is descriptive. It is not a confidence interval. Replaying a saved response provides no extra evidence about an unseen case.

Publish every prespecified draw. Selecting a favorable seed defeats the purpose. Use [the evaluation design](../DESIGN.md) for holdout, coverage, time and safety decisions.
