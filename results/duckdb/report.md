# Report: duckdb

62 PR(s) checked, 1224 programs generated, 1224 in use (920 repaired by fix.py; 0 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 62 |
| Compile success, as generated (new / both versions) | 36.4% / 35.7% |
| Compile success, after fix.py (new / both versions) | 84.2% / 83.6% |
| Deterministic on both versions | 1015 of 1023 compiled-on-both programs (99.2%) |
| PRs with at least one behavioral difference | 12 of 62 (19.4%) |
| Differences by verdict (clusters / programs) | intended 61 / 81, unintended 0 / 0, unclear 1 / 1 |
| Regression candidates | 0 of 62 classified: none |
| Changed-line coverage measured | 0 of 62 PRs; at least 80% reached for 0 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 62: #25570, #27289, #27453, #27903, #27979, #28465, #28493, #28515, #28563, #28645, #28646, #28653, #28654, #28669, #28672, #28681, #28682, #28687, #28692, #28695, #28696, #28698, #28706, #28715, #28716, #28717, #28718, #28720, #28737, #28739, #28740, #28741, #28742, #28748, #28751, #28752, #28760, #28768, #28779, #28788, #28791, #28795, #28798, #28802, #28803, #28804, #28810, #28813, #28820, #28862, #28879, #28881, #28882, #28885, #28887, #28890, #28904, #28920, #28930, #28954, #28957, #28968 |
| LLM calls (estimated) | 162 total, 2.6 per PR |
| Wall time of the run.py stage | 2594.0 s |

## Per PR

| PR | Programs (in use) | Compile new / both | Status counts | Differing | Verdict | Coverage | Calls |
|---|---|---|---|---|---|---|---|
| #25570 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #27289 | 20 (20) | 20/20 / 20/20 | output_diff 19, same 1 | 19 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #27453 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #27903 | 20 (20) | 20/20 / 20/20 | output_diff 16, same 4 | 16 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #27979 | 20 (20) | 15/20 / 15/20 | invalid 5, same 15 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28465 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28493 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28515 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28563 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28645 | 20 (20) | 20/20 / 20/20 | output_diff 1, same 19 | 1 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28646 | 20 (20) | 20/20 / 20/20 | flaky 2, same 18 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28653 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28654 | 20 (20) | 19/20 / 19/20 | invalid 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28669 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28672 | 20 (20) | 20/20 / 20/20 | output_diff 8, same 12 | 8 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28681 | 20 (20) | 14/20 / 14/20 | invalid 6, output_diff 2, same 12 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28682 | 20 (20) | 20/20 / 20/20 | invalid 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28687 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28692 | 20 (20) | 20/20 / 20/20 | output_diff 9, same 11 | 9 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28695 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28696 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28698 | 20 (20) | 20/20 / 20/20 | flaky 1, output_diff 2, same 17 | 2 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 4 |
| #28706 | 20 (20) | 4/20 / 4/20 | invalid 16, same 4 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28715 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28716 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28717 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28718 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28720 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28737 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28739 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28740 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28741 | 20 (20) | 20/20 / 20/20 | flaky 2, same 18 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 2 |
| #28742 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 1 |
| #28748 | 20 (20) | 19/20 / 19/20 | invalid 1, same 19 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
| #28751 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged, INCONCLUSIVE: coverage not measured | n/a | 3 |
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

## PR #25570: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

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

## PR #27453: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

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
| C1 output_diff | 1 | intended (high) | The PR aims to normalize the VARIANT type so equality matches between types constructed via LogicalTypeId::VARIANT and LogicalType::VARIANT(). |
| C2 output_diff | 1 | intended (high) | The PR fixes VARIANT type normalization so that different ways of constructing a VARIANT type compare equal, which is directly stated in the PR description. |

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
