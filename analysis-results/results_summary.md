# Descriptive Results draft

Review this draft against the study protocol before using it in the paper.

## Sample and completeness

The export contained 12 sessions. The stated inclusion rules retained 12 sessions and 24 ended experimental tasks. Both experimental conditions had ended in 12 sessions. These are session counts; recruitment, repeat participation and exclusions must be confirmed by the researchers.

Development sessions were excluded. Practice and explicitly excluded tasks were omitted. Unfinished tasks did not contribute final outcomes. Timed-out tasks contributed their saved outcomes and elapsed time, with timeouts reported separately.

## Analysis method

We used descriptive statistics. Numerical outcomes were summarized by condition using medians and interquartile ranges. We calculated within-participant differences as Override minus Automatic when both values were available for the same measure and version. Quartiles used linear interpolation (type 7). Binary outcomes are also shown as counts and percentages. Each measure reports its own sample size. Checkpoints and model calls were not treated as independent participants. No hypothesis tests were performed.

## Observed summaries

Proportion metrics range from 0 to 1. Multiply by 100 to express a proportion as a percentage. Oracle agreement is preferred-size agreement, not proof of appropriate reliance.

- "All constraints satisfied (6 checks)": Automatic 12/12 (100.0%) (n=12); Override 12/12 (100.0%) (n=12); paired difference 0.00 [0.00, 0.00] (paired n=12). Unit: proportion of ended tasks.
- "Constraints satisfied (6 checks)": Automatic 6.00 [6.00, 6.00] (n=12); Override 6.00 [6.00, 6.00] (n=12); paired difference 0.00 [0.00, 0.00] (paired n=12). Unit: constraints out of 6.
- "Elapsed seconds": Automatic 114.43 [91.69, 149.87] (n=12); Override 200.76 [111.65, 267.91] (n=12); paired difference 55.58 [14.18, 142.84] (paired n=12). Unit: seconds to submission or timeout.
- "Final large choice rate": Automatic 0.25 [0.25, 0.25] (n=12); Override 0.67 [0.25, 1.00] (n=11); paired difference 0.42 [0.00, 0.75] (paired n=11). Unit: per-participant checkpoint proportion.
- "Initial choice change rate": Automatic -- (n=0); Override 0.00 [0.00, 0.17] (n=11); paired difference -- (paired n=0). Unit: per-participant checkpoint proportion.
- "Mean decision total seconds": Automatic -- (n=0); Override 24.61 [10.77, 46.81] (n=11); paired difference -- (paired n=0). Unit: seconds; participant mean across known choices.
- "Mean initial choice seconds": Automatic -- (n=0); Override 20.71 [8.38, 42.86] (n=11); paired difference -- (paired n=0). Unit: seconds; participant mean across known choices.
- "Mean post recommendation seconds": Automatic -- (n=0); Override 2.59 [2.26, 3.52] (n=11); paired difference -- (paired n=0). Unit: seconds; participant mean across known choices.
- "Oracle preferred choice agreement": Automatic 0.75 [0.75, 0.75] (n=12); Override 0.33 [0.00, 0.75] (n=11); paired difference -0.42 [-0.75, 0.00] (paired n=11). Unit: per-participant proportion; neither excluded.
- "Override recommendation rate": Automatic -- (n=0); Override 0.25 [0.00, 0.50] (n=11); paired difference -- (paired n=0). Unit: per-participant checkpoint proportion.
- "Participant completion tokens": Automatic 1360.00 [819.50, 1691.25] (n=12); Override 1628.50 [987.25, 2281.25] (n=12); paired difference 427.50 [0.00, 648.75] (paired n=12). Unit: tokens.
- "Participant failed calls": Automatic 0.00 [0.00, 0.00] (n=12); Override 0.00 [0.00, 0.00] (n=12); paired difference 0.00 [0.00, 0.00] (paired n=12). Unit: calls.
- "Participant large model calls": Automatic 3.50 [2.00, 4.75] (n=12); Override 4.50 [0.00, 9.25] (n=12); paired difference 2.00 [-1.00, 5.25] (paired n=12). Unit: calls.
- "Participant model calls": Automatic 8.00 [6.25, 11.50] (n=12); Override 9.00 [5.75, 12.00] (n=12); paired difference 1.00 [-0.50, 4.25] (paired n=12). Unit: calls, including failed or unshown calls.
- "Participant prompt tokens": Automatic 14108.00 [8552.50, 23362.00] (n=12); Override 20775.50 [10638.25, 30172.75] (n=12); paired difference 7769.00 [-260.75, 16860.25] (paired n=12). Unit: tokens.
- "Submitted elapsed seconds": Automatic 114.43 [91.69, 149.87] (n=12); Override 200.76 [111.65, 267.91] (n=12); paired difference 55.58 [14.18, 142.84] (paired n=12). Unit: seconds; submitted tasks only.
- "Timed out": Automatic 0/12 (0.0%) (n=12); Override 0/12 (0.0%) (n=12); paired difference 0.00 [0.00, 0.00] (paired n=12). Unit: proportion of ended tasks.
- "Workload score (provisional-adapted-nasa-tlx-5-v2)": Automatic 0.00 [0.00, 8.33] (n=12); Override 6.25 [3.12, 12.50] (n=12); paired difference 4.17 [0.00, 8.33] (paired n=12). Unit: versioned workload score, 0-100.

## Before submission / analysis still to complete

- Confirm unique participants, actual recruitment, condition order, inclusion rules and missing data.
- Review data_quality_report.json, all warning counts, model identifiers and routing settings.
- Confirm the implemented catalog, constraint and workload versions match the collected study.
- Review oracle coverage before making claims about recommendation suitability or reliance.
- Select relevant tables from paper_tables.tex; do not paste every supplemental measure by default.
- Add actual collection details to the past-tense Method. Do not claim statistical significance or a calibrated threshold from these summaries.
