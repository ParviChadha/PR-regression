# Basic vs improved pipeline: quantlib

60 PR(s) run by both pipelines. Basic: the generation prompt has the PR text and diff only, and no coverage loop. Improved: the prompt also names the changed functions (change analysis) and shows upstream tests that use them (test context), and the coverage loop adds programs aimed at changed lines nobody reached. Fixing and classification are the same in both. Definitions as in report.md.

| Measure | Basic | Improved |
|---|---|---|
| Programs generated (mean per PR) | 19.7 | 23.1 |
| Compile success, as generated (new / both) | 41.2% / 37.3% | 54.2% / 49.8% |
| Compile success, after fix.py (new / both) | 51.7% / 48.4% | 65.4% / 63.0% |
| PRs with at least one behavioral difference | 40 of 60 | 53 of 60 |
| Differences by verdict (clusters) | intended 206, unintended 0, unclear 11 | intended 253, unintended 3, unclear 22 |
| Regression candidates | 0: none | 1: #3033 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 4 | 7 |
| Seeded regressions found | n/a | n/a |
| LLM calls per PR (estimated) | 3.0 | 3.8 |

## Changed-line coverage (21 PRs measured by both)

| | Basic | Improved, before the coverage loop | Improved, after the coverage loop |
|---|---|---|---|
| Mean changed-line coverage | 93.1% | 98.6% | 99.7% |
| PRs with at least 80% reached | 19 | 21 | 21 |

Basic -> improved before the loop is the effect of change analysis and test context in the prompt; before -> after the loop is the effect of the coverage loop.

## Per PR

| PR | Coverage basic | Coverage improved (before -> after loop) | Differing basic | Differing improved | Verdict basic | Verdict improved |
|---|---|---|---|---|---|---|
| #2920 | 83% | 83% -> 100% | 10 | 10 | no regression flagged | no regression flagged |
| #2932 | n/a | 100% -> 100% | 0 | 6 | no regression flagged (no measurable changed lines) | no regression flagged |
| #2945 | 100% | 100% -> 100% | 15 | 12 | no regression flagged | no regression flagged |
| #2971 | n/a | 0% -> 0% | 0 | 12 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #2986 | 90% | n/a -> 95% | 13 | 25 | no regression flagged | no regression flagged |
| #2996 | n/a | n/a -> n/a | 13 | 20 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #2997 | n/a | n/a -> n/a | 2 | 5 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #2999 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3000 | n/a | n/a -> n/a | 0 | 6 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3001 | n/a | 0% -> 0% | 20 | 6 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #3004 | n/a | n/a -> n/a | 0 | 24 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3005 | n/a | n/a -> n/a | 20 | 24 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3011 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3012 | 100% | 100% -> 100% | 14 | 11 | no regression flagged | no regression flagged |
| #3014 | n/a | 100% -> 100% | 4 | 5 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3015 | n/a | n/a -> n/a | 19 | 1 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3016 | 100% | n/a -> 100% | 11 | 13 | no regression flagged | no regression flagged |
| #3017 | 100% | 100% -> 100% | 3 | 4 | no regression flagged | no regression flagged |
| #3022 | 100% | 100% -> 100% | 16 | 7 | no regression flagged | no regression flagged |
| #3023 | 84% | n/a -> 90% | 20 | 23 | no regression flagged | no regression flagged |
| #3025 | n/a | n/a -> n/a | 19 | 24 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3026 | n/a | n/a -> n/a | 0 | 15 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3028 | n/a | n/a -> n/a | 14 | 21 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3029 | n/a | n/a -> 100% | 0 | 10 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3030 | 77% | 100% -> 100% | 20 | 25 | no regression flagged, INCONCLUSIVE: only 77% of changed lines reached | no regression flagged |
| #3031 | 100% | 100% -> 100% | 5 | 2 | no regression flagged | no regression flagged |
| #3032 | n/a | n/a -> n/a | 11 | 20 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3033 | 100% | 100% -> 100% | 3 | 5 | no regression flagged | REGRESSION CANDIDATE |
| #3034 | 100% | 100% -> 100% | 4 | 8 | no regression flagged | no regression flagged |
| #3035 | 100% | 100% -> 100% | 10 | 10 | no regression flagged | no regression flagged |
| #3036 | 50% | n/a -> 100% | 3 | 4 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | no regression flagged |
| #3037 | 100% | 100% -> 100% | 12 | 14 | no regression flagged | no regression flagged |
| #3038 | 100% | 100% -> 100% | 18 | 17 | no regression flagged | no regression flagged |
| #3039 | 87% | 87% -> 93% | 14 | 19 | no regression flagged | no regression flagged |
| #3040 | 100% | n/a -> 100% | 4 | 1 | no regression flagged | no regression flagged |
| #3042 | n/a | 0% -> 0% | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #3043 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3045 | n/a | 89% -> 100% | 9 | 6 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3047 | 100% | 100% -> 100% | 18 | 19 | no regression flagged | no regression flagged |
| #3048 | 100% | 100% -> 100% | 4 | 7 | no regression flagged | no regression flagged |
| #3049 | 100% | 100% -> 100% | 11 | 7 | no regression flagged | no regression flagged |
| #3050 | 100% | 100% -> 100% | 10 | 11 | no regression flagged | no regression flagged |
| #3051 | 100% | 100% -> 100% | 8 | 12 | no regression flagged | no regression flagged |
| #3052 | n/a | n/a -> n/a | 1 | 6 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3056 | n/a | 100% -> 100% | 0 | 19 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3057 | n/a | 100% -> 100% | 0 | 1 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3058 | n/a | 100% -> 100% | 0 | 5 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3059 | n/a | 50% -> 50% | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached |
| #3060 | n/a | n/a -> 100% | 0 | 6 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3061 | n/a | 0% -> 0% | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #3063 | 100% | 100% -> 100% | 4 | 7 | no regression flagged | no regression flagged |
| #3064 | 8% | 100% -> 100% | 5 | 10 | no regression flagged, INCONCLUSIVE: only 8% of changed lines reached | no regression flagged |
| #3067 | 100% | 100% -> 100% | 13 | 11 | no regression flagged | no regression flagged |
| #3073 | n/a | n/a -> n/a | 0 | 25 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3074 | 0% | n/a -> n/a | 9 | 18 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged (no measurable changed lines) |
| #3078 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #3080 | n/a | 100% -> 100% | 0 | 1 | no regression flagged (no measurable changed lines) | no regression flagged |
| #3090 | n/a | 71% -> 71% | 1 | 14 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 71% of changed lines reached |
| #3095 | n/a | 0% -> 0% | 20 | 5 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #3097 | n/a | 71% -> 100% | 0 | 8 | no regression flagged (no measurable changed lines) | no regression flagged |
