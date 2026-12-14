# Report: duckdb

62 PR(s) checked, 1474 programs generated, 1474 in use (1309 repaired by fix.py; 7 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 62 |
| Compile success, as generated (new / both versions) | 36.5% / 35.9% |
| Compile success, after fix.py (new / both versions) | 91.1% / 90.6% |
| Deterministic on both versions | 1318 of 1335 compiled-on-both programs (98.7%) |
| PRs with at least one behavioral difference | 16 of 62 (25.8%) |
| Differences by verdict (clusters / programs) | intended 74 / 99, unintended 0 / 0, unclear 2 / 2 |
| Regression candidates | 0 of 62 classified: none |
| Changed-line coverage measured | 62 of 62 PRs; at least 80% reached for 21 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 28: #27289, #27903, #28465, #28515, #28646, #28653, #28654, #28669, #28682, #28687, #28706, #28715, #28739, #28742, #28751, #28795, #28804, #28862, #28879, #28881, #28885, #28887, #28904, #28920, #28930, #28954, #28957, #28968 |
| Changed-line coverage before / after the loop (mean over 49 PRs) | 49.1% / 53.5% |
| LLM calls (estimated) | 270 total, 4.4 per PR |
| Wall time of the run.py stage | 8130.9 s |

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
| #25570 | 25 (25) | 15/25 / 15/25 | invalid 10, same 15 | 0 | no regression flagged (no measurable changed lines) | n/a | 6 |
| #27289 | 25 (25) | 25/25 / 25/25 | output_diff 24, same 1 | 24 | no regression flagged, INCONCLUSIVE: only 40% of changed lines reached | 40% of 62 lines | 3 |
| #27453 | 25 (25) | 0/25 / 0/25 | invalid 25 | 0 | no regression flagged (no measurable changed lines) | n/a | 6 |
| #27903 | 25 (25) | 25/25 / 25/25 | output_diff 21, same 4 | 21 | no regression flagged, INCONCLUSIVE: only 65% of changed lines reached | 65% of 80 lines | 6 |
| #27979 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #28465 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 58% of changed lines reached | 58% of 59 lines | 5 |
| #28493 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 80% of 10 lines | 3 |
| #28515 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 14 lines | 3 |
| #28563 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged | 100% of 3 lines | 4 |
| #28645 | 20 (20) | 20/20 / 20/20 | output_diff 1, same 19 | 1 | no regression flagged | 100% of 2 lines | 3 |
| #28646 | 25 (25) | 25/25 / 25/25 | flaky 2, same 23 | 0 | no regression flagged, INCONCLUSIVE: only 67% of changed lines reached | 67% of 42 lines | 2 |
| #28653 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 16 lines | 5 |
| #28654 | 25 (25) | 25/25 / 25/25 | flaky 1, same 24 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 5 |
| #28669 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 15 lines | 3 |
| #28672 | 20 (20) | 20/20 / 20/20 | output_diff 8, same 12 | 8 | no regression flagged | 100% of 8 lines | 4 |
| #28681 | 25 (25) | 25/25 / 25/25 | output_diff 4, same 21 | 4 | no regression flagged | 100% of 14 lines | 7 |
| #28682 | 25 (25) | 25/25 / 25/25 | invalid 1, same 24 | 0 | no regression flagged, INCONCLUSIVE: only 75% of changed lines reached | 75% of 4 lines | 4 |
| #28687 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 6 lines | 3 |
| #28692 | 20 (20) | 20/20 / 20/20 | output_diff 9, same 11 | 9 | no regression flagged | 100% of 4 lines | 4 |
| #28695 | 25 (25) | 25/25 / 25/25 | flaky 1, invalid 2, same 22 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #28696 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 2 lines | 1 |
| #28698 | 20 (20) | 20/20 / 20/20 | flaky 1, output_diff 2, same 17 | 2 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #28706 | 25 (25) | 4/25 / 4/25 | invalid 21, same 4 | 0 | no regression flagged, INCONCLUSIVE: only 12% of changed lines reached | 12% of 34 lines | 6 |
| #28715 | 25 (25) | 25/25 / 25/25 | output_diff 1, same 24 | 1 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | 50% of 2 lines | 6 |
| #28716 | 25 (25) | 24/25 / 24/25 | invalid 1, same 24 | 0 | no regression flagged | 90% of 21 lines | 6 |
| #28717 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 97% of 35 lines | 4 |
| #28718 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 93% of 69 lines | 3 |
| #28720 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #28737 | 25 (25) | 20/25 / 20/25 | invalid 5, same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 6 |
| #28739 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 5 lines | 3 |
| #28740 | 25 (25) | 4/25 / 4/25 | invalid 21, same 4 | 0 | no regression flagged (no measurable changed lines) | n/a | 6 |
| #28741 | 25 (25) | 25/25 / 25/25 | flaky 2, same 23 | 0 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #28742 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 30% of changed lines reached | 30% of 10 lines | 2 |
| #28748 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 91% of 43 lines | 6 |
| #28751 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | 50% of 2 lines | 5 |
| #28752 | 25 (25) | 25/25 / 25/25 | flaky 2, same 23 | 0 | no regression flagged | 100% of 11 lines | 4 |
| #28760 | 25 (25) | 15/25 / 15/25 | invalid 10, same 15 | 0 | no regression flagged (no measurable changed lines) | n/a | 6 |
| #28768 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 88% of 17 lines | 4 |
| #28779 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 100% of 22 lines | 6 |
| #28788 | 25 (25) | 23/25 / 23/25 | compile_diff 1, flaky 2, invalid 1, same 21 | 1 | no regression flagged | 100% of 4 lines | 6 |
| #28791 | 20 (20) | 20/20 / 20/20 | output_diff 1, same 19 | 1 | no regression flagged | 100% of 1 lines | 4 |
| #28795 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 76% of changed lines reached | 76% of 211 lines | 5 |
| #28798 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged | 100% of 6 lines | 4 |
| #28802 | 20 (20) | 20/20 / 20/20 | invalid 2, output_diff 11, same 7 | 11 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #28803 | 9 (9) | 9/9 / 9/9 | same 9 | 0 | no regression flagged | 100% of 4 lines | 4 |
| #28804 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 5 |
| #28810 | 25 (25) | 0/25 / 0/25 | invalid 25 | 0 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #28813 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged | 93% of 43 lines | 5 |
| #28820 | 25 (25) | 23/25 / 23/25 | invalid 2, output_diff 4, same 19 | 4 | no regression flagged (no measurable changed lines) | n/a | 7 |
| #28862 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 6% of changed lines reached | 6% of 36 lines | 2 |
| #28879 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 123 lines | 3 |
| #28881 | 25 (25) | 20/25 / 20/25 | invalid 5, same 20 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 6 |
| #28882 | 25 (25) | 25/25 / 25/25 | output_diff 4, same 21 | 4 | no regression flagged | 100% of 1 lines | 4 |
| #28885 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 2 lines | 5 |
| #28887 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 1 lines | 4 |
| #28890 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged | 100% of 14 lines | 1 |
| #28904 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 2 lines | 2 |
| #28920 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 9 lines | 4 |
| #28930 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 9 lines | 5 |
| #28954 | 25 (25) | 21/25 / 13/25 | compile_diff 9, invalid 3, same 13 | 9 | no regression flagged, INCONCLUSIVE: only 60% of changed lines reached | 60% of 35 lines | 7 |
| #28957 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 127 lines | 5 |
| #28968 | 25 (25) | 25/25 / 25/25 | flaky 1, same 24 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 51 lines | 5 |

## PR #25570: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #27289: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 4 | intended (high) | The PR adds the `add_grammar_extension` and `remove_grammar_extension` table functions and the `active` column to `duckdb_grammar_extensions()`, making these commands available instead of throwing unknown function/column errors. |
| C2 output_diff | 2 | intended (high) | The PR adds an `active` boolean column to `duckdb_grammar_extensions()`, which allows querying it successfully. |
| C3 output_diff | 1 | intended (high) | The PR introduces `add_grammar_extension` and validates non-existent extension names with a helpful Invalid Input Error. |
| C4 output_diff | 1 | intended (high) | The PR introduces `remove_grammar_extension` and validates non-existent extension names with an Invalid Input Error. |
| C5 output_diff | 1 | intended (high) | The PR introduces `add_grammar_extension` which validates that inputs cannot be NULL. |
| C6 output_diff | 1 | intended (high) | The PR introduces `remove_grammar_extension` which validates that inputs cannot be NULL. |
| C7 output_diff | 1 | intended (high) | The PR implements `add_grammar_extension` as part of managing grammar extensions. |
| C8 output_diff | 1 | intended (high) | The PR implements `remove_grammar_extension` and `add_grammar_extension` to manage grammar extensions. |
| C9 output_diff | 1 | intended (high) | The PR routes `add_grammar_extension` through `ActiveGrammarExtensionsSetting::SetLocal`, which correctly respects locked configurations. |
| C10 output_diff | 1 | intended (high) | The PR routes `remove_grammar_extension` through `ActiveGrammarExtensionsSetting::SetLocal`, which correctly respects locked configurations. |
| C11 output_diff | 1 | intended (high) | The PR adds the `active` column to `duckdb_grammar_extensions()`, allowing it to be selected without binder errors. |
| C12 output_diff | 1 | intended (high) | The PR introduces the `active` column in `duckdb_grammar_extensions()`, making filtering by `active` valid. |

## PR #27453: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #27903: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 6 | intended (high) | The PR intended to add native avg() and approx_quantile() overloads for TIMESTAMP_NS preserving nanosecond precision instead of truncating via implicit cast. |
| C2 output_diff | 3 | intended (high) | The PR specifically adds native avg() overloads for TIME_NS, making previously failing queries succeed. |
| C3 output_diff | 3 | intended (high) | The PR specifically adds native avg() overloads for TIMESTAMPTZ_NS, directly fixing issue #27867. |
| C4 output_diff | 2 | intended (high) | Grouped average over TIMESTAMP_NS now correctly retains TIMESTAMP_NS precision and type instead of falling back to truncated TIMESTAMP. |
| C5 output_diff | 1 | intended (high) | SUMMARIZE over TIMESTAMP_NS now computes average without truncating nanoseconds to microseconds. |
| C6 output_diff | 1 | intended (high) | The PR registers TIME_NS for approximate quantiles, fixing the previous binder error. |
| C7 output_diff | 1 | intended (high) | The PR registers TIMESTAMPTZ_NS for approximate quantiles, fixing the previous binder error. |
| C8 output_diff | 1 | intended (high) | Grouped average over TIME_NS is now supported thanks to the newly added overloads. |
| C9 output_diff | 1 | intended (high) | SUMMARIZE over nanosecond temporal types now correctly resolves avg() and approx_quantile() without binder errors. |
| C10 output_diff | 1 | intended (high) | The PR adds the requested avg() function overload for TIME_NS types. |
| C11 output_diff | 1 | intended (high) | The PR fixes issue #27867 by allowing avg() over TIMESTAMPTZ_NS columns. |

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
| C1 output_diff | 2 | intended (high) | The PR fixes contains(list, '') incorrectly returning true for lists without an empty string by guarding the empty-needle optimization for VARCHAR types. |
| C2 output_diff | 1 | intended (high) | The PR prevents the empty-needle optimization from incorrectly rewriting contains(map, '') to true when the first argument is not a VARCHAR. |
| C3 output_diff | 1 | intended (high) | The EXPLAIN output correctly reflects that the empty-needle optimization is no longer applied to contains(l, '') where l is a list column. |
| C4 output_diff | 1 | intended (high) | The PR ensures contains(array, '') correctly returns false for fixed-size arrays that do not actually contain the empty string. |

## PR #28645: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically fixes the execution order of join conditions in JoinCondition::CreateExpression so that guards like a + b < 1 run before get_bit and prevent out-of-range errors, exactly matching the behavior shown in the test program. |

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
| C1 output_diff | 1 | intended (high) | The PR explicitly states the goal of allowing comparisons between TIMESTAMPTZ and TIMESTAMPTZ_NS without an explicit cast by adding an implicit cast from TIMESTAMP_TZ to TIMESTAMP_TZ_NS. |
| C2 output_diff | 1 | intended (high) | The PR description explicitly mentions that BETWEEN expressions mixing TIMESTAMPTZ and TIMESTAMPTZ_NS should work via implicit casting. |
| C3 output_diff | 1 | intended (high) | The PR mentions COALESCE as one of the constructs where mixing TIMESTAMPTZ and TIMESTAMPTZ_NS should now be supported. |
| C4 output_diff | 1 | intended (high) | Case expressions combining TIMESTAMPTZ and TIMESTAMPTZ_NS are supported by the added implicit cast rule. |
| C5 output_diff | 1 | unclear (high) | The error change is caused by the date_diff function requiring the icu extension to be loaded, which is unrelated to the cast rules change. |
| C6 output_diff | 1 | intended (high) | The PR explicitly mentions list literals mixing the two types as a target for the new implicit cast rule. |
| C7 output_diff | 1 | intended (high) | Functions like greatest that combine these temporal types are intended to work with the new implicit cast rule. |
| C8 output_diff | 1 | intended (high) | COALESCE with multiple arguments mixing TIMESTAMPTZ and TIMESTAMPTZ_NS is explicitly mentioned in the PR description as a target scenario. |

## PR #28681: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR ensures that creating a VARIANT type via LogicalTypeId::VARIANT and LogicalType::VARIANT() both populate the type info, making them compare as equal. |
| C2 output_diff | 1 | intended (high) | Building on cluster C1, different ways of constructing a VARIANT type now correctly produce identical instances that compare equal. |
| C3 output_diff | 1 | intended (high) | The direct goal of the PR is to fix function metadata lookup for functions taking VARIANT parameters so their description and examples are no longer lost. |
| C4 output_diff | 1 | intended (high) | Correctly populating function categories for variant-related functions in duckdb_functions() is part of fixing the VARIANT type normalization. |

## PR #28682: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28687: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28692: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically fixes #28372 where nested UNION chains improperly bypassed intermediate type resolution like DOUBLE before casting to VARCHAR. |
| C2 output_diff | 2 | intended (high) | This is a direct consequence of the fix for parenthesized inner set operations resolving their own result types correctly before outer operations. |
| C3 output_diff | 1 | intended (high) | Ensuring the inner parenthesized set operation resolves its type correctly preserves the precision and type coercion of the inner UNION branch. |
| C4 output_diff | 1 | intended (high) | Decimal types and integer types inside parenthesized inner UNIONs are now correctly resolved prior to the outer UNION operation. |
| C5 output_diff | 1 | intended (high) | Integer conversion is staged through the inner DOUBLE type of the parenthesized UNION operand as intended by the PR. |
| C6 output_diff | 1 | intended (high) | Nested set operation chains correctly resolve inner type widening before reaching the outer VARCHAR UNION branch. |
| C7 output_diff | 1 | intended (high) | Type coercion within the parenthesized inner UNION of boolean and integer correctly resolves before the outer VARCHAR cast. |

## PR #28695: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28696: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28698: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly highlights fixing a wrong result for a CTE inside a nested lateral join using this exact query as the reproduction case. |
| C2 output_diff | 1 | intended (high) | The PR description and linked issue #27759 address an INTERNAL error when executing inserts with triggers that use delimiter join to CTE rewrites, allowing successful execution and correct results. |

## PR #28706: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28715: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR intentionally prevents cheap expressions like comparisons (val = 1, val = 2) from being moved below joins when their inputs are still needed by other expressions, exactly as shown in this plan difference. |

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
| C1 compile_diff [both] | 1 | intended (high) | The PR specifically makes TableCatalogEntry::GetConstraints virtual so that subclasses can override it to lazily load constraints, which compiles successfully on the new version. |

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
| C1 output_diff | 1 | intended (high) | The PR removes the empty-string check in ViewCatalogEntry::ToSQL() so that views created via the Relation API correctly render their stored AST instead of an empty string, making has_sql true. |
| C2 output_diff | 1 | intended (high) | Views created via the Relation API now correctly show their rendered SQL definition in duckdb_views() rather than an empty string. |
| C3 output_diff | 1 | intended (high) | The PR fixes views created through the Relation API to correctly display their stored query AST as SQL definitions in duckdb_views(). |
| C4 output_diff | 1 | intended (high) | Views created via relation joins now correctly have a non-empty SQL string rendered from their stored AST. |
| C5 output_diff | 1 | intended (high) | Information schema views now correctly reflect the view definition for relation-created views, as intended by removing the empty-string check. |
| C6 output_diff | 1 | intended (high) | Views created with limit/offset via the Relation API now correctly render their SQL definition instead of returning an empty string. |
| C7 output_diff | 1 | intended (high) | Views created with ordering via the Relation API now correctly render their SQL definition instead of returning an empty string. |
| C8 output_diff | 1 | intended (high) | Views created via union relations now correctly show a non-empty SQL definition. |
| C9 output_diff | 1 | intended (high) | Views created via except relations now correctly show a non-empty SQL definition. |
| C10 output_diff | 1 | intended (high) | Relation-created views now correctly return a non-empty SQL definition in duckdb_views(). |
| C11 output_diff | 1 | intended (high) | The PR explicitly aims to render stored ASTs for relation-created views, resulting in a populated SQL column instead of an empty string. |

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
| C1 output_diff | 2 | intended (high) | The PR explicitly adds 'glue' and 'legacy_parser' to the default extension table so they appear in duckdb_extensions(). |
| C2 output_diff | 1 | intended (high) | The PR adds both 'glue' and 'legacy_parser' to the default extensions table, so querying them together correctly yields a count of 2. |
| C3 output_diff | 1 | intended (high) | Adding two new default extensions (which are uninstalled by default) increases the count of uninstalled extensions in duckdb_extensions() by 2. |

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
| C1 output_diff | 1 | intended (high) | The PR marks the first character of a custom newline as requiring quotes, so values containing that character are now correctly quoted. |
| C2 output_diff | 1 | intended (high) | The PR marks the first character of a custom newline as requiring quotes, so values containing that character are now correctly quoted. |
| C3 output_diff | 1 | intended (high) | The PR marks the first character of a custom newline as requiring quotes, so values containing that character are now correctly quoted. |
| C4 output_diff | 1 | intended (high) | The PR marks the first character of a custom newline as requiring quotes, so values containing that character are now correctly quoted. |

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
| C1 compile_diff [old] | 8 | intended (high) | The PR introduces `DecimalHelper<bignum_t>::RescaleState` and the corresponding `Rescale` overload taking it, which these probe programs test successfully. |
| C2 compile_diff [both] | 1 | unclear (high) | The test program fails to compile on both versions due to its own incorrect construction of `duckdb::bignum_t`, so it provides no useful signal about library changes. |

## PR #28957: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #28968: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
