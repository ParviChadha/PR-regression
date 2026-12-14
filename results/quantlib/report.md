# Report: quantlib

60 PR(s) checked, 1383 programs generated, 1383 in use (609 repaired by fix.py; 388 invented library #includes corrected before compiling). Numbers come only from the files on disk; see the module docstring of pipeline/report.py for each definition.

## Summary

| Measure | Value |
|---|---|
| PRs checked | 60 |
| Compile success, as generated (new / both versions) | 54.2% / 49.8% |
| Compile success, after fix.py (new / both versions) | 65.4% / 63.0% |
| Deterministic on both versions | 871 of 871 compiled-on-both programs (100.0%) |
| PRs with at least one behavioral difference | 53 of 60 (88.3%) |
| Differences by verdict (clusters / programs) | intended 253 / 326, unintended 3 / 3, unclear 22 / 246 |
| Regression candidates | 1 of 60 classified: #3033 |
| Changed-line coverage measured | 60 of 60 PRs; at least 80% reached for 36 |
| Clean results that are INCONCLUSIVE (coverage missing or low) | 7: #2971, #3001, #3042, #3059, #3061, #3090, #3095 |
| Changed-line coverage before / after the loop (mean over 36 PRs) | 82.0% / 83.7% |
| LLM calls (estimated) | 227 total, 3.8 per PR |
| Wall time of the run.py stage | 663.1 s |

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
| #2920 | 25 (25) | 25/25 / 25/25 | output_diff 10, same 15 | 10 | no regression flagged | 100% of 18 lines | 3 |
| #2932 | 20 (20) | 18/20 / 18/20 | invalid 2, output_diff 6, same 12 | 6 | no regression flagged | 100% of 1 lines | 4 |
| #2945 | 19 (19) | 19/19 / 19/19 | output_diff 12, same 7 | 12 | no regression flagged | 100% of 5 lines | 2 |
| #2971 | 26 (26) | 4/26 / 4/26 | compile_diff 12, invalid 10, same 4 | 12 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 6 lines | 5 |
| #2986 | 25 (25) | 5/25 / 0/25 | compile_diff 25 | 25 | no regression flagged | 95% of 38 lines | 5 |
| #2996 | 25 (25) | 0/25 / 0/25 | compile_diff 20, invalid 5 | 20 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #2997 | 24 (24) | 0/24 / 0/24 | compile_diff 5, invalid 19 | 5 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #2999 | 20 (20) | 0/20 / 0/20 | invalid 20 | 0 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3000 | 6 (6) | 0/6 / 0/6 | compile_diff 6 | 6 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3001 | 24 (24) | 18/24 / 18/24 | compile_diff 5, invalid 1, output_diff 1, same 17 | 6 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 3 lines | 5 |
| #3004 | 25 (25) | 1/25 / 1/25 | compile_diff 24, same 1 | 24 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3005 | 25 (25) | 0/25 / 0/25 | compile_diff 24, invalid 1 | 24 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3011 | 25 (25) | 0/25 / 0/25 | invalid 25 | 0 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3012 | 20 (20) | 20/20 / 20/20 | output_diff 11, same 9 | 11 | no regression flagged | 100% of 2 lines | 2 |
| #3014 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged | 100% of 6 lines | 2 |
| #3015 | 25 (25) | 23/25 / 23/25 | compile_diff 1, invalid 1, same 23 | 1 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3016 | 25 (25) | 25/25 / 25/25 | output_diff 13, same 12 | 13 | no regression flagged | 100% of 1 lines | 5 |
| #3017 | 25 (25) | 25/25 / 25/25 | output_diff 4, same 21 | 4 | no regression flagged | 100% of 1 lines | 3 |
| #3022 | 20 (20) | 20/20 / 20/20 | output_diff 7, same 13 | 7 | no regression flagged | 100% of 7 lines | 2 |
| #3023 | 25 (25) | 5/25 / 5/25 | compile_diff 18, invalid 2, output_diff 5 | 23 | no regression flagged | 90% of 19 lines | 5 |
| #3025 | 24 (24) | 0/24 / 0/24 | compile_diff 24 | 24 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3026 | 25 (25) | 0/25 / 0/25 | compile_diff 15, invalid 10 | 15 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3028 | 24 (24) | 4/24 / 4/24 | compile_diff 17, invalid 3, output_diff 4 | 21 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3029 | 25 (25) | 25/25 / 25/25 | output_diff 10, same 15 | 10 | no regression flagged | 100% of 11 lines | 5 |
| #3030 | 25 (25) | 25/25 / 4/25 | compile_diff 21, output_diff 4 | 25 | no regression flagged | 100% of 26 lines | 5 |
| #3031 | 25 (25) | 25/25 / 25/25 | output_diff 2, same 23 | 2 | no regression flagged | 100% of 3 lines | 3 |
| #3032 | 25 (25) | 25/25 / 25/25 | output_diff 20, same 5 | 20 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3033 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | REGRESSION CANDIDATE | 100% of 4 lines | 2 |
| #3034 | 20 (20) | 20/20 / 20/20 | output_diff 8, same 12 | 8 | no regression flagged | 100% of 1 lines | 2 |
| #3035 | 20 (20) | 20/20 / 20/20 | output_diff 10, same 10 | 10 | no regression flagged | 100% of 1 lines | 2 |
| #3036 | 25 (25) | 21/25 / 21/25 | invalid 4, output_diff 4, same 17 | 4 | no regression flagged | 100% of 2 lines | 5 |
| #3037 | 20 (20) | 20/20 / 20/20 | output_diff 14, same 6 | 14 | no regression flagged | 100% of 5 lines | 2 |
| #3038 | 20 (20) | 20/20 / 20/20 | output_diff 17, same 3 | 17 | no regression flagged | 100% of 12 lines | 3 |
| #3039 | 25 (25) | 25/25 / 25/25 | output_diff 19, same 6 | 19 | no regression flagged | 93% of 15 lines | 3 |
| #3040 | 25 (25) | 23/25 / 23/25 | invalid 2, output_diff 1, same 22 | 1 | no regression flagged | 100% of 7 lines | 5 |
| #3042 | 25 (25) | 25/25 / 25/25 | same 25 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 10 lines | 3 |
| #3043 | 25 (25) | 0/25 / 0/25 | invalid 25 | 0 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3045 | 25 (25) | 25/25 / 25/25 | output_diff 6, same 19 | 6 | no regression flagged | 100% of 9 lines | 3 |
| #3047 | 25 (25) | 25/25 / 25/25 | output_diff 19, same 6 | 19 | no regression flagged | 100% of 6 lines | 3 |
| #3048 | 20 (20) | 20/20 / 20/20 | output_diff 7, same 13 | 7 | no regression flagged | 100% of 2 lines | 2 |
| #3049 | 20 (20) | 20/20 / 20/20 | output_diff 7, same 13 | 7 | no regression flagged | 100% of 4 lines | 4 |
| #3050 | 20 (20) | 20/20 / 20/20 | output_diff 11, same 9 | 11 | no regression flagged | 100% of 3 lines | 2 |
| #3051 | 25 (25) | 25/25 / 25/25 | output_diff 12, same 13 | 12 | no regression flagged | 100% of 6 lines | 3 |
| #3052 | 25 (25) | 0/25 / 0/25 | compile_diff 6, invalid 19 | 6 | no regression flagged (no measurable changed lines) | n/a | 3 |
| #3056 | 20 (20) | 20/20 / 20/20 | output_diff 19, same 1 | 19 | no regression flagged | 100% of 3 lines | 3 |
| #3057 | 20 (20) | 20/20 / 20/20 | output_diff 1, same 19 | 1 | no regression flagged | 100% of 1 lines | 3 |
| #3058 | 20 (20) | 20/20 / 20/20 | output_diff 5, same 15 | 5 | no regression flagged | 100% of 3 lines | 3 |
| #3059 | 25 (25) | 23/25 / 23/25 | invalid 2, same 23 | 0 | no regression flagged, INCONCLUSIVE: only 50% of changed lines reached | 50% of 4 lines | 4 |
| #3060 | 25 (25) | 25/25 / 25/25 | output_diff 6, same 19 | 6 | no regression flagged | 100% of 2 lines | 5 |
| #3061 | 25 (25) | 1/25 / 1/25 | invalid 24, same 1 | 0 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 3 lines | 4 |
| #3063 | 25 (25) | 24/25 / 24/25 | invalid 1, output_diff 7, same 17 | 7 | no regression flagged | 100% of 1 lines | 5 |
| #3064 | 25 (25) | 24/25 / 23/25 | compile_diff 1, invalid 1, output_diff 9, same 14 | 10 | no regression flagged | 100% of 24 lines | 5 |
| #3067 | 25 (25) | 25/25 / 25/25 | output_diff 11, same 14 | 11 | no regression flagged | 100% of 3 lines | 4 |
| #3073 | 25 (25) | 0/25 / 0/25 | compile_diff 25 | 25 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3074 | 26 (26) | 0/26 / 0/26 | compile_diff 18, invalid 8 | 18 | no regression flagged (no measurable changed lines) | n/a | 5 |
| #3078 | 21 (21) | 0/21 / 0/21 | invalid 21 | 0 | no regression flagged (no measurable changed lines) | n/a | 4 |
| #3080 | 20 (20) | 20/20 / 20/20 | output_diff 1, same 19 | 1 | no regression flagged | 100% of 2 lines | 2 |
| #3090 | 25 (25) | 14/25 / 8/25 | compile_diff 7, invalid 10, output_diff 7, same 1 | 14 | no regression flagged, INCONCLUSIVE: only 71% of changed lines reached | 71% of 7 lines | 5 |
| #3095 | 24 (24) | 2/24 / 2/24 | compile_diff 5, invalid 17, same 2 | 5 | no regression flagged, INCONCLUSIVE: only 0% of changed lines reached | 0% of 1 lines | 5 |
| #3097 | 25 (25) | 25/25 / 25/25 | output_diff 8, same 17 | 8 | no regression flagged | 100% of 7 lines | 3 |

## PR #2920: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | Teachers' Day on September 28, 2025 falls on a Sunday, so it correctly moves to Monday September 29, 2025 according to the PR description and diff. |
| C2 output_diff | 1 | intended (high) | Taiwan Retrocession Day on October 25, 2026 falls on a Sunday, so it correctly moves to Monday October 26, 2026 according to the PR rules. |
| C3 output_diff | 1 | intended (high) | Constitution Day on December 25, 2025 is added as a new holiday in the Taiwan calendar as described in the PR. |
| C4 output_diff | 1 | intended (high) | Taiwan Retrocession Day on October 25, 2025 falls on a Saturday, so it correctly moves to Friday October 24, 2025 according to the PR changes. |
| C5 output_diff | 1 | intended (high) | Teachers' Day on September 28, 2026 is added as a new holiday in the Taiwan calendar. |
| C6 output_diff | 1 | intended (high) | Constitution Day on December 25, 2026 is added as a new holiday in the Taiwan calendar. |
| C7 output_diff | 1 | intended (high) | Peace Memorial Day in 2027 falls on a Sunday (February 28), so it is adjusted to Monday March 1, 2027 as implemented by the new general rule. |
| C8 output_diff | 1 | intended (high) | Labor Day in 2027 falls on a Saturday (May 1), so it is adjusted to Friday April 30, 2027 following the updated calendar rules. |
| C9 output_diff | 1 | intended (high) | Double Tenth National Day in 2027 falls on a Sunday (October 10), so it is adjusted to Monday October 11, 2027 according to the PR rules. |
| C10 output_diff | 1 | intended (high) | New Year's Day in 2028 falls on a Saturday, causing New Year's Eve 2027 (December 31) to become an adjusted holiday following the PR rules. |

## PR #2932: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR changes maxDate() from an approximate upper bound based on ceiled interpolation time to returning dates_.back(), which is demonstrated by the test output matching dates_.back(). |
| C2 output_diff | 1 | intended (high) | The PR replaces the approximate ceil-based year conversion in maxDate() with the exact last pillar date, correcting the overestimation seen on the old version. |
| C3 output_diff | 1 | intended (high) | The PR ensures maxDate() returns the exact last pillar date (dates_.back()) instead of an approximate year ceiling, fixing discrepancy with expected dates. |
| C4 output_diff | 1 | intended (high) | The PR fixes maxDate() to return the exact last date from dates_.back() instead of an approximation, as explicitly stated in the pull request description. |
| C5 output_diff | 1 | intended (high) | The PR fixes maxDate() to return the exact last pillar date rather than an approximate upper bound, aligning the returned date with the actual curve end. |
| C6 output_diff | 1 | intended (high) | The PR replaces the approximate maxDate calculation with dates_.back(), ensuring the exact last date is returned for cubic-interpolated curves as well. |

## PR #2945: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 7 | intended (high) | The PR description and diff explicitly state that January 2nd should be observed as a public holiday regardless of weekday, adding `|| d == 2` under January. |
| C2 output_diff | 1 | intended (high) | The description states that October 3rd, 2017 was incorrectly considered a holiday under the previous implementation and removes that rule. |
| C3 output_diff | 1 | intended (high) | January 2nd, 2026 is now correctly recognized as a holiday, so applying `Following` convention adjusts it to January 5th instead of keeping it unchanged. |
| C4 output_diff | 1 | intended (high) | January 2nd, 2026 is now recognized as a holiday, so applying `Preceding` convention correctly backs up to December 31st, 2025. |
| C5 output_diff | 1 | intended (high) | The change makes January 2nd, 2026 a holiday, reducing the count of business days between December 31, 2025 and January 5, 2026. |
| C6 output_diff | 1 | intended (high) | Advancing 5 business days from December 30, 2025 now skips the newly added January 2nd holiday, resulting in January 8, 2026. |

## PR #2971: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 12 | unclear (high) | The test programs fail to compile on both versions due to a constructor mismatch in the library's Callability class that is unrelated to the PR's changes. |

## PR #2986: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 17 | unclear (high) | The test programs fail to compile on both old and new versions due to an unrelated API mismatch in EquityIndex construction. |
| C2 compile_diff [old] | 4 | intended (high) | The PR intentionally adds support for the optional equity-coupon frequency parameter in EquityTotalReturnSwap constructors, which these test programs successfully detect and use. |
| C3 compile_diff [both] | 1 | unclear (high) | The program fails to compile on both versions due to a combination of missing features on the old version and an unrelated EquityIndex constructor error on both versions. |
| C4 compile_diff [both] | 1 | unclear (high) | The test program fails to compile on both versions due to an unrelated API mismatch in EquityIndex construction. |
| C5 compile_diff [both] | 1 | unclear (high) | The test program fails to compile on both versions due to an unrelated API mismatch in EquityIndex construction. |
| C6 compile_diff [old] | 1 | intended (high) | The PR intentionally adds support for the optional equity-coupon frequency parameter in overnight-funded EquityTotalReturnSwap constructors, which this program successfully detects and uses on the new version. |

## PR #2996: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 20 | unclear (high) | The test programs fail to compile on both old and new versions due to invalid constructor calls for QuantLib classes (such as G2 and VanillaSwap), providing no basis to evaluate the runtime behavior change. |

## PR #2997: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 5 | unclear (high) | The test programs fail to compile on both old and new versions due to an incorrect constructor call for VanillaSwap in the generated test code itself. |

## PR #2999: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3000: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 6 | unclear (high) | The test programs fail to compile on both old and new library versions due to incorrect constructor arguments for BlackScholesProcess, making them invalid probes for the PR's runtime behavior. |

## PR #3001: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 5 | unclear (high) | The test programs in C1 fail to compile due to invalid constructor arguments for BlackScholesProcess (incorrect argument types or counts), which is an issue in the test code itself rather than the library changes. |
| C2 output_diff | 1 | intended (high) | The PR explicitly adds a check to reject payoff-at-expiry American exercises in the QD engines, making options with that flag throw an exception instead of silently returning a wrong price. |

## PR #3004: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 24 | unclear (high) | The test programs fail to compile due to incorrect constructor calls in the generated test code (e.g., incorrect argument lists for BlackScholesProcess and HestonProcess) rather than changes introduced by the PR. |

## PR #3005: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 24 | unclear (high) | The test programs fail to compile on both old and new versions due to incorrect QuantLib constructor usage (such as missing reference date or settlement days arguments in FlatForward and HestonProcess), meaning they do not test the library behavior properly. |

## PR #3011: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3012: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR fixes modified Bessel function $I_\nu$ at negative integer orders by reflecting $I_{-n} = I_n$, turning a zero/nan result into the correct positive value for $\nu = -1$. |
| C2 output_diff | 1 | intended (high) | Reflects negative integer orders for complex arguments, correctly computing $I_{-2}$ instead of returning zero. |
| C3 output_diff | 1 | intended (high) | Applies the negative integer order reflection to exponentially weighted modified Bessel functions as stated in the PR description. |
| C4 output_diff | 1 | intended (high) | Correctly computes exponentially weighted modified Bessel functions of negative integer order for complex arguments. |
| C5 output_diff | 1 | intended (high) | Demonstrates that positive and negative integer orders now correctly evaluate to the same value ($I_{-n} = I_n$). |
| C6 output_diff | 1 | intended (high) | Evaluates larger negative integer orders correctly instead of returning zero. |
| C7 output_diff | 1 | intended (high) | Computes complex modified Bessel functions for $\nu = -4$ correctly via reflection. |
| C8 output_diff | 1 | intended (high) | Computes exponentially weighted modified Bessel functions for $\nu = -5$ correctly. |
| C9 output_diff | 1 | intended (high) | Avoids NaN/poles at $x = 0$ for negative integer orders by reflecting to positive integer orders. |
| C10 output_diff | 1 | intended (high) | Since $I_{-n} = I_n$, the difference between positive and negative integer order evaluations is now correctly zero. |
| C11 output_diff | 1 | intended (high) | Reflects negative integer orders to positive ones for complex arguments, making $I_{-n} - I_n$ equal to zero. |

## PR #3014: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | Halley now successfully finds the root instead of failing or exceeding evaluations when fallback to NewtonSafe is triggered, as explicitly described in the PR. |
| C2 output_diff | 1 | intended (high) | Newton successfully solves the function by preserving the previous estimate and properly handling fallback instead of passing a NaN guess to NewtonSafe, as stated in the PR description. |
| C3 output_diff | 1 | intended (high) | Newton successfully solves the tanh function via NewtonSafe fallback instead of throwing a NaN guess exception, which is the exact improvement described in the PR. |
| C4 output_diff | 1 | intended (medium) | The exact evaluation count before exceeding the maximum changed slightly due to minor iteration path differences when using the saved previous estimate, which aligns with the PR changes. |

## PR #3015: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 1 | unclear (high) | The program fails to compile on both versions due to invalid test code usage, such as passing an integer to IntegralEngine and instantiating ForwardPerformanceVanillaEngine with a raw PricingEngine pointer instead of a concrete engine type. |

## PR #3016: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | Replacing custom series and continued fraction implementations with boost::math::gamma_p inherently changes numerical results slightly for valid inputs, as noted in the PR description. |
| C2 output_diff | 1 | intended (high) | The PR aims to fix failures on large parameters like shape 750.5 which previously threw 'too few iterations'. |
| C3 output_diff | 1 | intended (high) | The PR specifically cites gamma shape 500 throwing an exception previously and now returning the correct value. |
| C4 output_diff | 1 | intended (high) | Switching to boost::math::gamma_p affects standard gamma distribution outputs across the board due to different underlying numerical evaluation methods. |
| C5 output_diff | 1 | intended (high) | Large parameters like shape 5000 previously threw 'too few iterations' and now successfully compute via boost::math::gamma_p. |
| C6 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |
| C7 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |
| C8 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |
| C9 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |
| C10 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |
| C11 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |
| C12 output_diff | 1 | intended (high) | Standard numerical differences arise from switching to boost::math::gamma_p for CumulativeGammaDistribution. |

## PR #3017: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically adds a check to reject DateGeneration::Zero when endOfMonth is true, replacing the crash with a clean error message as described in issue #2988. |
| C2 output_diff | 1 | intended (high) | Using MakeSchedule with DateGeneration::Zero and endOfMonth(true) correctly triggers the new explicit check added in ql/time/schedule.cpp. |
| C3 output_diff | 1 | intended (high) | Direct constructor usage with DateGeneration::Zero and endOfMonth=true now yields the intended incompatibility exception instead of a date range error. |
| C4 output_diff | 1 | intended (high) | Another schedule constructor overload testing the Zero rule with endOfMonth set to true, correctly producing the clean incompatibility error message. |

## PR #3022: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds September 18, 2024 as an Id-E-Milad holiday in the India NSE calendar. |
| C2 output_diff | 1 | intended (high) | The PR explicitly adds November 20, 2024 as the Maharashtra Assembly Elections holiday in the India NSE calendar. |
| C3 output_diff | 1 | intended (high) | The PR explicitly adds April 1, 2025 as the Annual Bank Closing holiday in the India NSE calendar. |
| C4 output_diff | 1 | intended (high) | The PR explicitly adds August 27, 2025 as the Ganesh Chaturthi holiday in the India NSE calendar. |
| C5 output_diff | 1 | intended (high) | The PR explicitly adds September 8, 2025 as an Id-E-Milad holiday in the India NSE calendar. |
| C6 output_diff | 1 | intended (high) | The PR explicitly adds October 21, 2025 as the Diwali - Laxmi Pujan holiday in the India NSE calendar. |
| C7 output_diff | 1 | intended (high) | The reduction of business days in September 2025 is a direct consequence of adding the new Id-E-Milad holiday on September 8, 2025. |

## PR #3023: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 15 | unclear (high) | These test programs fail to compile on both old and new versions due to mismatched constructor arguments and missing types/members before the PR. |
| C2 output_diff | 5 | intended (high) | The PR explicitly adds EquityIndex::ReturnType and constructor overloads supporting price, total-return, and excess-return equity indexes, allowing these probes to succeed on the new version. |
| C3 compile_diff [both] | 3 | unclear (high) | These test programs fail to compile on both versions because of missing arguments or type mismatches when constructing the EquityIndex object. |

## PR #3025: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 24 | unclear (high) | The test programs fail to compile on both old and new versions due to invalid QuantLib constructor calls (such as missing settlement days or argument types in FlatForward and BlackScholesProcess), so they provide no information on library behavior changes. |

## PR #3026: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 15 | unclear (high) | The test programs fail to compile on both old and new versions due to an invalid constructor call for BlackScholesProcess (incorrect argument types or counts), so they provide no information about library changes. |

## PR #3028: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 17 | unclear (high) | The test programs fail to compile on both old and new versions due to invalid QuantLib FlatForward constructor calls. |
| C2 output_diff | 1 | intended (high) | The PR specifically sets out to include rebates in the AnalyticDoubleBarrierEngine, changing the output for options with non-zero rebates. |
| C3 output_diff | 1 | intended (high) | The PR implements rebate calculations for AnalyticDoubleBarrierEngine, altering the NPV for knock-out options with non-zero rebates. |
| C4 output_diff | 1 | intended (high) | The PR correctly incorporates rebate pricing for knock-in options in AnalyticDoubleBarrierEngine, changing the returned NPV. |
| C5 output_diff | 1 | intended (high) | The PR adds rebate calculations for put options using AnalyticDoubleBarrierEngine, resulting in a different NPV on the new version. |

## PR #3029: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR specifically states it reports a singular Krylov system instead of dividing by zero or crashing on breakdown, which these test cases trigger. |
| C2 output_diff | 1 | intended (high) | The PR catches exact breakdowns on the first iteration and throws an exception reporting a singular Krylov system instead of causing a segfault/abort (-11). |
| C3 output_diff | 1 | intended (high) | The PR fixes handling of Krylov breakdowns so that valid systems that previously failed to converge now solve successfully. |
| C4 output_diff | 1 | intended (high) | The PR properly processes the final column before stopping on breakdown, allowing convergence instead of failing with could not converge. |
| C5 output_diff | 1 | intended (high) | The PR fixes out-of-bounds accesses and basis size tracking on the first iteration, which previously caused crashes (-11). |
| C6 output_diff | 1 | intended (high) | The PR fixes out-of-bounds basis access on the first iteration, allowing single-iteration or early breakdown cases to execute correctly. |
| C7 output_diff | 1 | intended (high) | The PR tracks the number of processed columns independently and avoids discarding columns needed for convergence, fixing previous convergence failures. |
| C8 output_diff | 1 | intended (high) | The PR fixes an out-of-bounds access on the first iteration of GMRES, which previously caused segmentation faults (-11). |
| C9 output_diff | 1 | intended (high) | The PR prevents out-of-bounds access on the first iteration, allowing normal GMRES execution to succeed where it previously crashed (-11). |

## PR #3030: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [old] | 21 | intended (high) | The PR adds the new NewZealand::NZFMA market enum value, making programs using NewZealand::NZFMA compile successfully on the new version. |
| C2 output_diff | 4 | intended (high) | The PR introduces NewZealand::NZFMA, so detection probes and calendar usage for this new market report availability and correct behavior on the new version. |

## PR #3031: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly states that explicit stub dates like nextToLastDate should not be moved to the end of the month, keeping November 15th instead of becoming November 30th. |
| C2 output_diff | 1 | intended (high) | The PR addresses keeping explicit stub dates like nextToLastDate unadjusted to the end of the month, which directly changes November 30th back to the specified November 15th. |

## PR #3032: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds ECB maintenance period dates for 2025 to 2028, enabling ECB functions for dates after 2024 as described in the PR. |
| C2 output_diff | 1 | intended (high) | Adding dates for 2025 to 2028 increases the total count of known ECB dates from 200 to 232. |
| C3 output_diff | 1 | intended (high) | The PR adds the 2025 ECB dates, including December 23rd, 2025, allowing queries on it to succeed instead of throwing an unknown date exception. |
| C4 output_diff | 1 | intended (high) | The PR introduces ECB dates for 2027, making ECB code lookups like MAY27 functional. |
| C5 output_diff | 1 | intended (high) | Querying next ECB dates in 2028 is now supported due to the newly added maintenance period dates. |
| C6 output_diff | 1 | intended (high) | The exception message correctly updates the upper bound of known ECB dates when checking dates beyond the newly added range. |
| C7 output_diff | 1 | intended (high) | Next code calculations for 2027 now succeed because the underlying ECB dates have been added. |
| C8 output_diff | 1 | intended (high) | ECB date queries for October 2028 are now supported as part of the new 2028 maintenance period calendar. |
| C9 output_diff | 1 | intended (high) | Retrieving the first ECB date of 2025 is enabled by the new maintenance period dates added in the PR. |
| C10 output_diff | 1 | intended (high) | Queries for late 2028 ECB dates now succeed because the corresponding maintenance periods have been added. |
| C11 output_diff | 1 | intended (high) | May 6th, 2027 is explicitly added as an ECB date (noting it is not a Wednesday, as mentioned in the PR description), and queries correctly recognize it. |
| C12 output_diff | 1 | intended (high) | December 23rd, 2025 is explicitly noted in the PR description as a non-Wednesday ECB date that has been added to the calendar. |

## PR #3033: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | unintended (high) | The PR states it adds holiday rules for May 4 starting from 1986 or Mondays from 1973; making 1984-05-04 a business day (which is a Friday) contradicts the rule update limiting it to y >= 1986. |
| C2 output_diff | 1 | intended (high) | The PR explicitly updates the May 4 holiday rule to include Monday substitutes since 1973, making 1970-05-04 a business day correctly as it is before 1973. |
| C3 output_diff | 1 | unintended (high) | The PR restricts Tuesday/Wednesday substitute holidays on May 6 to y >= 2007, making 2003-05-06 a business day which contradicts the implementation. |
| C4 output_diff | 1 | intended (high) | The PR changes the leap year formula for equinox holidays, directly fixing the calculation for years like 2100. |
| C5 output_diff | 1 | unintended (high) | The PR restricts Tuesday/Wednesday substitute holidays on May 6 to y >= 2007, making 1998-05-06 a business day. |

### Finding: PR #3033 C1 (unintended, high)

The PR states it adds holiday rules for May 4 starting from 1986 or Mondays from 1973; making 1984-05-04 a business day (which is a Friday) contradicts the rule update limiting it to y >= 1986.

- Example program: `data/quantlib/tests/3033/gen_01.cpp` (1 in cluster)
- Old version: output: 1984-05-04 is business day: no | 1985-05-04 is business day: no | 1986-05-04 is business day: no | 1987-05-04 is business day: no | 1988-05-
- New version: output: 1984-05-04 is business day: yes | 1985-05-04 is business day: no | 1986-05-04 is business day: no | 1987-05-04 is business day: no | 1988-05

### Finding: PR #3033 C3 (unintended, high)

The PR restricts Tuesday/Wednesday substitute holidays on May 6 to y >= 2007, making 2003-05-06 a business day which contradicts the implementation.

- Example program: `data/quantlib/tests/3033/gen_03.cpp` (1 in cluster)
- Old version: output: 2002-05-06 (Monday) is business day: no | 2008-05-06 (Tuesday) is business day: no | 2003-05-06 (Tuesday) is business day: no
- New version: output: 2002-05-06 (Monday) is business day: no | 2008-05-06 (Tuesday) is business day: no | 2003-05-06 (Tuesday) is business day: yes

### Finding: PR #3033 C5 (unintended, high)

The PR restricts Tuesday/Wednesday substitute holidays on May 6 to y >= 2007, making 1998-05-06 a business day.

- Example program: `data/quantlib/tests/3033/gen_14.cpp` (1 in cluster)
- Old version: output: 1998-05-03 (Sunday) holiday: yes | 1998-05-06 business day: no
- New version: output: 1998-05-03 (Sunday) holiday: yes | 1998-05-06 business day: yes

## PR #3034: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR explicitly adds September 12, 2001 as a holiday/non-business day to the US Government Bond calendar. |
| C2 output_diff | 1 | intended (high) | Lowering the count of business days in September 2001 is the direct consequence of adding September 12, 2001 as a non-business day. |
| C3 output_diff | 1 | intended (high) | Treating September 12, 2001 as a holiday causes date adjustments using 'Following' to correctly skip it and land on September 13. |
| C4 output_diff | 1 | intended (high) | Treating September 12, 2001 as a holiday causes date adjustments using 'Preceding' to correctly skip it and land on September 11. |
| C5 output_diff | 1 | intended (high) | The count of business days between September 10 and 14 decreases by one because September 12 is now correctly recognized as a holiday. |
| C6 output_diff | 1 | intended (high) | September 12, 2001 is now correctly designated as a holiday for the US Government Bond market. |
| C7 output_diff | 1 | intended (high) | Advancing a date by one day from September 11 skips the newly added September 12 holiday and lands on September 13. |

## PR #3035: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds Christmas Eve as a holiday for the Poland calendar starting from 2025, making December 24, 2025 a non-business day. |
| C2 output_diff | 1 | intended (high) | The PR adds Christmas Eve as a holiday for the Poland calendar from 2025 onwards, so December 24, 2026 is correctly treated as a holiday/non-business day. |
| C3 output_diff | 1 | intended (high) | Because December 24, 2025 becomes a holiday, a Following business day adjustment correctly rolls over to December 29, 2025 (accounting for the weekend). |
| C4 output_diff | 1 | intended (high) | Adding December 24, 2025 as a holiday reduces the count of business days between December 20 and December 30, 2025 by one. |
| C5 output_diff | 1 | intended (high) | The PR adds Christmas Eve as a holiday in Poland starting from 2025, so December 24, 2025 is now correctly reported as a holiday. |
| C6 output_diff | 1 | intended (high) | Advancing from December 23, 2025 by one day with Following convention correctly skips the newly added Christmas Eve holiday on December 24. |
| C7 output_diff | 1 | intended (high) | Adding Christmas Eve to December 24, 2025 increases the holiday count for December 2025 from 2 to 3. |
| C8 output_diff | 1 | intended (high) | The PR adds Christmas Eve as a holiday for Poland for all years from 2025 onwards, so December 24, 2030 is correctly treated as a non-business day. |
| C9 output_diff | 1 | intended (high) | The PR introduces Christmas Eve as a holiday for Poland from 2025, making December 24, 2025 a holiday, and the test successfully modifies the calendar instance to remove this holiday. |
| C10 output_diff | 1 | intended (high) | The test loop verifies Poland's Christmas Eve business day status across years, showing 2023 and 2024 unchanged while 2025 and 2026 correctly reflect the new holiday status. |

## PR #3036: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR description explicitly states it replaces the placeholder QL_FAIL message with an explicit error indicating that effectiveIndexFixing() is not defined when RateAveraging::Simple is used. |
| C2 output_diff | 2 | intended (high) | The PR description states it fixes a copy-paste error where the QL_REQUIRE check for effectiveIndexFixing() previously reported effectiveSpread() instead. |

## PR #3037: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 4 | intended (high) | The PR explicitly adds June 3rd, 2026 as a local election holiday and re-adds Constitution Day from 2026 onwards. |
| C2 output_diff | 1 | intended (high) | The changes to South Korean holidays are applied to SettlementImpl, affecting both settlement and KRX market calendars. |
| C3 output_diff | 1 | intended (high) | Constitution Day (July 17th) is correctly marked as a holiday again starting in 2026 while remaining a business day for intervening years. |
| C4 output_diff | 1 | intended (high) | The PR adds substitute holiday rules for Labour Day and Constitution Day starting from 2026, making May 3rd, 2027 a holiday since May 1st falls on a Saturday. |
| C5 output_diff | 1 | intended (high) | Date adjustment methods correctly account for the newly added South Korean public holidays in 2026. |
| C6 output_diff | 1 | intended (high) | Date advancement methods skip the newly introduced South Korean holidays, resulting in adjusted end dates. |
| C7 output_diff | 1 | intended (high) | Business day counts correctly exclude the newly added South Korean public holidays. |
| C8 output_diff | 1 | intended (high) | The newly added holiday dates are correctly recognized as holidays by the calendar. |
| C9 output_diff | 1 | intended (high) | Constitution Day is correctly treated as a holiday in 2030 based on the restored post-2026 rule. |
| C10 output_diff | 1 | intended (high) | Evaluation date-based checks correctly recognize the newly added South Korean election holiday. |
| C11 output_diff | 1 | intended (high) | Holiday lists correctly include the newly added election and Constitution Day holidays for 2026. |

## PR #3038: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly adds January 2nd, 2026 as an additional special holiday for the Thailand calendar. |
| C2 output_diff | 1 | intended (high) | The PR description explicitly adds March 3rd, 2026 as Makha Bucha Day in the Thailand calendar. |
| C3 output_diff | 1 | intended (high) | The PR description explicitly adds June 1st, 2026 as a substitution for Wisakha Bucha Day. |
| C4 output_diff | 1 | intended (high) | The PR description explicitly adds July 29th, 2026 as Asarnha Bucha Day in the Thailand calendar. |
| C5 output_diff | 1 | intended (high) | The PR description explicitly adds October 16th, 2026 as an additional special holiday in Bangkok. |
| C6 output_diff | 1 | intended (high) | The PR description explicitly adds February 22nd, 2027 as a substitution for Makha Bucha Day. |
| C7 output_diff | 1 | intended (high) | The PR description explicitly adds May 20th, 2027 as Wisakha Bucha Day in the Thailand calendar. |
| C8 output_diff | 1 | intended (high) | The PR description explicitly adds July 19th, 2027 as a substitution for Asarnha Bucha Day. |
| C9 output_diff | 1 | intended (high) | The PR description mentions adding June 2nd, 2025 as an additional special holiday. |
| C10 output_diff | 1 | intended (high) | The PR description mentions adding August 11th, 2025 as an additional special holiday. |
| C11 output_diff | 1 | intended (high) | The reduction in business days for January 2026 is the direct consequence of adding January 2nd as a holiday. |
| C12 output_diff | 1 | intended (high) | The reduction in business days for February 2027 is the direct consequence of adding February 22nd as a holiday. |

## PR #3039: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR description explicitly states that December 27th is added as a holiday for 2004 when Christmas falls on a weekend. |
| C2 output_diff | 1 | intended (high) | The PR description and diff add Lunar New Year holidays for February 8th and 9th, 2027. |
| C3 output_diff | 1 | intended (high) | The PR description and diff add Ching Ming Festival on April 5th, 2027. |
| C4 output_diff | 1 | intended (high) | The PR description and diff add Buddha's birthday on May 13th, 2027. |
| C5 output_diff | 1 | intended (high) | The PR description and diff add Tuen Ng festival on June 9th, 2027. |
| C6 output_diff | 1 | intended (high) | The PR description and diff add Mid-autumn festival on September 16th, 2027. |
| C7 output_diff | 1 | intended (high) | The PR description and diff add Chung Yeung festival on October 8th, 2027. |
| C8 output_diff | 1 | intended (high) | The PR description adds December 27th as a holiday in 2027 when Christmas falls on a weekend. |
| C9 output_diff | 1 | intended (high) | The PR description states December 27th is added as a holiday in 2021 by the new rule. |
| C10 output_diff | 1 | intended (high) | The PR description states December 27th is added as a holiday in 2022 by the new rule. |
| C11 output_diff | 1 | intended (high) | The PR description states December 27th is added as a holiday in 2005 by the new rule. |
| C12 output_diff | 1 | intended (high) | The PR description states December 27th is added as a holiday in 2010 by the new rule. |

## PR #3040: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly states that CNY and CNH share the same numeric code (156) causing key collisions, and changes the key to currency string codes so that lookups for USD/CNY and USD/CNH return the correct individual rates. |

## PR #3042: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3043: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3045: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description and diff explicitly mention improving numerical precision and avoiding cancellation near parameter limits like beta = 1. |
| C2 output_diff | 1 | intended (high) | Closes issue #3018, fixing NaN values at nu = 0 by using the analytic limit as described in the PR. |
| C3 output_diff | 1 | intended (high) | The PR uses expm1 and rationalizes distance logarithms to avoid cancellation errors near limits like nu = 0. |
| C4 output_diff | 1 | intended (high) | Fixes NaN results at beta = 1 as described in the PR to correctly evaluate the lognormal SABR limit. |
| C5 output_diff | 1 | intended (high) | Fixes NaN results at beta = 1 as described in the PR for lognormal SABR. |
| C6 output_diff | 1 | intended (high) | Fixes NaN results at beta = 1 as described in the PR for lognormal SABR. |

## PR #3047: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds 2027 Spring Festival holidays to the China SSE calendar. |
| C2 output_diff | 1 | intended (high) | The PR explicitly adds the 2027 Ching Ming Festival holiday to the China SSE calendar. |
| C3 output_diff | 1 | intended (high) | The PR explicitly adds 2027 Labour Day holidays to the China SSE calendar. |
| C4 output_diff | 1 | intended (high) | The PR explicitly adds the 2027 Dragon Boat Festival holiday to the China SSE calendar. |
| C5 output_diff | 1 | intended (high) | The PR explicitly adds the 2027 Mid-Autumn Festival holiday to the China SSE calendar. |
| C6 output_diff | 1 | intended (high) | The PR explicitly adds 2027 National Day holidays to the China SSE calendar. |
| C7 output_diff | 1 | intended (high) | The PR explicitly adds 2027 working weekends to the China IB calendar. |
| C8 output_diff | 1 | intended (high) | The change in total SSE business days for 2027 reflects the addition of the new 2027 holiday schedule. |
| C9 output_diff | 1 | intended (high) | The change in total IB business days for 2027 reflects the addition of the new 2027 holiday schedule and working weekends. |
| C10 output_diff | 1 | intended (high) | Date adjustment follows the newly added 2027 holidays. |
| C11 output_diff | 1 | intended (high) | Date advancement skips the newly added 2027 holidays. |
| C12 output_diff | 1 | intended (high) | Business day counting correctly skips the newly added 2027 holidays. |

## PR #3048: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR removes the custom isWeekend override so that Sunday is correctly treated as a weekend instead of Friday, as stated in the PR description and discussion. |
| C2 output_diff | 1 | intended (high) | Fixing the weekend days means Friday is no longer treated as a weekend/holiday, making it a business day as described in the PR. |
| C3 output_diff | 1 | intended (high) | June 7th (Sette Giugno) is added as a holiday to the Malta calendar in malta.cpp, so it is correctly recognized as a non-business day. |
| C4 output_diff | 1 | intended (high) | Removing the custom isWeekend override that wrongly treated Fridays as weekends corrects the business day status of Fridays such as June 5, 2026. |
| C5 output_diff | 1 | intended (high) | Because June 7, 2026 is now correctly treated as a holiday, adjusting it using Following moves it to the next business day, June 8th. |
| C6 output_diff | 1 | intended (high) | June 7th is now a recognized holiday in the Malta calendar, so it is a holiday before removeHoliday is called. |
| C7 output_diff | 1 | intended (high) | January 2nd is added as an exchange holiday in malta.cpp, appearing correctly in the holiday list. |

## PR #3049: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 4 | intended (high) | The PR specifically adds missing public holidays to the Slovenia calendar, including April 27th and August 14th, 2023. |
| C2 output_diff | 1 | intended (high) | The date advance calculation correctly skips the newly added holiday on April 27th, 2026. |
| C3 output_diff | 1 | intended (high) | The total number of holidays in 2026 increases by one due to the newly added holidays in the Slovenia calendar. |
| C4 output_diff | 1 | intended (high) | The total number of holidays in 2023 increases to account for the newly added public holidays and the one-off flood holiday. |

## PR #3050: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR explicitly adds All Saints' Day (November 1st) as a holiday in the Croatia calendar. |
| C2 output_diff | 1 | intended (high) | The PR explicitly adds All Saints' Day (November 1st) as a holiday for all applicable years including 2027. |
| C3 output_diff | 1 | intended (high) | The PR explicitly adds the parliamentary election day on April 17th, 2024 as a holiday. |
| C4 output_diff | 1 | intended (high) | Checking if November 1st, 2024 is a holiday returns true due to the added holiday rule in the PR. |
| C5 output_diff | 1 | intended (high) | Business day adjustment correctly accounts for November 1st, 2024 being designated as a holiday. |
| C6 output_diff | 1 | intended (high) | Business days count between dates is correctly reduced by 1 when November 1st becomes a holiday. |
| C7 output_diff | 1 | intended (high) | Date advancing properly shifts to account for November 1st, 2024 being a holiday. |
| C8 output_diff | 1 | intended (high) | The ZSE market implementation correctly treats November 1st, 2027 as a non-trading holiday per the PR. |
| C9 output_diff | 1 | intended (high) | November 1st, 2024 is listed as a holiday (HOL) instead of a business day (BIZ). |
| C10 output_diff | 1 | intended (high) | April 17th, 2024 is listed as a holiday (HOL) instead of a business day (BIZ). |
| C11 output_diff | 1 | intended (high) | November 1st, 2027 is listed as a holiday (HOL) instead of a business day (BIZ). |

## PR #3051: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly states that the Serbia calendar is changed to derive from OrthodoxImpl instead of WesternImpl so that Easter holidays match Orthodox dates. |
| C2 output_diff | 1 | intended (high) | The PR description states that Labour Day is on May 1st and 2nd, adding the second day as a holiday. |
| C3 output_diff | 1 | intended (high) | The PR description explains that Statehood Day and other holidays falling on a weekend correctly observe the first following working day, such as February 17th, 2026. |
| C4 output_diff | 1 | intended (high) | The PR description and diff add rules for New Year days falling on a Sunday, making the following working day a holiday (e.g. January 3rd, 2023). |
| C5 output_diff | 1 | intended (high) | The PR adds rules ensuring that Armistice Day falling on a Sunday makes the following working day a holiday (e.g. November 12th, 2018). |
| C6 output_diff | 1 | intended (high) | The PR adds rules for Labour Day falling on a Sunday, making the following working day a holiday (e.g. May 3rd, 2022). |
| C7 output_diff | 1 | intended (high) | Adjusting for May 1st, 2025 now correctly accounts for May 2nd also being a Labour Day holiday, pushing the adjusted date further. |
| C8 output_diff | 1 | intended (high) | Advancing a date across changed holiday periods reflects the corrected holiday rules for Labour Day. |
| C9 output_diff | 1 | intended (high) | Calculating business days between dates reflects the updated holiday definitions in the Serbia calendar. |
| C10 output_diff | 1 | intended (high) | The number of holidays changes due to the corrected holiday rules for the Serbia calendar. |
| C11 output_diff | 1 | intended (high) | Orthodox Easter Monday is now correctly treated as a holiday instead of a business day. |
| C12 output_diff | 1 | intended (high) | Orthodox Good Friday and Easter Monday are correctly treated as holidays, changing April 10th and 13th, 2026 to non-business days. |

## PR #3052: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 6 | unclear (high) | The test programs fail to compile on both versions due to invalid constructors for UKRPI and coupon classes, so they do not test library differences. |

## PR #3056: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 2 | intended (high) | The PR fixes a bug where the last coefficient of ExponentialSplinesFitting was ignored when fixedKappa was set, so the discount factor calculation now correctly includes all N coefficients. |
| C2 output_diff | 2 | intended (high) | Changes in zero rates follow directly from the corrected discount factor evaluation when all coefficients are correctly included under fixedKappa. |
| C3 output_diff | 1 | intended (high) | The PR correctly addresses the constrained ExponentialSplinesFitting variant with fixedKappa by ensuring the last coefficient is not omitted. |
| C4 output_diff | 1 | intended (high) | The test case verifying sensitivity to the last coefficient under fixedKappa is explicitly described in the PR description and commit motivation. |
| C5 output_diff | 1 | intended (high) | Evaluating all N coefficients instead of stopping at N - 1 alters discount factors for arbitrary numCoeffs values when fixedKappa is specified, which is the intended bug fix. |
| C6 output_diff | 1 | intended (high) | Cloned fitting methods share the same evaluation logic and therefore produce the corrected discount factors. |
| C7 output_diff | 1 | intended (high) | Discount at time 0.0 is correctly evaluated with the fixed fitting method including all coefficients. |
| C8 output_diff | 1 | intended (high) | Long-maturity discount factors are correctly updated as the last coefficient is no longer improperly dropped from the summation. |
| C9 output_diff | 1 | intended (high) | Multi-tenor discount factor evaluations on constrained curves with fixedKappa correctly reflect the inclusion of the final parameter. |
| C10 output_diff | 1 | intended (high) | Multi-tenor discount factor evaluations on unconstrained curves with fixedKappa correctly include all specified coefficients. |
| C11 output_diff | 1 | intended (high) | Comparing different fixed kappa values works correctly with the fixed evaluation loop. |
| C12 output_diff | 1 | intended (high) | Single-coefficient exponential splines fitting with fixedKappa now correctly evaluates the single coefficient rather than treating it as having zero contribution. |

## PR #3057: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR modified the `compound == 1.0` check to require `t == 0.0` as well, shifting negative or positive non-zero times into the else-branch which checks for `t > 0.0` and produces the 'positive time (...) required' exception message. |

## PR #3058: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically states that it retains one additional business-day observation when lockout is positive to fix the pre-lockout anchor, which increases the number of fixing dates. |
| C2 output_diff | 1 | intended (high) | Retaining the observation immediately before the lockout period adds an extra entry to the value dates vector as intended by the PR. |
| C3 output_diff | 1 | intended (high) | Adding the pre-lockout observation updates the interest dates vector accordingly, matching the PR's goal for telescopic coupons. |
| C4 output_diff | 1 | intended (high) | Including the additional pre-lockout period changes the time intervals (dt) in the coupon as intended by the modified lockout logic. |
| C5 output_diff | 1 | intended (high) | The coupon's overall fixing date is derived from the last fixing date, which is successfully shifted by retaining the pre-lockout observation. |

## PR #3059: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3060: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 5 | intended (high) | The PR specifically aims to enforce required today's fixings before overnight coupon projection rather than bypassing them via the telescopic shortcut, producing a clean exception for the missing fixing instead of failing later on the term structure. |
| C2 output_diff | 1 | intended (high) | This is another case of enforcing today's historic fixing check before coupon pricing proceeds, replacing a downstream term structure exception with an explicit missing fixing error as intended by the PR. |

## PR #3061: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3063: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR description explicitly states that negative knot times are now rejected by the constructor. |
| C2 output_diff | 1 | intended (high) | Slightly negative knot times are also rejected according to the PR description and check implementation. |
| C3 output_diff | 1 | intended (high) | Negative knot times are explicitly rejected by the newly added check in the constructor. |
| C4 output_diff | 1 | intended (high) | Negative knot times anywhere in the input vector are sorted and rejected as stated in the PR. |
| C5 output_diff | 1 | intended (high) | Negative knot times are rejected by the constructor check regardless of other optional arguments. |
| C6 output_diff | 1 | intended (high) | Negative knot times are rejected by the constructor check when weights and l2 regularizations are passed. |
| C7 output_diff | 1 | intended (high) | Negative knot times are rejected by the constructor check even when custom constraints and cutoffs are provided. |

## PR #3064: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 9 | intended (high) | The PR explicitly states that it adds a const TimeSeries::lower_bound accessor for containers supporting ordered lookup. |
| C2 compile_diff [old] | 1 | intended (high) | The added TimeSeries::lower_bound member function is the primary feature introduced by this PR, making code that uses it compile successfully on the new version. |

## PR #3067: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom by evaluating in log space, correctly returning a valid density instead of 0 or NaN. |
| C2 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C3 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C4 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C5 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C6 output_diff | 1 | intended (high) | Avoids signed overflow at the maximum 32-bit integer boundary by converting degrees of freedom to Real before adding one, replacing the exception with a valid result. |
| C7 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C8 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C9 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C10 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, changing NaN to the correct density value. |
| C11 output_diff | 1 | intended (high) | Fixes StudentDistribution overflow at large degrees of freedom, replacing NaN with the correct density value. |

## PR #3073: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 25 | unclear (high) | The test programs fail to compile on both old and new library versions due to incorrect constructor calls for PiecewiseTimeDependentHestonModel, making them invalid probes. |

## PR #3074: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 18 | unclear (high) | The test programs fail to compile on both versions due to invalid constructors and missing types not matching the library's public API. |

## PR #3078: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|

## PR #3080: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR fixes BachelierCalculator::theta() to use forward gamma instead of spot gamma, changing the numerical output slightly when spot and forward differ. |

## PR #3090: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 7 | intended (high) | The PR explicitly adds an optional DateGeneration::Rule parameter to SwapRateHelper constructors, making tests that use this new parameter compile and succeed. |
| C2 compile_diff [old] | 6 | intended (high) | The PR adds overloads or default arguments for date generation rules in SwapRateHelper constructors, enabling these previously failing compilation attempts. |
| C3 compile_diff [both] | 1 | unclear (high) | The program fails to compile on both versions due to an unrelated constructor mismatch in SwapIndex initialization. |

## PR #3095: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 compile_diff [both] | 5 | unclear (high) | The test programs fail to compile on both old and new versions due to incorrect construction arguments for InterpolatedZeroInflationCurve, providing no information on runtime behavior differences. |

## PR #3097: clusters

| Cluster | Programs | Verdict | Reason |
|---|---|---|---|
| C1 output_diff | 1 | intended (high) | The PR specifically fixes the guarded limit for Nelson-Siegel and Svensson fitting methods when kappa=0 using oneMinusExpOverX, changing the evaluated discount. |
| C2 output_diff | 1 | intended (high) | Cloned Svensson fitting methods share the same evaluation logic and correctly yield the corrected discount value at kappa=0 and kappa1=0. |
| C3 output_diff | 1 | intended (high) | Svensson fitting with L2 regularization still evaluates discount factors via the same updated discountFunction method. |
| C4 output_diff | 1 | intended (high) | The zero rate calculation depends directly on the corrected discount function limit at kappa=0. |
| C5 output_diff | 1 | intended (high) | The forward rate calculation uses the corrected discount function limit at kappa=0. |
| C6 output_diff | 1 | intended (high) | Svensson discount at max date with kappa=0 reflects the intended correction for the zero-kappa limit. |
| C7 output_diff | 1 | intended (high) | Svensson discount with kappa=0.7 and kappa1=0 uses the corrected limit for the second term when kappa1=0. |
| C8 output_diff | 1 | intended (high) | Nelson-Siegel discount with a near-zero kappa uses oneMinusExpOverX instead of the old QL_EPSILON perturbation, providing improved accuracy. |
