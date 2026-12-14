# Report: duckdb (baseline pipeline)

62 PR(s) checked, 1239 programs generated, 1239 in use (888 repaired by fix.py; 0 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 62 |
| Compile success, as generated (new / both versions) | 40.3% / 40.3% |
| Compile success, after fix.py (new / both versions) | 98.5% / 98.5% |
| Deterministic on both versions | 1199 of 1221 compiled-on-both programs (98.2%) |
| PRs with at least one behavioral difference | 11 of 62 (17.7%) |
| Differences by verdict (clusters / programs) | intended 59 / 79, unintended 0 / 0, unclear 1 / 1 |
| Regression candidates | 0 of 62 classified: none |
| Changed-line coverage measured | 62 of 62 PRs; at least 80% reached for 23 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 29: #27289, #27903, #28465, #28515, #28646, #28653, #28654, #28669, #28682, #28687, #28706, #28716, #28718, #28739, #28742, #28751, #28795, #28804, #28813, #28862, #28879, #28881, #28885, #28887, #28904, #28920, #28930, #28957, #28968 |
| Changed-line coverage before / after the loop (mean over 52 PRs) | 52.0% / 52.0% |
| LLM calls (estimated) | 170 total, 2.7 per PR |
| Wall time of the run.py stage | 7060.1 s |

## Seeded PRs with a known answer

A small set; recall here is not a general estimate.

| PR | Expected | Pipeline | Match | Note |
|---|---|---|---|---|
| #27903 | unintended | no regression flagged | no | intended fix plus two regressions fixed in #28401: avg/approx_quantile of TIMESTAMP_S, TIMESTAMP_MS and DATE no longer widened to TIMESTAMP, infinite TIMESTAMP_NS became finite in approx_quantile |
| #27289 | intended | no regression flagged | yes | intended new behavior (functions to add, list and remove grammar extensions) |

Recall on seeded regressions: 0/1

## Per PR

| PR | Programs (in use) | Compile new / both | Status counts | Differing | Verdict | Coverage | Calls |
|---|---|---|---|---|---|---|---|
| #25570 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 2 lines | 3 |
| #27289 | 20 (20) | 20/20 / 20/20 | output_diff 18, same 2 | 18 | no regression flagged, INCONCLUSIVE: only 40% of changed lines reached | 40% of 62 lines | 2 |
| #27453 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 6 lines | 2 |
| #27903 | 20 (20) | 20/20 / 20/20 | output_diff 18, same 2 | 18 | no regression flagged, INCONCLUSIVE: only 66% of changed lines reached | 66% of 80 lines | 4 |
| #27979 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #28465 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 58% of changed lines reached | 58% of 59 lines | 3 |
| #28493 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 80% of 10 lines | 1 |
| #28515 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 14 lines | 3 |
| #28563 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged | 100% of 3 lines | 5 |
| #28645 | 20 (20) | 20/20 / 20/20 | output_diff 2, same 18 | 2 | no regression flagged | 100% of 2 lines | 3 |
| #28646 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 57% of changed lines reached | 57% of 42 lines | 1 |
| #28653 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 16 lines | 3 |
| #28654 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 3 |
| #28669 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 15 lines | 3 |
| #28672 | 20 (20) | 20/20 / 20/20 | output_diff 10, same 10 | 10 | no regression flagged | 100% of 8 lines | 4 |
| #28681 | 20 (20) | 20/20 / 20/20 | output_diff 2, same 18 | 2 | no regression flagged | 100% of 14 lines | 4 |
| #28682 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 25% of changed lines reached | 25% of 4 lines | 1 |
| #28687 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 6 lines | 3 |
| #28692 | 20 (20) | 20/20 / 20/20 | output_diff 7, same 13 | 7 | no regression flagged | 100% of 4 lines | 4 |
| #28695 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #28696 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 2 lines | 5 |
| #28698 | 20 (20) | 20/20 / 20/20 | flaky 1, output_diff 3, same 16 | 3 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #28706 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 15% of changed lines reached | 15% of 34 lines | 2 |
| #28715 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 2 lines | 1 |
| #28716 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 21 lines | 3 |
| #28717 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 94% of 35 lines | 1 |
| #28718 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 58% of changed lines reached | 58% of 69 lines | 1 |
| #28720 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #28737 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 1 |
| #28739 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 5 lines | 1 |
| #28740 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #28741 | 20 (20) | 19/20 / 19/20 | flaky 1, invalid 1, same 18 | 0 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #28742 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 30% of changed lines reached | 30% of 10 lines | 2 |
| #28748 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 91% of 43 lines | 3 |
| #28751 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | 50% of 2 lines | 4 |
| #28752 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 91% of 11 lines | 3 |
| #28760 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 8 lines | 3 |
| #28768 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 82% of 17 lines | 3 |
| #28779 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 22 lines | 2 |
| #28788 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 4 lines | 1 |
| #28791 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 1 lines | 3 |
| #28795 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 75% of changed lines reached | 75% of 211 lines | 3 |
| #28798 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged | 100% of 6 lines | 4 |
| #28802 | 20 (20) | 20/20 / 20/20 | flaky 3, invalid 13, output_diff 3, same 1 | 3 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #28803 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 4 lines | 1 |
| #28804 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 3 |
| #28810 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 86% of 21 lines | 3 |
| #28813 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 43 lines | 3 |
| #28820 | 20 (20) | 8/20 / 8/20 | invalid 12, same 8 | 0 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #28862 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 6% of changed lines reached | 6% of 36 lines | 1 |
| #28879 | 19 (19) | 19/19 / 19/19 | same 19 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 123 lines | 1 |
| #28881 | 20 (20) | 20/20 / 20/20 | flaky 3, same 17 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 5 |
| #28882 | 20 (20) | 20/20 / 20/20 | output_diff 12, same 8 | 12 | no regression flagged | 100% of 1 lines | 4 |
| #28885 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 2 lines | 3 |
| #28887 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 1 lines | 2 |
| #28890 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 14 lines | 3 |
| #28904 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 2 lines | 2 |
| #28920 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 9 lines | 2 |
| #28930 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 9 lines | 2 |
| #28954 | 20 (20) | 15/20 / 15/20 | invalid 5, same 15 | 0 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #28957 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 127 lines | 1 |
| #28968 | 20 (20) | 20/20 / 20/20 | flaky 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 51 lines | 1 |

## PR #25570: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #27289: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR adds the `remove_grammar_extension` function and the `active` column to `duckdb_grammar_extensions()`. |
| C2 output_diff | 2 | intended (high) | The PR adds the `active` column to `duckdb_grammar_extensions()`. |
| C3 output_diff | 1 | intended (high) | The PR adds the `active` column to `duckdb_grammar_extensions()`. |
| C4 output_diff | 1 | intended (high) | The PR adds the `add_grammar_extension` function with error checking for nonexistent names. |
| C5 output_diff | 1 | intended (high) | The PR adds the `remove_grammar_extension` function with error checking for nonexistent names. |
| C6 output_diff | 1 | intended (high) | The PR adds `add_grammar_extension` which checks for NULL inputs. |
| C7 output_diff | 1 | intended (high) | The PR adds `remove_grammar_extension` which checks for NULL inputs. |
| C8 output_diff | 1 | intended (high) | The PR adds the `add_grammar_extension` table function. |
| C9 output_diff | 1 | intended (high) | The PR adds `remove_grammar_extension` and `add_grammar_extension` table functions. |
| C10 output_diff | 1 | intended (high) | The PR adds the `active` column to `duckdb_grammar_extensions()` and the `add`/`remove` functions. |
| C11 output_diff | 1 | intended (high) | The PR binds `add_grammar_extension` through `ActiveGrammarExtensionsSetting`, respecting configuration locks. |
| C12 output_diff | 1 | intended (high) | The PR registers `add_grammar_extension` expecting a VARCHAR argument. |

## PR #27453: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #27903: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 6 | intended (high) | The PR explicitly adds native avg() overloads for TIMESTAMPTZ_NS and TIME_NS, fixing the previous binder error. |
| C2 output_diff | 5 | intended (high) | The PR adds support for TIMESTAMP_NS in avg() and approx_quantile() rather than falling back to lossy casting to TIMESTAMP. |
| C3 output_diff | 2 | intended (high) | The PR registers TIMESTAMPTZ_NS and TIME_NS for approx_quantile() as required by SUMMARIZE. |
| C4 output_diff | 2 | intended (high) | Grouped average queries over TIMESTAMPTZ_NS and TIME_NS now correctly bind and compute using the newly added overloads. |
| C5 output_diff | 1 | intended (high) | SUMMARIZE over TIMESTAMP_NS now correctly computes avg() with nanosecond precision instead of truncating via microsecond TIMESTAMP casts. |
| C6 output_diff | 1 | intended (high) | The return type of avg() over TIMESTAMP_NS is now correctly TIMESTAMP_NS rather than TIMESTAMP. |
| C7 output_diff | 1 | intended (high) | SUMMARIZE over multiple nanosecond temporal types now successfully computes averages and quantiles without failing on binder errors. |

## PR #27979: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28465: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28493: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28515: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28563: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 3 | intended (high) | The PR fixes an issue where contains(list, '') incorrectly optimized to true for lists not containing the empty string, and the new outputs correctly evaluate to false. |
| C2 output_diff | 1 | intended (high) | This is the exact reproduction case described in issue #28562 and fixed by the PR, where empty lists and list columns without the empty string now correctly return false instead of true. |

## PR #28645: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR fixes the evaluation order of join condition conjuncts by changing CreateExpression to build AND(condition, expression) instead of reversing it, which allows short-circuiting guards like a + b > 1 to prevent out-of-range errors in subsequent expressions. |
| C2 output_diff | 1 | intended (high) | This is the exact reproduction test case for issue #28628 mentioned in the PR description, where changing the conjunction order prevents the out-of-range error from `get_bit` when evaluated after a guard condition. |

## PR #28646: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28653: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28654: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28669: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28672: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR description explicitly states that COALESCE and other operators mixing TIMESTAMPTZ and TIMESTAMPTZ_NS should now work via implicit casting. |
| C2 output_diff | 1 | intended (high) | The PR description notes that BETWEEN clauses mixing TIMESTAMPTZ and TIMESTAMPTZ_NS should now be supported. |
| C3 output_diff | 1 | unclear (high) | The error message changed because the icu extension is not loaded in this environment, which is unrelated to the library's internal cast rules for TIMESTAMPTZ types. |
| C4 output_diff | 1 | intended (high) | The PR description mentions that CASE expressions mixing the two timestamp-tz types will now succeed using implicit casts. |
| C5 output_diff | 1 | intended (high) | The PR's stated goal is to allow comparisons between TIMESTAMPTZ_NS and TIMESTAMPTZ without an explicit cast. |
| C6 output_diff | 1 | intended (high) | Functions like GREATEST that combine TIMESTAMPTZ and TIMESTAMPTZ_NS are intended to be supported via implicit casting. |
| C7 output_diff | 1 | intended (high) | Functions like LEAST that combine TIMESTAMPTZ and TIMESTAMPTZ_NS are intended to be supported via implicit casting. |
| C8 output_diff | 1 | intended (high) | Combining TIMESTAMPTZ and TIMESTAMPTZ_NS in set operations or UNION/VALUES lists is intended to succeed now. |
| C9 output_diff | 1 | intended (high) | The PR description specifically lists list literals mixing TIMESTAMPTZ and TIMESTAMPTZ_NS as a case that should now bind successfully. |

## PR #28681: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR updates `GetBuiltinTypeInfo` to automatically populate the type info for `VARIANT` when created via `LogicalTypeId::VARIANT`, making it equal to `LogicalType::VARIANT()`, which fixes metadata comparison as described in the PR. |
| C2 output_diff | 1 | intended (high) | This is the exact issue described in the pull request description: function metadata (description and examples) for `variant_contains` is now correctly matched and returned. |

## PR #28682: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28687: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28692: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 3 | intended (high) | Directly implements the fix for issue #28372 by preventing the PEG transformer from flattening parenthesized inner UNION chains, preserving the intermediate DOUBLE result type. |
| C2 output_diff | 1 | intended (high) | Applies the same parenthesized set-operation nesting logic to nested left-hand side unions, correctly staging type promotion through intermediate set nodes. |
| C3 output_diff | 1 | intended (high) | Ensures parenthesized UNION ALL chains also stage type conversions correctly rather than merging prematurely into a flat N-ary node. |
| C4 output_diff | 1 | intended (high) | Extends the fix to parenthesized set operations involving CTEs or projections, correctly preserving the inner type before outer unification. |
| C5 output_diff | 1 | intended (high) | Applies the same correct type-resolution behavior for negative numeric values in parenthesized UNION chains as described in issue #28372. |

## PR #28695: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28696: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28698: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly states it fixes a wrong result for a CTE inside a nested lateral join, giving the exact query used in this test and showing the correct answer. |
| C2 output_diff | 1 | intended (high) | The PR fixes an issue where dependent joins reading CTEs crashed or gave incorrect behavior (linked issue #27759), enabling triggers and inserts that previously failed or misbehaved. |
| C3 output_diff | 1 | intended (high) | This program tests the `l` table row count for the same trigger scenario as C2, which was previously failing to execute or populate correctly due to the flattened join bug. |

## PR #28706: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28715: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28716: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28717: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28718: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28720: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28737: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28739: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28740: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28741: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28742: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28748: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28751: clusters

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

## PR #28795: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28798: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically aims to keep the struct column qualifier in index expressions when the table shares the column's name, preventing the struct access from losing its qualifier. |
| C2 output_diff | 1 | intended (high) | This is part of the PR's fix to avoid stripping table qualification from inner expressions when tables share names with struct columns. |
| C3 output_diff | 1 | intended (high) | This matches the PR goal of preserving the table qualifier for struct fields inside functions or expressions. |
| C4 output_diff | 1 | intended (high) | The PR correctly preserves the struct member access qualifiers inside binary expressions instead of erroneously stripping them. |

## PR #28802: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR removes the empty-string check in ViewCatalogEntry::ToSQL() so that views created through the Relation API render their stored AST instead of an empty string, which directly matches the new output showing the view definition. |
| C2 output_diff | 1 | intended (high) | The view created via relation methods (Distinct()) previously had no cached SQL string and returned an empty definition; the PR's goal is to render the stored AST for these views. |
| C3 output_diff | 1 | intended (high) | Views created via relation joins previously showed empty SQL in duckdb_views(), and this PR successfully renders the stored query AST as intended. |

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
| C1 output_diff | 2 | intended (high) | The PR specifically sets requires_quotes for the custom newline character to ensure CSV values containing it are properly quoted. |
| C2 output_diff | 1 | intended (high) | Values containing a custom pipe newline character are now correctly quoted according to the PR's goal. |
| C3 output_diff | 1 | intended (high) | Values containing a custom tab newline character are now correctly quoted as intended by the PR. |
| C4 output_diff | 1 | intended (high) | Multiple rows with custom semicolon newlines are now correctly quoted when they contain the newline character. |
| C5 output_diff | 1 | intended (high) | Values containing an exclamation mark custom newline are now properly quoted. |
| C6 output_diff | 1 | intended (high) | Headers containing custom newline characters are now properly quoted as part of the CSV writer options change. |
| C7 output_diff | 1 | intended (high) | Columns containing custom newline characters are now correctly quoted. |
| C8 output_diff | 1 | intended (high) | Values containing a backslash custom newline are now correctly quoted. |
| C9 output_diff | 1 | intended (high) | Values containing a space custom newline are now correctly quoted. |
| C10 output_diff | 1 | intended (high) | Unicode values containing a custom newline are now properly quoted. |
| C11 output_diff | 1 | intended (high) | Longer strings containing the custom newline character are now correctly quoted as intended by the PR. |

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

## PR #28957: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28968: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
