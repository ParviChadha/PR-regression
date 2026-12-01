# Report: duckdb (baseline pipeline)

62 PR(s) checked, 1239 programs generated, 1239 in use (801 repaired by fix.py; 0 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 62 |
| Compile success, as generated (new / both versions) | 40.3% / 40.3% |
| Compile success, after fix.py (new / both versions) | 95.9% / 95.9% |
| Deterministic on both versions | 1167 of 1188 compiled-on-both programs (98.2%) |
| PRs with at least one behavioral difference | 11 of 62 (17.7%) |
| Differences by verdict (clusters / programs) | intended 59 / 78, unintended 0 / 0, unclear 2 / 2 |
| Regression candidates | 0 of 62 classified: none |
| Changed-line coverage measured | 0 of 62 PRs; at least 80% reached for 0 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 62: #25570, #27289, #27453, #27903, #27979, #28465, #28493, #28515, #28563, #28645, #28646, #28653, #28654, #28669, #28672, #28681, #28682, #28687, #28692, #28695, #28696, #28698, #28706, #28715, #28716, #28717, #28718, #28720, #28737, #28739, #28740, #28741, #28742, #28748, #28751, #28752, #28760, #28768, #28779, #28788, #28791, #28795, #28798, #28802, #28803, #28804, #28810, #28813, #28820, #28862, #28879, #28881, #28882, #28885, #28887, #28890, #28904, #28920, #28930, #28954, #28957, #28968 |
| LLM calls (estimated) | 158 total, 2.5 per PR |
| Wall time of the run.py stage | 3039.7 s |

## Per PR

| PR | Programs (in use) | Compile new / both | Status counts | Differing | Verdict | Coverage | Calls |
|---|---|---|---|---|---|---|---|
| #25570 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #27289 | 20 (20) | 20/20 / 20/20 | output_diff 18, same 2 | 18 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #27453 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #27903 | 20 (20) | 20/20 / 20/20 | output_diff 18, same 2 | 18 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #27979 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28465 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28493 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28515 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28563 | 20 (20) | 16/20 / 16/20 | invalid 4, output_diff 3, same 13 | 3 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28645 | 20 (20) | 20/20 / 20/20 | output_diff 2, same 18 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28646 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28653 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28654 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28669 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28672 | 20 (20) | 20/20 / 20/20 | output_diff 10, same 10 | 10 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28681 | 20 (20) | 20/20 / 20/20 | output_diff 2, same 18 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28682 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28687 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28692 | 20 (20) | 20/20 / 20/20 | output_diff 7, same 13 | 7 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28695 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28696 | 20 (20) | 8/20 / 8/20 | invalid 12, same 8 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28698 | 20 (20) | 20/20 / 20/20 | flaky 1, output_diff 3, same 16 | 3 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28706 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28715 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28716 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28717 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28718 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28720 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28737 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28739 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28740 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28741 | 20 (20) | 19/20 / 19/20 | flaky 1, invalid 1, same 18 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28742 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28748 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28751 | 20 (20) | 19/20 / 19/20 | invalid 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28752 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28760 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28768 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28779 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28788 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28791 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28795 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28798 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28802 | 20 (20) | 20/20 / 20/20 | flaky 10, invalid 5, output_diff 4, same 1 | 4 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28803 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28804 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28810 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28813 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28820 | 20 (20) | 8/20 / 8/20 | invalid 12, same 8 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28862 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28879 | 19 (19) | 19/19 / 19/19 | same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28881 | 20 (20) | 19/20 / 19/20 | flaky 3, invalid 1, same 16 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28882 | 20 (20) | 20/20 / 20/20 | output_diff 12, same 8 | 12 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28885 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28887 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28890 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28904 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28920 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28930 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28954 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28957 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28968 | 20 (20) | 20/20 / 20/20 | flaky 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |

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
| C1 output_diff | 2 | intended (high) | The PR fixes issue #28562 where contains(list, '') erroneously evaluated to true due to an incorrect optimization rule replacing it with a constant. The output change from true to false for lists lacking the empty string is explicitly intended. |
| C2 output_diff | 1 | intended (high) | This is the exact reproduction test case from issue #28562. The PR corrects the behavior so that contains([], '') returns false instead of true. |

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
| C1 output_diff | 1 | intended (high) | Views created through the Relation API now correctly render their stored query AST as SQL in `duckdb_views()`, which directly matches the stated goal of PR #28802. |
| C2 output_diff | 1 | intended (high) | This test case validates views created via the Relation API with `Distinct()`, and the PR explicitly intended to show the SQL definition for such views rather than returning an empty string. |
| C3 output_diff | 1 | intended (high) | The PR aims to always show stored view definitions for Relation API views, so displaying the generated SQL for a joined relation view in `duckdb_views()` is the intended outcome. |
| C4 output_diff | 1 | unclear (medium) | The program results in an abnormal abort (exit -6) on the old version and a timeout on the new version, indicating potential internal issues or undefined behavior unrelated to the PR's core functionality. |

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
