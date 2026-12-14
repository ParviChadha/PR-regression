# Report: quantlib (baseline pipeline)

60 PR(s) checked, 1181 programs generated, 1181 in use (886 repaired by fix.py; 396 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 60 |
| Compile success, as generated (new / both versions) | 41.2% / 37.3% |
| Compile success, after fix.py (new / both versions) | 51.7% / 48.4% |
| Deterministic on both versions | 572 of 572 compiled-on-both programs (100.0%) |
| PRs with at least one behavioral difference | 40 of 60 (66.7%) |
| Differences by verdict (clusters / programs) | intended 206 / 294, unintended 0 / 0, unclear 11 / 125 |
| Regression candidates | 0 of 60 classified: none |
| Changed-line coverage measured | 60 of 60 PRs; at least 80% reached for 23 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 4: #3030, #3036, #3064, #3074 |
| Changed-line coverage before / after the loop (mean over 27 PRs) | 88.1% / 88.1% |
| LLM calls (estimated) | 180 total, 3.0 per PR |
| Wall time of the run.py stage | 488.2 s |

## Seeded PRs with a known answer

A small set; recall here is not a general estimate.

| PR | Expected | Pipeline | Match | Note |
|---|---|---|---|---|
| #3051 | intended | no regression flagged | yes | intended change (Serbia calendar: Easter, Labour Day and Sunday holidays); QuantLib's history names no PR as the cause of a regression |
| #3080 | intended | no regression flagged | yes | intended change (BachelierCalculator theta and vanna) |

Recall on seeded regressions: n/a

## Per PR

| PR | Programs (in use) | Compile new / both | Status counts | Differing | Verdict | Coverage | Calls |
|---|---|---|---|---|---|---|---|
| #2920 | 20 (20) | 20/20 / 20/20 | output_diff 10, same 10 | 10 | no regression flagged | 83% of 18 lines | 2 |
| #2932 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #2945 | 20 (20) | 20/20 / 20/20 | output_diff 15, same 5 | 15 | no regression flagged | 100% of 5 lines | 2 |
| #2971 | 19 (19) | 0/19 / 0/19 | invalid 19 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #2986 | 20 (20) | 13/20 / 0/20 | compile_diff 13, invalid 7 | 13 | no regression flagged | 90% of 38 lines | 4 |
| #2996 | 20 (20) | 0/20 / 0/20 | compile_diff 13, invalid 7 | 13 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #2997 | 20 (20) | 20/20 / 20/20 | output_diff 2, same 18 | 2 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #2999 | 21 (21) | 0/21 / 0/21 | invalid 21 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3000 | 19 (19) | 0/19 / 0/19 | invalid 19 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3001 | 20 (20) | 0/20 / 0/20 | compile_diff 20 | 20 | no regression flagged (no measurable changed lines) | n/a | 2 |
| #3004 | 20 (20) | 20/20 / 20/20 | same 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 1 |
| #3005 | 20 (20) | 0/20 / 0/20 | compile_diff 20 | 20 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3011 | 19 (19) | 0/19 / 0/19 | invalid 19 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3012 | 20 (20) | 20/20 / 20/20 | output_diff 14, same 6 | 14 | no regression flagged | 100% of 2 lines | 2 |
| #3014 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3015 | 19 (19) | 0/19 / 0/19 | compile_diff 19 | 19 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3016 | 20 (20) | 20/20 / 20/20 | output_diff 11, same 9 | 11 | no regression flagged | 100% of 1 lines | 3 |
| #3017 | 20 (20) | 19/20 / 19/20 | invalid 1, output_diff 3, same 16 | 3 | no regression flagged | 100% of 1 lines | 4 |
| #3022 | 20 (20) | 20/20 / 20/20 | output_diff 16, same 4 | 16 | no regression flagged | 100% of 7 lines | 2 |
| #3023 | 20 (20) | 20/20 / 9/20 | compile_diff 11, output_diff 9 | 20 | no regression flagged | 84% of 19 lines | 4 |
| #3025 | 19 (19) | 0/19 / 0/19 | compile_diff 19 | 19 | no regression flagged (no measurable changed lines) | n/a | 2 |
| #3026 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3028 | 19 (19) | 16/19 / 16/19 | invalid 3, output_diff 14, same 2 | 14 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3029 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3030 | 20 (20) | 19/20 / 4/20 | compile_diff 16, output_diff 4 | 20 | no regression flagged, INCONCLUSIVE: only 77% of changed lines reached | 77% of 26 lines | 4 |
| #3031 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged | 100% of 3 lines | 4 |
| #3032 | 16 (16) | 14/16 / 14/16 | invalid 2, output_diff 11, same 3 | 11 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3033 | 20 (20) | 20/20 / 20/20 | output_diff 3, same 17 | 3 | no regression flagged | 100% of 4 lines | 2 |
| #3034 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged | 100% of 1 lines | 3 |
| #3035 | 20 (20) | 20/20 / 20/20 | output_diff 10, same 10 | 10 | no regression flagged | 100% of 1 lines | 2 |
| #3036 | 20 (20) | 16/20 / 16/20 | compile_diff 2, invalid 2, output_diff 1, same 15 | 3 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | 50% of 2 lines | 4 |
| #3037 | 20 (20) | 20/20 / 20/20 | output_diff 12, same 8 | 12 | no regression flagged | 100% of 5 lines | 2 |
| #3038 | 20 (20) | 20/20 / 20/20 | output_diff 18, same 2 | 18 | no regression flagged | 100% of 12 lines | 2 |
| #3039 | 18 (18) | 18/18 / 18/18 | output_diff 14, same 4 | 14 | no regression flagged | 87% of 15 lines | 2 |
| #3040 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged | 100% of 7 lines | 3 |
| #3042 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3043 | 19 (19) | 0/19 / 0/19 | invalid 19 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3045 | 20 (20) | 15/20 / 15/20 | invalid 5, output_diff 9, same 6 | 9 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3047 | 20 (20) | 20/20 / 20/20 | output_diff 18, same 2 | 18 | no regression flagged | 100% of 6 lines | 2 |
| #3048 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged | 100% of 2 lines | 2 |
| #3049 | 20 (20) | 20/20 / 20/20 | output_diff 11, same 9 | 11 | no regression flagged | 100% of 4 lines | 2 |
| #3050 | 20 (20) | 20/20 / 20/20 | output_diff 10, same 10 | 10 | no regression flagged | 100% of 3 lines | 2 |
| #3051 | 20 (20) | 20/20 / 20/20 | output_diff 8, same 12 | 8 | no regression flagged | 100% of 6 lines | 2 |
| #3052 | 20 (20) | 0/20 / 0/20 | compile_diff 1, invalid 19 | 1 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3056 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3057 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3058 | 20 (20) | 2/20 / 2/20 | invalid 18, same 2 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3059 | 19 (19) | 0/19 / 0/19 | invalid 19 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3060 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3061 | 12 (12) | 0/12 / 0/12 | invalid 12 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3063 | 20 (20) | 20/20 / 20/20 | output_diff 4, same 16 | 4 | no regression flagged | 100% of 1 lines | 4 |
| #3064 | 20 (20) | 6/20 / 6/20 | invalid 14, output_diff 5, same 1 | 5 | no regression flagged, INCONCLUSIVE: only 8% of changed lines reached | 8% of 24 lines | 4 |
| #3067 | 20 (20) | 20/20 / 20/20 | output_diff 13, same 7 | 13 | no regression flagged | 100% of 3 lines | 2 |
| #3073 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3074 | 20 (20) | 9/20 / 9/20 | compile_diff 9, invalid 2, same 9 | 9 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 4 lines | 4 |
| #3078 | 21 (21) | 0/21 / 0/21 | invalid 21 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3080 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3090 | 20 (20) | 0/20 / 0/20 | compile_diff 1, invalid 19 | 1 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3095 | 21 (21) | 0/21 / 0/21 | compile_diff 20, invalid 1 | 20 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3097 | 20 (20) | 4/20 / 4/20 | invalid 16, same 4 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |

## PR #2920: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | Teachers' Day and its adjusted date (September 29th, 2025) were explicitly added to the Taiwan calendar as holidays per the PR description and diff. |
| C2 output_diff | 1 | intended (high) | Teachers' Day (September 28th, 2026) was added as a holiday in the updated Taiwan calendar rules. |
| C3 output_diff | 1 | intended (high) | Taiwan Retrocession Day and its adjusted date (October 24th, 2025) were added as holidays in the Taiwan calendar. |
| C4 output_diff | 1 | intended (high) | Taiwan Retrocession Day and its adjusted date (October 26th, 2026) were added as holidays in the Taiwan calendar. |
| C5 output_diff | 1 | intended (high) | Constitution Day (December 25th, 2025) was added as a holiday to the Taiwan calendar. |
| C6 output_diff | 1 | intended (high) | December 24th, 2027 is set as an adjusted holiday matching the government calendar update. |
| C7 output_diff | 1 | intended (high) | October 11th, 2027 is correctly treated as an adjusted holiday following the weekend rule for Double Tenth National Day. |
| C8 output_diff | 1 | intended (high) | April 30th, 2027 is added as an adjusted holiday following the weekend rule for Labor Day. |
| C9 output_diff | 1 | intended (high) | March 1st, 2027 is added as an adjusted holiday following the weekend rule for Peace Memorial Day. |
| C10 output_diff | 1 | intended (high) | December 31st, 2027 is added as an adjusted holiday following the weekend rule for New Year's Day 2028. |

## PR #2932: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #2945: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 7 | intended (high) | The PR updates the Botswana calendar to treat January 2nd as a public holiday following the Public Holidays Act. |
| C2 output_diff | 1 | intended (high) | The PR removes October 3rd from being incorrectly treated as a holiday when Botswana Day falls on a Saturday. |
| C3 output_diff | 1 | intended (high) | The PR adds May 15th, 2026 as a one-off public holiday in honour of former President Festus Mogae. |
| C4 output_diff | 1 | intended (high) | The business days calculation correctly accounts for the new May 15th, 2026 holiday. |
| C5 output_diff | 1 | intended (high) | Date advancing shifts correctly due to the updated Botswana holiday schedule. |
| C6 output_diff | 1 | intended (high) | Holiday list correctly includes January 2nd as a holiday under the updated Botswana calendar rules. |
| C7 output_diff | 1 | intended (high) | Business day list correctly excludes May 15th, 2026 as it is now a recognized public holiday. |
| C8 output_diff | 1 | intended (high) | January 2nd is now correctly treated as a holiday across the tested years per the Public Holidays Act. |
| C9 output_diff | 1 | intended (high) | The PR adds the Tuesday following Presidents' Day (such as July 22, 2025) as a holiday according to the Act. |

## PR #2971: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #2986: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [old] | 10 | intended (high) | The PR adds an optional equity payment frequency parameter to EquityTotalReturnSwap constructors, which these test programs correctly invoke. |
| C2 compile_diff [old] | 1 | intended (high) | The PR updates EquityTotalReturnSwap constructors to support an additional equity payment frequency argument, allowing instantiation with standard day counters. |
| C3 compile_diff [old] | 1 | intended (high) | The PR introduces the equityPaymentFrequency member function and constructor parameter to EquityTotalReturnSwap, enabling this feature query and usage. |
| C4 compile_diff [old] | 1 | intended (high) | The PR explicitly extends EquityTotalReturnSwap constructors and adds the equityPaymentFrequency inspector as requested by the feature. |

## PR #2996: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 13 | unclear (high) | The test programs fail to compile on both versions due to invalid constructor arguments (passing a shared_ptr<Handle<...>> instead of a Handle<...>) for G2 and Euribor6M, making them invalid probes of the library. |

## PR #2997: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds a check to reject ParYieldCurve-settled swaptions in FdG2SwaptionEngine, throwing the exact error message observed. |
| C2 output_diff | 1 | intended (high) | The PR explicitly adds a check to reject ParYieldCurve-settled swaptions in FdHullWhiteSwaptionEngine, throwing the exact error message observed. |

## PR #2999: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3000: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3001: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 20 | unclear (high) | The test programs fail to compile on both old and new versions due to incorrect QuantLib constructor usage (missing required arguments in FlatForward and GeneralizedBlackScholesProcess), so they provide no information about library behavior. |

## PR #3004: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3005: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 20 | unclear (high) | The test programs fail to compile on both old and new versions due to incorrect constructor arguments for HestonProcess and FdHestonVanillaEngine, providing no information about the library changes. |

## PR #3011: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3012: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically sets out to correctly compute negative integer orders for the modified Bessel function of the first kind instead of returning zero due to poles in the gamma function. |
| C2 output_diff | 1 | intended (high) | This is another direct test of the PR's fix for negative integer orders (I_-2). |
| C3 output_diff | 1 | intended (high) | This is another direct test of the PR's fix for negative integer orders (I_-3). |
| C4 output_diff | 1 | intended (high) | This is another direct test of the PR's fix for negative integer orders (I_-4). |
| C5 output_diff | 1 | intended (high) | This is another direct test of the PR's fix for negative integer orders (I_-5). |
| C6 output_diff | 1 | intended (high) | The PR correctly implements the mathematical identity I_-n = I_n for integer orders. |
| C7 output_diff | 1 | intended (high) | This correctly computes I_-10(3.0) instead of returning zero, which is the exact goal of the PR. |
| C8 output_diff | 1 | intended (high) | This correctly computes I_-6(4.0) instead of returning zero. |
| C9 output_diff | 1 | intended (high) | This correctly computes I_-7(2.5) instead of returning zero. |
| C10 output_diff | 1 | intended (high) | This correctly computes I_-8(3.5) instead of returning zero. |
| C11 output_diff | 1 | intended (high) | This correctly computes I_-9(4.5) instead of returning zero. |
| C12 output_diff | 1 | intended (high) | This correctly computes I_-1(1e-4) instead of returning zero. |

## PR #3014: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | Halley now correctly handles NaN steps and fallback estimation by saving the previous estimate explicitly, allowing it to find the root instead of exceeding maximum evaluations. |
| C2 output_diff | 1 | intended (high) | Newton now correctly handles infinite or invalid steps during fallback rather than passing a NaN guess into NewtonSafe and throwing an out-of-bounds exception. |
| C3 output_diff | 1 | intended (high) | Newton now successfully computes the root for the tanh function with a large initial guess instead of failing with a NaN guess exception during fallback. |

## PR #3015: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 19 | unclear (high) | The test programs fail to compile on both versions due to invalid constructor calls for BlackScholesProcess and ForwardPerformanceVanillaEngine, meaning they do not test the library's public API correctly. |

## PR #3016: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically fixes CumulativeGammaDistribution and CumulativeChiSquareDistribution throwing 'too few iterations' for large parameters by replacing the custom iteration loop with boost::math::gamma_p. |
| C2 output_diff | 2 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |
| C3 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |
| C4 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |
| C5 output_diff | 1 | intended (high) | The PR fixes large-parameter cases that previously threw 'too few iterations', replacing them with correct values from boost::math::gamma_p. |
| C6 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |
| C7 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |
| C8 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |
| C9 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p changes numerical evaluation slightly for standard cases, which is expected. |

## PR #3017: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 3 | intended (high) | The PR specifically adds a guard to reject DateGeneration::Zero when endOfMonth is true, replacing the cryptic year out of range exception with a clear rule-incompatibility message as stated in the description and implemented in ql/time/schedule.cpp. |

## PR #3022: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 6 | intended (high) | The PR adds 2024-2025 NSE clearing holidays to the India calendar, including September 18, 2024 and November 20, 2024. |
| C2 output_diff | 3 | intended (high) | The PR adds August 27 and September 8, 2025 as holidays, decreasing the business day count for those months. |
| C3 output_diff | 2 | intended (high) | The PR adds September 18 and November 20, 2024 as holidays, which reduces the business day count for September and November 2024. |
| C4 output_diff | 1 | intended (high) | The PR adds April 1, 2025 as a holiday, reducing the business day count for April 2025. |
| C5 output_diff | 1 | intended (high) | The PR explicitly adds April 1, August 27, September 8, and October 21, 2025 as holidays in the India calendar. |
| C6 output_diff | 1 | intended (high) | November 20, 2024 is newly added as a holiday, so adjusting it with Following convention correctly moves it to the next business day. |
| C7 output_diff | 1 | intended (high) | Advancing from September 15, 2024 by 5 days encounters the newly added September 18 holiday, shifting the result date. |
| C8 output_diff | 1 | intended (high) | The PR adds four new holidays to the year 2025, increasing the total holiday count for that year from 15 to 19. |

## PR #3023: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [old] | 11 | intended (high) | The PR explicitly adds the ReturnType enum (Price, TotalReturn, ExcessReturn) to EquityIndex, allowing users to construct indexes with these return types. |
| C2 output_diff | 5 | intended (high) | The PR adds the returnType() method and ReturnType enum to EquityIndex, so probing for them correctly reports support and returns the expected enum values on the new version. |
| C3 output_diff | 4 | intended (high) | The PR introduces return types and updates forecasting behavior and checks, resulting in the new ability to detect the enum and subsequently throwing a null term structure error where none was checked before. |

## PR #3025: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 19 | unclear (high) | The test programs fail to compile on both old and new versions due to an invalid constructor call on FlatForward (missing a Date parameter). |

## PR #3026: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3028: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically adds support for non-zero rebates to the analytic double-barrier engine, so prices now include the calculated rebate value. |
| C2 output_diff | 1 | intended (high) | The PR correctly incorporates rebate values for both knock-out and knock-in barriers instead of ignoring them. |
| C3 output_diff | 1 | intended (high) | Series-based analytic double-barrier calculations now correctly account for the specified non-zero rebate. |
| C4 output_diff | 1 | intended (high) | Option prices with different strikes now properly include the analytic rebate value computed by the updated engine. |
| C5 output_diff | 1 | intended (high) | Put options with non-zero rebates are now priced including the rebate value rather than ignoring it. |
| C6 output_diff | 1 | intended (high) | Large rebates are now correctly priced and added to the option NPV instead of being silently ignored. |
| C7 output_diff | 1 | intended (high) | Different spot prices correctly reflect the added rebate value in the analytic double-barrier engine. |
| C8 output_diff | 1 | intended (high) | Volatility variations now properly factor in the analytic rebate calculations. |
| C9 output_diff | 1 | intended (high) | Barrier widths correctly account for the rebate value in the updated engine. |
| C10 output_diff | 1 | intended (high) | Different maturities now include the correct rebate valuation component. |
| C11 output_diff | 1 | intended (high) | Interest rate changes are correctly reflected alongside the newly added analytic rebate. |
| C12 output_diff | 1 | intended (high) | Dividend yields are properly handled with the inclusion of the rebate value. |

## PR #3029: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3030: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [old] | 15 | intended (high) | The PR adds the NewZealand::NZFMA market enum value, making programs using QuantLib::NewZealand::NZFMA compile successfully on the new version. |
| C2 output_diff | 4 | intended (high) | The PR introduces the NZFMA market option to NewZealand calendar, so SFINAE probes checking for NewZealand::NZFMA correctly report support as true after the change. |
| C3 compile_diff [both] | 1 | unclear (high) | The test program contains a syntax error ('2f' numeric literal operator) in its own code on both versions, making it invalid for testing library behavior. |

## PR #3031: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR explicitly states that explicit stub dates like nextToLastDate should not be moved to the end of the month, preserving November 15th instead of changing it to November 30th. |
| C2 output_diff | 2 | intended (high) | The PR intends to prevent explicit stub dates (such as firstDate) from being forced to the end of the month when endOfMonth is enabled, correctly keeping March 15th instead of March 31st. |
| C3 output_diff | 1 | intended (high) | As a direct consequence of preserving explicit stub dates, the schedule now contains Date(15, November, 2027), making the find check return true. |

## PR #3032: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds ECB maintenance-period dates for 2025 to 2028, allowing ECB date functions to successfully compute dates in 2025. |
| C2 output_diff | 1 | intended (high) | The PR adds ECB dates for 2026, so queries like nextDate for late 2026 now succeed instead of throwing an exception. |
| C3 output_diff | 1 | intended (high) | The PR adds ECB dates for 2027, including the non-Wednesday date in May 2027 mentioned in the description. |
| C4 output_diff | 1 | intended (high) | The PR adds ECB dates for 2028, making queries for late 2028 resolve correctly. |
| C5 output_diff | 1 | intended (high) | The PR adds the 2025 ECB dates, including the Tuesday December 23rd date, so isECBdate correctly returns true. |
| C6 output_diff | 1 | intended (high) | The PR adds the 2027 ECB dates, including May 6th, so isECBdate correctly recognizes it. |
| C7 output_diff | 1 | intended (high) | The PR adds 2026 ECB dates, permitting ECB code lookup for 2026 dates. |
| C8 output_diff | 1 | intended (high) | The PR adds 2027 ECB dates, permitting ECB code lookup for 2027 dates. |
| C9 output_diff | 1 | intended (high) | The PR adds 2025 ECB dates, enabling successful nextDate resolution at the beginning of 2025. |
| C10 output_diff | 1 | intended (high) | The PR adds 2028 ECB dates, enabling successful nextDate resolution near the end of 2028. |
| C11 output_diff | 1 | intended (high) | Since dates for 2025-2028 were added, the out-of-bounds exception message correctly updates to reflect the new limit of December 13th, 2028. |

## PR #3033: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR updates historical rules for the Golden Week holidays, specifically ensuring May 4th was not treated as a national holiday before 1986, changing May 4, 1984 from a holiday to a business day. |
| C2 output_diff | 1 | intended (high) | Because May 4, 1986 is no longer considered a holiday under the updated historical rules, the count of business days in May 1986 increases by 1. |
| C3 output_diff | 1 | intended (high) | Since May 4, 1986 is changed from a holiday to a business day, adjusting it with the Following convention correctly yields May 6, 1986 (since May 5th is Children's Day) instead of bypassing an extra holiday. |

## PR #3034: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically adds September 12, 2001, as a holiday for the US Government Bond calendar, making it return false instead of true for isBusinessDay. |
| C2 output_diff | 1 | intended (high) | Advancing a date by business days on the US Government Bond calendar now correctly skips September 12, 2001, as a newly added holiday. |
| C3 output_diff | 1 | intended (high) | The number of business days between September 10 and September 14, 2001, decreases by 1 because September 12 is now treated as a holiday. |

## PR #3035: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds Christmas Eve (December 24th) as a holiday for Poland starting from year 2025. |
| C2 output_diff | 1 | intended (high) | The PR adds Christmas Eve as a holiday for Poland for all years from 2025 onwards, including 2026. |
| C3 output_diff | 1 | intended (high) | Business day counts correctly reflect the addition of December 24, 2025 as a holiday. |
| C4 output_diff | 1 | intended (high) | Date adjustment properly accounts for the new Christmas Eve holiday in Poland starting in 2025. |
| C5 output_diff | 1 | intended (high) | Calendar date advancing correctly skips the new December 24, 2025 holiday. |
| C6 output_diff | 1 | intended (high) | December 24, 2030 is correctly identified as a holiday per the new rule for years >= 2025. |
| C7 output_diff | 1 | intended (high) | Holiday list generation for December 2025 now correctly includes December 24th. |
| C8 output_diff | 1 | intended (high) | Holiday list comparison between 2024 and 2025 correctly shows the new holiday only starting in 2025. |
| C9 output_diff | 1 | intended (high) | Schedules generated over the Christmas period in 2025 correctly omit December 24th as a business day. |
| C10 output_diff | 1 | intended (high) | Poland calendar holiday check correctly identifies December 24, 2025 as a holiday. |

## PR #3036: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 2 | unclear (high) | The test program fails to compile on both versions due to instantiating an abstract class (OvernightIndexedCouponPricer), so it provides no valid comparison. |
| C2 output_diff | 1 | intended (high) | The PR explicitly fixes the copy-paste error in the exception message for effectiveIndexFixing() to report the correct function name instead of effectiveSpread(). |

## PR #3037: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 4 | intended (high) | The PR specifically adds Constitution Day (July 17th) and local election day (June 3rd, 2026) as public holidays for South Korea starting in 2026. |
| C2 output_diff | 1 | intended (high) | The PR adds June 3rd, 2026 as a holiday for the KRX market (local election day). |
| C3 output_diff | 1 | intended (high) | Since June 3rd, 2026 becomes a holiday/non-business day, adjusting it using Following correctly shifts the date to June 4th. |
| C4 output_diff | 1 | intended (high) | Since July 17th, 2026 becomes a holiday, adjusting it using Preceding correctly shifts the date to July 16th. |
| C5 output_diff | 1 | intended (high) | The number of business days in July 2026 decreases by 1 because July 17th is now correctly recognized as Constitution Day. |
| C6 output_diff | 1 | intended (high) | The number of business days in June 2026 decreases by 1 because June 3rd, 2026 is now recognized as a local election holiday. |
| C7 output_diff | 1 | intended (high) | Advancing from June 1st, 2026 by 3 days skips the newly added June 3rd holiday, resulting in June 5th instead of June 4th. |
| C8 output_diff | 1 | intended (high) | July 17th, 2026 is now correctly listed as a holiday according to the PR's addition of Constitution Day. |
| C9 output_diff | 1 | intended (high) | May 3rd, 2027 is now correctly included as a substitute holiday for Labour Day (May 1st, 2027 falling on a Saturday) as introduced by the PR. |

## PR #3038: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 10 | intended (high) | The PR description explicitly states that two 2025 additional special holidays (June 2nd and August 11th) were added to the Thailand calendar. |
| C2 output_diff | 2 | intended (high) | The PR title and description state that Buddhist and special holidays for 2026 and 2027 are added to the Thailand calendar, turning these previously business days into holidays. |
| C3 output_diff | 2 | intended (high) | March 3rd, 2026 became a holiday (Makha Bucha Day), causing adjustment and date advance operations to correctly shift to the next business day. |
| C4 output_diff | 2 | intended (high) | May 20th, 2027 became a holiday (Wisakha Bucha Day), causing adjustment and date advance operations to correctly shift to the next business day. |
| C5 output_diff | 1 | intended (high) | January 2nd, 2026 was added as an additional special holiday, reducing the total count of business days in January 2026 by one. |
| C6 output_diff | 1 | intended (high) | February 22nd, 2027 was added as a substitution for Makha Bucha Day, reducing the total count of business days in February 2027 by one. |

## PR #3039: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly states adding Hong Kong holidays for 2027, including February 8th and 9th for Lunar New Year. |
| C2 output_diff | 1 | intended (high) | The PR description explicitly states adding April 5th, 2027 as a Hong Kong holiday. |
| C3 output_diff | 1 | intended (high) | The PR description explicitly states adding May 13th, 2027 as a Hong Kong holiday. |
| C4 output_diff | 1 | intended (high) | The PR description explicitly states adding June 9th, 2027 as a Hong Kong holiday. |
| C5 output_diff | 1 | intended (high) | The PR description explicitly states adding September 16th, 2027 as a Hong Kong holiday. |
| C6 output_diff | 1 | intended (high) | The PR description explicitly states adding October 8th, 2027 as a Hong Kong holiday. |
| C7 output_diff | 1 | intended (high) | The PR introduces a rule for December 27th when Christmas falls on a weekend, adding it for 2004, 2005, 2010, 2021, 2022, and 2027 as stated in the description. |
| C8 output_diff | 1 | intended (high) | The PR description notes fixing earlier dates, correcting Buddha's birthday for 2012 (removing May 10th) and adding October 2nd, 2012. |
| C9 output_diff | 1 | intended (high) | The PR description lists fixing 2019 by adding May 13th as the day following the Buddha's birthday. |
| C10 output_diff | 1 | intended (high) | The PR description lists fixing 2021 by adding April 6th as the day following Easter Monday. |
| C11 output_diff | 1 | intended (high) | The reduced business days count in February 2027 is a direct consequence of adding new 2027 holidays. |
| C12 output_diff | 1 | intended (high) | Treating December 27th, 2027 as a holiday causes Following-convention adjustment to correctly shift to December 28th. |

## PR #3040: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly states that CNY and CNH share the numeric code 156 causing collisions, which is fixed by using currency codes as keys instead. |
| C2 output_diff | 1 | intended (high) | The PR fixes the issue where cryptocurrencies with numeric codes >= 10000 were never recognized by hashes(), allowing derived rates starting from them. |
| C3 output_diff | 1 | intended (high) | This is another case of supporting cryptocurrencies (BTC/ETH) correctly in lookup/hashes through their string currency codes instead of numeric code calculations. |
| C4 output_diff | 1 | intended (high) | Fixes lookups involving CNY and CNH so that they do not incorrectly share the same rate list due to colliding numeric codes. |

## PR #3042: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3043: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3045: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR fixes nu=0 removable singularities in sabrFlochKennedyVolatility by evaluating the analytic limit, turning NaN into valid volatility. |
| C2 output_diff | 1 | intended (high) | The PR handles beta=1 and nu=0 removable limits analytically, avoiding NaNs as requested in issue #3018. |
| C3 output_diff | 1 | intended (high) | The PR uses expm1 and log1p rationalization to improve precision and avoid cancellation errors near parameter limits. |
| C4 output_diff | 1 | intended (high) | The PR improves numerical stability and precision for beta approaching 1 using expm1 and logMoneyness. |
| C5 output_diff | 1 | intended (high) | The PR supports beta=1 lognormal SABR without producing NaN. |
| C6 output_diff | 1 | intended (high) | The PR evaluates the analytic limit for nu=0 instead of yielding NaN. |
| C7 output_diff | 1 | intended (high) | The PR correctly handles nu=0 parameter limit without cancellation or NaN. |
| C8 output_diff | 1 | intended (high) | The PR allows nu=0 boundary values in sabrFlochKennedyVolatility to compute successfully. |
| C9 output_diff | 1 | intended (high) | The PR handles simultaneous boundary limits (beta=0, nu=0) by computing the analytic limits rather than returning NaN. |

## PR #3047: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly adds Spring Festival holidays for February 2027 in the SSE calendar. |
| C2 output_diff | 1 | intended (high) | The PR description explicitly adds Ching Ming Festival on April 5th, 2027 for the SSE calendar. |
| C3 output_diff | 1 | intended (high) | The PR description explicitly adds Labour Day holidays for May 3rd to 5th, 2027 in the SSE calendar. |
| C4 output_diff | 1 | intended (high) | The PR description explicitly adds Dragon Boat festival on June 9th, 2027 for the SSE calendar. |
| C5 output_diff | 1 | intended (high) | The PR description explicitly adds Mid-Autumn Festival on September 15th, 2027 for the SSE calendar. |
| C6 output_diff | 1 | intended (high) | The PR description explicitly adds National Day holidays for October 2027 in the SSE calendar. |
| C7 output_diff | 1 | intended (high) | The PR description explicitly adds IB working weekends for 2027. |
| C8 output_diff | 1 | intended (high) | The change in Q1 business day count is a direct consequence of adding the 2027 Spring Festival holidays. |
| C9 output_diff | 1 | intended (high) | The change in Q2 business day count is a direct consequence of adding the 2027 Ching Ming, Labour Day, and Dragon Boat holidays. |
| C10 output_diff | 1 | intended (high) | The change in Q3 business day count is a direct consequence of adding the 2027 Mid-Autumn Festival holiday. |
| C11 output_diff | 1 | intended (high) | The change in Q4 business day count is a direct consequence of adding the 2027 National Day holidays. |
| C12 output_diff | 1 | intended (high) | The IB working weekends correctly make specific weekend dates business days for the IB market while remaining non-business days for the SSE market, as intended by the PR. |

## PR #3048: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description states that Malta::MseImpl::isWeekend previously treated Fridays as weekends by mistake, which is corrected by removing the custom isWeekend override. |
| C2 output_diff | 1 | intended (high) | The PR fixes the malta calendar weekend definition so that Sundays are correctly treated as weekends and non-business days, replacing the previous erroneous behavior where Sundays were business days. |
| C3 output_diff | 1 | intended (high) | The PR adds June 7th (Sette Giugno) as a holiday to the Malta calendar, making it correctly recognized as a non-business day. |
| C4 output_diff | 1 | intended (high) | January 2nd is added as an exchange holiday by the PR, which shifts the business day adjustment for January 2nd, 2026 (a Saturday) under the Following convention. |

## PR #3049: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically adds April 27th (Day of Uprising Against Occupation) as a public holiday in the Slovenia calendar. |
| C2 output_diff | 1 | intended (high) | The PR explicitly adds August 14th, 2023 as a one-off holiday after the floods in the Slovenia calendar. |
| C3 output_diff | 1 | intended (high) | Correctly reflects fewer business days in April 2026 due to the newly added holiday on April 27th. |
| C4 output_diff | 1 | intended (high) | Reflects the increased holiday count in 2026 caused by the addition of the Day of Uprising Against Occupation. |
| C5 output_diff | 1 | intended (high) | The PR adds Prešeren Day (Feb 8), Uprising Day (Apr 27), and Remembrance Day (Nov 1) as holidays for all applicable years including 2021. |
| C6 output_diff | 1 | intended (high) | The PR adds Prešeren Day, Uprising Day, and Remembrance Day as holidays for 2022. |
| C7 output_diff | 1 | intended (high) | The PR adds Prešeren Day (Feb 8) and Remembrance Day (Nov 1) which were previously missing for 2024. |
| C8 output_diff | 1 | intended (high) | The PR adds the missing public holidays for 2027 based on the updated calendar rules. |
| C9 output_diff | 1 | intended (high) | Business day adjustment for April 27, 2026 shifts correctly to April 28 because April 27 is now correctly treated as a holiday. |
| C10 output_diff | 1 | intended (high) | Date advancing from April 24, 2026 accounts for April 27 now being a holiday. |
| C11 output_diff | 1 | intended (high) | The PR adds all four missing holidays for the year 2023, including the one-off August 14 flood holiday. |

## PR #3050: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 3 | intended (high) | The PR description and diff explicitly add All Saints' Day (November 1st) as a holiday/non-trading day for the Croatia calendar. |
| C2 output_diff | 1 | intended (high) | Adding All Saints' Day as a holiday correctly reduces the number of business days between late October and early November. |
| C3 output_diff | 1 | intended (high) | Adjusting a date that falls on All Saints' Day using Following correctly shifts it past November 1st due to the new holiday. |
| C4 output_diff | 1 | intended (high) | The PR explicitly adds the parliamentary election day on April 17th, 2024 as a holiday, shifting Following adjustments accordingly. |
| C5 output_diff | 1 | intended (high) | Advancing a date across November 1st correctly takes the new holiday into account. |
| C6 output_diff | 1 | intended (high) | Advancing a date across April 17th, 2024 correctly skips the newly added election day holiday. |
| C7 output_diff | 1 | intended (high) | The holiday list for November 2024 now correctly includes November 1st (All Saints' Day) alongside November 18th. |
| C8 output_diff | 1 | intended (high) | The holiday list for April 2024 now correctly includes April 17th (parliamentary election) as added by the PR. |

## PR #3051: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR changes the Serbia calendar to derive from OrthodoxImpl instead of WesternImpl to correctly reflect Orthodox Easter holidays. |
| C2 output_diff | 1 | intended (high) | The PR adds the second day of Labour Day (May 2nd) as an official holiday according to the description and diff. |
| C3 output_diff | 1 | intended (high) | The PR implements rules for Statehood Day falling on a Sunday, observing the first following working day. |
| C4 output_diff | 1 | intended (high) | The PR correctly shifts holidays when May 2nd coincides with Easter Sunday. |
| C5 output_diff | 1 | intended (high) | The PR adds rules for New Year falling on Sunday, making the following working day a holiday. |
| C6 output_diff | 1 | intended (high) | The adjustment for May 1st correctly accounts for the newly added Labour Day holidays. |
| C7 output_diff | 1 | intended (high) | The PR fixes the Good Friday and Easter calculation by switching to OrthodoxImpl. |
| C8 output_diff | 1 | intended (high) | May 2nd, 2025 is now correctly recognized as a Labour Day holiday. |

## PR #3052: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 1 | unclear (high) | The generated test program fails to compile on both versions due to invalid constructor arguments and missing types/headers, so it provides no valid evidence regarding the library behavior. |

## PR #3056: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3057: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3058: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3059: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3060: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3061: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3063: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description states that negative knot times are now rejected, and the diff adds a check for knotTimes_.front() >= 0.0. |
| C2 output_diff | 1 | intended (high) | Slightly negative knot times are correctly caught by the new validation check added in this PR. |
| C3 output_diff | 1 | intended (high) | Unsorted knots including a negative one are sorted to the front and correctly rejected by the new negative knot time check. |
| C4 output_diff | 1 | intended (high) | Multiple negative knots are sorted and the smallest (front) one triggers the new expected exception. |

## PR #3064: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 5 | intended (high) | The PR explicitly adds a const `TimeSeries::lower_bound()` accessor for containers that support ordered lookup as stated in the implementation details. |

## PR #3067: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically fixes overflow issues in StudentDistribution for large degrees of freedom, changing NaN/overflow results to correct values. |
| C2 output_diff | 1 | intended (high) | The PR explicitly discusses fixing zero/NaN results at and around n = 342 and n = 343 due to gamma and denominator overflows. |
| C3 output_diff | 1 | intended (high) | The PR description explicitly targets fixing NaN results for large degrees of freedom such as n = 343. |
| C4 output_diff | 1 | intended (high) | The PR fixes overflows at large degrees of freedom (like n = 1000), avoiding NaN outputs. |
| C5 output_diff | 1 | intended (high) | The PR changes the computation to log-space to prevent overflow/NaN for large degrees of freedom. |
| C6 output_diff | 1 | intended (high) | The PR replaces direct gamma and power calculations with log-space evaluations, successfully avoiding NaN for large degrees of freedom. |
| C7 output_diff | 1 | intended (high) | The PR resolves NaN outputs caused by numerical overflows in StudentDistribution at larger degrees of freedom. |
| C8 output_diff | 1 | intended (high) | The PR resolves NaN outputs caused by numerical overflows in StudentDistribution at larger degrees of freedom. |
| C9 output_diff | 1 | intended (high) | The PR resolves NaN outputs caused by numerical overflows in StudentDistribution at larger degrees of freedom. |
| C10 output_diff | 1 | intended (high) | The PR resolves NaN outputs caused by numerical overflows in StudentDistribution at larger degrees of freedom. |
| C11 output_diff | 1 | intended (high) | The PR resolves NaN outputs caused by numerical overflows in StudentDistribution at larger degrees of freedom. |
| C12 output_diff | 1 | intended (high) | The PR fixes student distribution evaluation for large degrees of freedom that previously resulted in NaN. |

## PR #3073: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3074: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 9 | unclear (high) | The test programs fail to compile on both old and new versions due to an invalid constructor call (USCPI doesn't take a boolean argument), so they provide no information about the library changes. |

## PR #3078: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3080: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3090: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 1 | unclear (high) | The test program fails to compile on both versions due to an incorrect SwapIndex constructor call, so it does not test the library behavior changes. |

## PR #3095: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 20 | unclear (high) | The test programs fail to compile on both versions due to invalid constructor arguments for InterpolatedZeroInflationCurve, meaning they do not test the library behavior properly. |

## PR #3097: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
