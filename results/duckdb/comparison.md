# Basic vs improved pipeline: duckdb

62 PR(s) run by both pipelines. Basic: the generation prompt has the PR text and diff only, and no coverage loop. Improved: the prompt also names the changed functions (change analysis) and shows upstream tests that use them (test context), and the coverage loop adds programs aimed at changed lines nobody reached. Fixing and classification are the same in both. Definitions as in report.md.

| Measure | Basic | Improved |
|---|---|---|
| Programs generated (mean per PR) | 20.0 | 19.7 |
| Compile success, as generated (new / both) | 40.3% / 40.3% | 36.4% / 35.7% |
| Compile success, after fix.py (new / both) | 95.9% / 95.9% | 84.2% / 83.6% |
| PRs with at least one behavioral difference | 11 of 62 | 12 of 62 |
| Differences by verdict (clusters) | intended 59, unintended 0, unclear 2 | intended 61, unintended 0, unclear 1 |
| Regression candidates | 0: none | 0: none |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 62 | 62 |
| Seeded regressions found | n/a | n/a |
| LLM calls per PR (estimated) | 2.5 | 2.6 |

Changed-line coverage is not available for both pipelines on any of these PRs: either coverage was not measured (targets without a coverage build) or the changed lines have no executable code (e.g. uninstantiated templates).

## Per PR

| PR | Coverage basic | Coverage improved (before -> after loop) | Differing basic | Differing improved | Verdict basic | Verdict improved |
|---|---|---|---|---|---|---|
| #25570 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #27289 | n/a | n/a -> n/a | 18 | 19 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #27453 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #27903 | n/a | n/a -> n/a | 18 | 16 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #27979 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28465 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28493 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28515 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28563 | n/a | n/a -> n/a | 3 | 5 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28645 | n/a | n/a -> n/a | 2 | 1 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28646 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28653 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28654 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28669 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28672 | n/a | n/a -> n/a | 10 | 8 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28681 | n/a | n/a -> n/a | 2 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28682 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28687 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28692 | n/a | n/a -> n/a | 7 | 9 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28695 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28696 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28698 | n/a | n/a -> n/a | 3 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28706 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28715 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28716 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28717 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28718 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28720 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28737 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28739 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28740 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28741 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28742 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28748 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28751 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28752 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28760 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28768 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28779 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28788 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28791 | n/a | n/a -> n/a | 0 | 1 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28795 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28798 | n/a | n/a -> n/a | 5 | 4 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28802 | n/a | n/a -> n/a | 4 | 11 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28803 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28804 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28810 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28813 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28820 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28862 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28879 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28881 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28882 | n/a | n/a -> n/a | 12 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28885 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28887 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28890 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28904 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28920 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28930 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28954 | n/a | n/a -> n/a | 0 | 8 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28957 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
| #28968 | n/a | n/a -> n/a | 0 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | no regression flagged, INCONCLUSIVE: coverage not measured |
