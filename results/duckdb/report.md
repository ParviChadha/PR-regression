# Report: duckdb

39 PR(s) checked, 764 programs generated, 764 in use (542 repaired by fix.py; 0 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 39 |
| Compile success, as generated (new / both versions) | 42.1% / 41.1% |
| Compile success, after fix.py (new / both versions) | 83.5% / 82.5% |
| Deterministic on both versions | 626 of 630 compiled-on-both programs (99.4%) |
| PRs with at least one behavioral difference | 7 of 39 (17.9%) |
| Differences by verdict (clusters / programs) | intended 40 / 57, unintended 0 / 0, unclear 0 / 0 |
| Regression candidates | 0 of 39 classified: none |
| Changed-line coverage measured | 0 of 39 PRs; at least 80% reached for 0 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 39: #27289, #27903, #28465, #28515, #28681, #28687, #28695, #28706, #28718, #28720, #28741, #28742, #28752, #28760, #28768, #28779, #28788, #28791, #28795, #28798, #28802, #28803, #28804, #28810, #28813, #28820, #28862, #28879, #28881, #28882, #28885, #28887, #28890, #28904, #28920, #28930, #28954, #28957, #28968 |
| LLM calls (estimated) | 98 total, 2.5 per PR |
| Wall time of the run.py stage | 1736.3 s |

## Per PR

| PR | Programs (in use) | Compile new / both | Status counts | Differing | Verdict | Coverage | Calls |
|---|---|---|---|---|---|---|---|
| #27289 | 20 (20) | 20/20 / 20/20 | output_diff 19, same 1 | 19 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #27903 | 20 (20) | 20/20 / 20/20 | output_diff 16, same 4 | 16 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28465 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28515 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28681 | 20 (20) | 14/20 / 14/20 | invalid 6, output_diff 2, same 12 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28687 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28695 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28706 | 20 (20) | 4/20 / 4/20 | invalid 16, same 4 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28718 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28720 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28741 | 20 (20) | 20/20 / 20/20 | flaky 2, same 18 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28742 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28752 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28760 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28768 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28779 | 20 (20) | 2/20 / 2/20 | invalid 18, same 2 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28788 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28791 | 20 (20) | 20/20 / 20/20 | output_diff 1, same 19 | 1 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28795 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28798 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28802 | 20 (20) | 20/20 / 20/20 | flaky 2, output_diff 11, same 7 | 11 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28803 | 4 (4) | 4/4 / 4/4 | same 4 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28804 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28810 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28813 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28820 | 20 (20) | 5/20 / 5/20 | invalid 15, same 5 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28862 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28879 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28881 | 20 (20) | 15/20 / 15/20 | invalid 5, same 15 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28882 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28885 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28887 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28890 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28904 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28920 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28930 | 20 (20) | 19/20 / 19/20 | invalid 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28954 | 20 (20) | 19/20 / 11/20 | compile_diff 8, invalid 1, same 11 | 8 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28957 | 20 (20) | 16/20 / 16/20 | invalid 4, same 16 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28968 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |

## PR #27289: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 4 | intended (high) | The PR adds the functions add_grammar_extension and remove_grammar_extension as well as the active column to duckdb_grammar_extensions. |
| C2 output_diff | 1 | intended (high) | The active column on duckdb_grammar_extensions is explicitly added by the PR description. |
| C3 output_diff | 1 | intended (high) | The PR introduces add_grammar_extension which checks whether a grammar extension exists and throws an Invalid Input Error if not. |
| C4 output_diff | 1 | intended (high) | The PR introduces remove_grammar_extension which checks whether a grammar extension exists and throws an Invalid Input Error if not. |
| C5 output_diff | 1 | intended (high) | The PR introduces input validation for add_grammar_extension to check if the argument is null. |
| C6 output_diff | 1 | intended (high) | The PR introduces input validation for remove_grammar_extension to check if the argument is null. |
| C7 output_diff | 1 | intended (high) | The PR adds add_grammar_extension, which handles adding active grammar extensions. |
| C8 output_diff | 1 | intended (high) | The PR adds remove_grammar_extension and add_grammar_extension. |
| C9 output_diff | 1 | intended (high) | The PR's add_grammar_extension function goes through ActiveGrammarExtensionsSetting::SetLocal, respecting locked configurations. |
| C10 output_diff | 1 | intended (high) | The PR's remove_grammar_extension function goes through ActiveGrammarExtensionsSetting::SetLocal, respecting locked configurations. |
| C11 output_diff | 1 | intended (high) | The active column is added to duckdb_grammar_extensions as stated in the PR description. |
| C12 output_diff | 1 | intended (high) | Filtering by the newly added active column is now valid. |

## PR #27903: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 4 | intended (high) | The PR explicitly adds native avg and approx_quantile overloads for TIMESTAMP_NS, preserving nanosecond precision instead of casting to TIMESTAMP. |
| C2 output_diff | 3 | intended (high) | The PR fixes issue #27867 by adding avg overloads for TIME_NS, which previously failed with a binder error. |
| C3 output_diff | 3 | intended (high) | The PR adds native avg overloads for TIMESTAMPTZ_NS as requested in issue #27867, replacing previous binder errors. |
| C4 output_diff | 1 | intended (high) | SUMMARIZE over TIMESTAMP_NS now successfully computes native averages and quantiles without truncation, as described in the PR. |
| C5 output_diff | 1 | intended (high) | The PR registers TIME_NS for approx_quantile to support SUMMARIZE, fixing the previous binder error. |
| C6 output_diff | 1 | intended (high) | The PR registers TIMESTAMPTZ_NS for approx_quantile, enabling quantile calculations for this type. |
| C7 output_diff | 1 | intended (high) | GROUP BY queries with avg(TIME_NS) now bind and execute successfully using the new nanosecond overloads. |
| C8 output_diff | 1 | intended (high) | GROUP BY queries with avg(TIMESTAMP_NS) return TIMESTAMP_NS with full nanosecond precision instead of falling back to TIMESTAMP. |
| C9 output_diff | 1 | intended (high) | SUMMARIZE over multiple nanosecond temporal types now correctly executes and computes summary statistics using the added overloads. |

## PR #28465: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28515: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28681: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR aims to normalize the VARIANT type so equality matches between types constructed via LogicalTypeId::VARIANT and LogicalType::VARIANT(). |
| C2 output_diff | 1 | intended (high) | The PR fixes VARIANT type normalization so that different ways of constructing a VARIANT type compare equal, which is directly stated in the PR description. |

## PR #28687: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28695: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28706: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28718: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28720: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28741: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28742: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28752: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28760: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28768: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28779: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28788: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28791: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically aims to generate join filters for RIGHT ANTI joins, which causes 'EXPLAIN ANALYZE' to report dynamic filters for such queries as shown in the PR description and test case. |

## PR #28795: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28798: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR fixes a bug where struct column qualifications inside index expressions incorrectly lost their table qualifier when the table shares the column's name, as explicitly described in the PR description for queries like CREATE INDEX idx ON s ((s.n::VARCHAR)). |
| C2 output_diff | 1 | intended (high) | The PR stops stripping the table name from column references inside expressions, ensuring expressions like bar.val retain their qualification when the table name matches the column name. |
| C3 output_diff | 1 | intended (high) | The PR correctly preserves the table qualification inside function calls (e.g., lower(data.name)) when the table shares the column name. |
| C4 output_diff | 1 | intended (high) | The PR avoids incorrectly removing table qualifications from inner expressions of indexes created on tables sharing a name with their struct columns. |

## PR #28802: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | Views created via the Relation API now correctly show their SQL definition instead of returning an empty string, as stated in the PR description. |
| C2 output_diff | 1 | intended (high) | Views created through the Relation API now render the stored AST as SQL, which populates the previously empty view definition column. |
| C3 output_diff | 1 | intended (high) | Views created through the Relation API now output the generated SQL definition rather than an empty string. |
| C4 output_diff | 1 | intended (high) | The PR removes the empty-string check in ViewCatalogEntry::ToSQL(), causing relation-based joined views to correctly report a non-empty SQL definition. |
| C5 output_diff | 1 | intended (high) | Information schema views now properly reflect the view definition for relation-based views instead of an empty string. |
| C6 output_diff | 1 | intended (high) | The PR ensures that relation-based views with limit clauses now correctly output their SQL representation. |
| C7 output_diff | 1 | intended (high) | Ordered views created via the Relation API now correctly return their SQL definition instead of an empty string. |
| C8 output_diff | 1 | intended (high) | Union views created via the Relation API now correctly expose their generated SQL definition. |
| C9 output_diff | 1 | intended (high) | Except views created through the Relation API now properly return a non-empty SQL string. |
| C10 output_diff | 1 | intended (high) | All views created via the Relation API now have a non-empty SQL string in duckdb_views() as intended by removing the empty check. |
| C11 output_diff | 1 | intended (high) | Views created through the Relation API now correctly render their stored query AST as SQL instead of an empty string. |

## PR #28803: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28804: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28810: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28813: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28820: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28862: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28879: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28881: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28882: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28885: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28887: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28890: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28904: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28920: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28930: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28954: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [old] | 8 | intended (high) | The PR introduces `DecimalHelper<bignum_t>::RescaleState` and overloads for `Rescale`/`TryRescale` taking it, which enables reusing scratch space across wide-decimal casts as stated in the pull request description and diff. |

## PR #28957: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28968: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
