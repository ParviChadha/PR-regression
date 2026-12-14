# Basic vs improved pipeline: duckdb

62 PR(s) run by both pipelines. Basic: the generation prompt has the PR text and diff only, and no coverage loop. Improved: the prompt also names the changed functions (change analysis) and shows upstream tests that use them (test context), and the coverage loop adds programs aimed at changed lines nobody reached. Fixing and classification are the same in both. Definitions as in report.md.

| Measure | Basic | Improved |
|---|---|---|
| Programs generated (mean per PR) | 20.0 | 23.8 |
| Compile success, as generated (new / both) | 40.3% / 40.3% | 36.5% / 35.9% |
| Compile success, after fix.py (new / both) | 98.5% / 98.5% | 91.1% / 90.6% |
| PRs with at least one behavioral difference | 11 of 62 | 16 of 62 |
| Differences by verdict (clusters) | intended 59, unintended 0, unclear 1 | intended 74, unintended 0, unclear 2 |
| Regression candidates | 0: none | 0: none |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 29 | 28 |
| Seeded regressions found | n/a | n/a |
| LLM calls per PR (estimated) | 2.7 | 4.4 |

## Changed-line coverage (48 PRs measured by both)

| | Basic | Improved, before the coverage loop | Improved, after the coverage loop |
|---|---|---|---|
| Mean changed-line coverage | 48.3% | 48.8% | 53.3% |
| PRs with at least 80% reached | 19 | 19 | 21 |

Basic -> improved before the loop is the effect of change analysis and test context in the prompt; before -> after the loop is the effect of the coverage loop.

## Per PR

| PR | Coverage basic | Coverage improved (before -> after loop) | Differing basic | Differing improved | Verdict basic | Verdict improved |
|---|---|---|---|---|---|---|
| #25570 | 100% | n/a -> n/a | 0 | 0 | no regression flagged | no regression flagged (no measurable changed lines) |
| #27289 | 40% | 40% -> 40% | 18 | 24 | no regression flagged, INCONCLUSIVE: only 40% of changed lines reached | no regression flagged, INCONCLUSIVE: only 40% of changed lines reached |
| #27453 | 100% | n/a -> n/a | 0 | 0 | no regression flagged | no regression flagged (no measurable changed lines) |
| #27903 | 66% | 65% -> 65% | 18 | 21 | no regression flagged, INCONCLUSIVE: only 66% of changed lines reached | no regression flagged, INCONCLUSIVE: only 65% of changed lines reached |
| #27979 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28465 | 58% | 58% -> 58% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 58% of changed lines reached | no regression flagged, INCONCLUSIVE: only 58% of changed lines reached |
| #28493 | 80% | 80% -> 80% | 0 | 0 | no regression flagged | no regression flagged |
| #28515 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28563 | 100% | 100% -> 100% | 4 | 5 | no regression flagged | no regression flagged |
| #28645 | 100% | 100% -> 100% | 2 | 1 | no regression flagged | no regression flagged |
| #28646 | 57% | 67% -> 67% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 57% of changed lines reached | no regression flagged, INCONCLUSIVE: only 67% of changed lines reached |
| #28653 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28654 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28669 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28672 | 100% | 100% -> 100% | 10 | 8 | no regression flagged | no regression flagged |
| #28681 | 100% | 93% -> 100% | 2 | 4 | no regression flagged | no regression flagged |
| #28682 | 25% | 75% -> 75% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 25% of changed lines reached | no regression flagged, INCONCLUSIVE: only 75% of changed lines reached |
| #28687 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28692 | 100% | 100% -> 100% | 7 | 9 | no regression flagged | no regression flagged |
| #28695 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28696 | 100% | 100% -> 100% | 0 | 0 | no regression flagged | no regression flagged |
| #28698 | n/a | n/a -> n/a | 3 | 2 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28706 | 15% | 12% -> 12% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 15% of changed lines reached | no regression flagged, INCONCLUSIVE: only 12% of changed lines reached |
| #28715 | 100% | 50% -> 50% | 0 | 1 | no regression flagged | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached |
| #28716 | 0% | 90% -> 90% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged |
| #28717 | 94% | 97% -> 97% | 0 | 0 | no regression flagged | no regression flagged |
| #28718 | 58% | 93% -> 93% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 58% of changed lines reached | no regression flagged |
| #28720 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28737 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28739 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28740 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28741 | n/a | n/a -> n/a | 0 | 0 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28742 | 30% | 30% -> 30% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 30% of changed lines reached | no regression flagged, INCONCLUSIVE: only 30% of changed lines reached |
| #28748 | 91% | 91% -> 91% | 0 | 0 | no regression flagged | no regression flagged |
| #28751 | 50% | 50% -> 50% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached |
| #28752 | 91% | 91% -> 100% | 0 | 0 | no regression flagged | no regression flagged |
| #28760 | 100% | n/a -> n/a | 0 | 0 | no regression flagged | no regression flagged (no measurable changed lines) |
| #28768 | 82% | 88% -> 88% | 0 | 0 | no regression flagged | no regression flagged |
| #28779 | 100% | 0% -> 100% | 0 | 0 | no regression flagged | no regression flagged |
| #28788 | 100% | 100% -> 100% | 0 | 1 | no regression flagged | no regression flagged |
| #28791 | 100% | 100% -> 100% | 0 | 1 | no regression flagged | no regression flagged |
| #28795 | 75% | 76% -> 76% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 75% of changed lines reached | no regression flagged, INCONCLUSIVE: only 76% of changed lines reached |
| #28798 | 100% | 100% -> 100% | 5 | 4 | no regression flagged | no regression flagged |
| #28802 | n/a | n/a -> n/a | 3 | 11 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28803 | 100% | 100% -> 100% | 0 | 0 | no regression flagged | no regression flagged |
| #28804 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28810 | 86% | n/a -> n/a | 0 | 0 | no regression flagged | no regression flagged (no measurable changed lines) |
| #28813 | 0% | 93% -> 93% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged |
| #28820 | n/a | n/a -> n/a | 0 | 4 | no regression flagged (no measurable changed lines) | no regression flagged (no measurable changed lines) |
| #28862 | 6% | 6% -> 6% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 6% of changed lines reached | no regression flagged, INCONCLUSIVE: only 6% of changed lines reached |
| #28879 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28881 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28882 | 100% | 0% -> 100% | 12 | 4 | no regression flagged | no regression flagged |
| #28885 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28887 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28890 | 100% | 100% -> 100% | 0 | 0 | no regression flagged | no regression flagged |
| #28904 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28920 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28930 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28954 | n/a | 60% -> 60% | 0 | 9 | no regression flagged (no measurable changed lines) | no regression flagged, INCONCLUSIVE: only 60% of changed lines reached |
| #28957 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
| #28968 | 0% | 0% -> 0% | 0 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached |
