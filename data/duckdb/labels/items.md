# Labeling sheet: duckdb

24 clusters to label. Label each as intended, unintended or unclear in your own `labels_<name>.csv` (columns key, label, note). See the top of pipeline/labels.py for the rules. Use only what the PR said at merge time. Do not look at the other labeler's file or at classification.json.

---

- PR: https://github.com/duckdb/duckdb/pull/27903

### Pull request #27903: Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

#### Description
#### Issue #27867

SUMMARIZE over the nanosecond temporal types added in 2.0 raised a binder error:



SUMMARIZE generates \x60avg()\x60 and \x60approx_quantile(x, pos)\x60 for temporal columns, but neither function had overloads for \x60TIMESTAMP_NS\x60, \x60TIMESTAMPTZ_NS\x60 or \x60TIME_NS\x60.

#### Root cause

- \x60avg\x60: no overloads for the three \x60_NS\x60 temporal types. \x60TIMESTAMP_NS\x60 only worked at all via a lossy implicit cast to \x60TIMESTAMP\x60 (nanoseconds truncated to microseconds); \x60TIMESTAMPTZ_NS\x60 and \x60TIME_NS\x60 did not bind at all.
- \x60approx_quantile\x60: the \x60INT64\x60 internal-type dispatch path already handled these types, but they were never registered.

#### Fix

- **avg.cpp**: add native \x60avg()\x60 overloads for \x60TIMESTAMP_NS\x60, \x60TIMESTAMPTZ_NS\x60 and \x60TIME_NS\x60 using \x60DiscreteAverageOperation\x60 (the same integer-rounding path as \x60TIME\x60/\x60TIMESTAMP\x60), preserving nanosecond precision. \x60TIME_NS\x60 gets a nanosecond state-import validator mirroring the existing microsecond \x60ValidateTimeAverageStates\x60.
- **approximate_quantile.cpp**: register the three \x60_NS\x60 temporal types for \x60approx_quantile(x, FLOAT)\x60 (the single-arg form SUMMARIZE uses).

#### Verification

- New regression test \x60test/sql/show_select/test_summarize_temporal_ns.test\x60 (8 assertions) — passes.
- Existing suites all green: \x60test/sql/aggregate/*\x60 (232 cases, 258345 assertions), \x60*quantile*\x60 (24 cases), \x60*summarize*\x60 (6), \x60[show_select]\x60 (14), \x60temporal_avg.fuzz\60, \x60test_time_ns.test\x60.

Note: \x60approx_quantile\x60 over \x60_NS\x60 types returns values with sub-second precision limited by the 53-bit HLL sketch (pre-existing property of the approximate function) — SUMMARIZE only requires it to bind and return the correct type, which this provides. \x60avg\x60 is exact.

Fixes #27867

#### Commit message
#### Issue #27867

SUMMARIZE over the nanosecond temporal types added in 2.0 raised a
binder error:

SUMMARIZE generates \x60avg()\x60 and \x60approx_quantile(x, pos)\x60
for temporal columns, but neither function had overloads for
\x60TIMESTAMP_NS\x60, \x60TIMESTAMPTZ_NS\x60 or \x60TIME_NS\x60.

#### Root cause

- \x60avg\x60: no overloads for the three \x60_NS\x60 temporal types.
\x60TIMESTAMP_NS\x60 only worked at all via a lossy implicit cast to
\x60TIMESTAMP\x60 (nanoseconds truncated to microseconds);
\x60TIMESTAMPTZ_NS\x60 and \x60TIME_NS\x60 did not bind at all.
- \x60approx_quantile\x60: the \x60INT64\x60 internal-type dispatch path
already handled these types, but they were never registered.

#### Fix

- **avg.cpp**: add native \x60avg()\x60 overloads for
\x60TIMESTAMP_NS\x60, \x60TIMESTAMPTZ_NS\x60 and \x60TIME_NS\x60 using
\x60DiscreteAverageOperation\x60 (the same integer-rounding path as
\x60TIME\x60/\x60TIMESTAMP\x60), preserving nanosecond precision.
\x60TIME_NS\x60 gets a nanosecond state-import validator mirroring the
existing microsecond \x60ValidateTimeAverageStates\x60.
- **approximate_quantile.cpp**: register the three \x60_NS\x60 temporal
types for \x60approx_quantile(x, FLOAT)\x60 (the single-arg form
SUMMARIZE uses).

#### Verification

- New regression test
\x60test/sql/show_select/test_summarize_temporal_ns.test\x60 (8
assertions) — passes.
- Existing suites all green: \x60test/sql/aggregate/*\x60 (232 cases,
258345 assertions), \x60*quantile*\x60 (24 cases), \x60*summarize*\x60
(6), \x60[show_select]\x60 (14), \x60temporal_avg.fuzz\60,
\x60test_time_ns.test\x60.

Note: \x60approx_quantile\x60 over \x60_NS\x60 types returns values with
sub-second precision limited by the 53-bit HLL sketch (pre-existing
property of the approximate function) — SUMMARIZE only requires it to
bind and return the correct type, which this provides. \x60avg\x60 is
exact.

Fixes #27867

#### Linked issue #27867: avg(TIMESTAMPTZ_NS) error in 2.0 with SUMMARIZE 
##### What happens?

I have upgraded from 1.5.x to 2.0 today and discovered that the SUMMARIZE statement caused an error when detecting TIMESTAMPTZ_NS column types

`SUMMARIZE SELECT
    TIMESTAMPTZ_NS '2026-10-26 09:30:15.123456789+10:00' AS ts_ns;
`

with 

_SQL Error: Binder Error: No function matches the given name and argument types 'avg(TIMESTAMPTZ_NS)'. You might need to add explicit type casts.
	Candidate functions:
	avg(x DECIMAL) -> DECIMAL
	avg(x SMALLINT, /) -> DOUBLE
	avg(x INTEGER, /) -> DOUBLE
	avg(x BIGINT, /) -> DOUBLE
	avg(x HUGEINT, /) -> DOUBLE
	avg(x INTERVAL, /) -> INTERVAL
	avg(x DOUBLE, /) -> DOUBLE
	avg(x TIMESTAMP, /) -> TIMESTAMP
	avg(x TIMESTAMP WITH TIME ZONE, /) -> TIMESTAMP WITH TIME ZONE
	avg(x TIME, /) -> TIME
	avg(x TIME WITH TIME ZONE, /) -> TIME WITH TIME ZONE_





##### To Reproduce

SUMMARIZE SELECT
    TIMESTAMPTZ_NS '2026-10-26 09:30:15.123456789+10:00' AS ts_ns;

##### OS:

windows

##### DuckDB Version:

2.0.0

##### DuckDB Client:

DBbrowser

##### Hardware:

_No response_

##### Full Name:

thorsten hohenstrater

##### Affiliation:

Private

##### Did you include all relevant configuration (e.g., CPU architecture, Linux distribution) to reproduce the issue?

- [x] Yes, I have

##### Did you include all code required to reproduce the issue?

- [x] Yes, I have

##### Did you include all relevant data sets for reproducing the issue?

Yes

#### Discussion before merge
- hawkfish: Please mark this no longer a draft.
- alitrack: The only failure in this run is `test/sql/storage/reclaim_space/test_reclaim_space_update_large_string.test` under `Linux Config (Persistence)` (config `force_storage_restart.json`). It fails right after a `restart` with `Catalog Error: Table with name test does not exist` — i.e. the table was not recovered from storage. This is a storage/WAL-recovery path that is not touched by this PR (which only adds avg/approx_quantile overloads for nanosecond temporal types in `avg.cpp` / `approximate_quantile.cpp`). The test passes locally on the exact commit (60 assertions, all green), including under repeated runs; the failure is a CI-environment flake that also failed all 4 CI retries (consistent with a transient runner state issue). Re-triggering CI.
- alitrack: Re-running: the only failure in this run (40731649872) is `regression / Bench IMDB`, which failed with `The self-hosted runner lost communication with the server` — a self-hosted runner disconnection (infrastructure), not a test failure or code issue. The previous run's single failure (the `reclaim_space` storage-restart test) did not recur. All functional test jobs — including every avg/temporal/timestamp/date regression — pass in both runs.

#### Changed functions (from changes.py)
- duckdb::(anonymous)::TimestampNSAverageOperation::Combine(const STATE &, STATE &, AggregateInputData &) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::RepeatedCombine(const STATE &, STATE &, AggregateInputData &, idx_t) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::ValidateTimeNSAverageStates(const_data_ptr_t, idx_t, idx_t) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::Finalize(STATE &, T &, AggregateFinalizeData &) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::ConstantOperation(STATE &, const INPUT_TYPE &, AggregateUnaryInput &, idx_t) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::AddInfinities(STATE &, uint64_t) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::Operation(STATE &, const INPUT_TYPE &, AggregateUnaryInput &) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimeNSAverageStateLayout(AggregateLayoutInput &) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::GetInfinity(int64_t) (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::BOTH_INFINITIES (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::INFINITE_COUNT (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::NEGATIVE_INFINITY (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::(anonymous)::TimestampNSAverageOperation::POSITIVE_INFINITY (private); reached from the public API through: duckdb::AvgFun::GetFunctions()
- duckdb::AvgFun::GetFunctions() (public)
- duckdb::ApproxQuantileFun::GetFunctions() (public)

#### Diff of the library source (before -> after)
```diff
diff --git a/extension/core_functions/aggregate/algebraic/avg.cpp b/extension/core_functions/aggregate/algebraic/avg.cpp
index a1e1e11431a..527a1e8e047 100644
--- a/extension/core_functions/aggregate/algebraic/avg.cpp
+++ b/extension/core_functions/aggregate/algebraic/avg.cpp
@@ -229,6 +229,92 @@ struct TimestampAverageOperation : public DiscreteAverageOperation {
 	}
 };
 
+//! The average of timestamps in nanosecond resolution - mirrors TimestampAverageOperation, but
+//! interprets the state value as a nanosecond timestamp so infinity is the ns infinity
+template <class NS_TIMESTAMP>
+struct TimestampNSAverageOperation : public DiscreteAverageOperation {
+	static constexpr uint64_t INFINITE_COUNT = NumericLimits<uint64_t>::Maximum();
+	static constexpr uint64_t POSITIVE_INFINITY = 1;
+	static constexpr uint64_t NEGATIVE_INFINITY = 2;
+	static constexpr uint64_t BOTH_INFINITIES = POSITIVE_INFINITY | NEGATIVE_INFINITY;
+
+	template <class STATE>
+	static void AddInfinities(STATE &state, uint64_t infinities) {
+		if (state.count != INFINITE_COUNT) {
+			state.count = INFINITE_COUNT;
+			state.value = hugeint_t(0);
+		}
+		state.value.lower |= infinities;
+	}
+
+	static uint64_t GetInfinity(int64_t input) {
+		return input > 0 ? POSITIVE_INFINITY : NEGATIVE_INFINITY;
+	}
+
+	template <class STATE, class OP>
+	static void Combine(const STATE &source, STATE &target, AggregateInputData &) {
+		if (source.count == INFINITE_COUNT) {
+			AddInfinities(target, source.value.lower);
+		} else if (source.count != 0 && target.count != INFINITE_COUNT) {
+			if (target.count == 0) {
+				// an empty target holds no sum
+				target.value = hugeint_t(0);
+			}
+			if (!TryAddOperator::Operation(target.count, source.count, target.count) ||
+			    target.count == INFINITE_COUNT) {
+				throw OutOfRangeException("Overflow in aggregate state combine");
+			}
+			CombineSumStateValue(target.value, source.value);
+		}
+	}
+
+	template <class STATE, class OP>
+	static void RepeatedCombine(const STATE &source, STATE &target, AggregateInputData &input, idx_t count) {
+		if (source.count == INFINITE_COUNT) {
+			if (count > 0) {
+				AddInfinities(target, source.value.lower);
+			}
+		} else if (target.count != INFINITE_COUNT) {
+			DiscreteAverageOperation::RepeatedCombine<STATE, OP>(source, target, input, count);
+			if (target.count == INFINITE_COUNT) {
+				throw OutOfRangeException("Overflow in repeated aggregate state combine");
+			}
+		}
+	}
+
+	template <class INPUT_TYPE, class STATE, class OP>
+	static void Operation(STATE &state, const INPUT_TYPE &input, AggregateUnaryInput &unary_input) {
+		if (DUCKDB_UNLIKELY(!NS_TIMESTAMP(input).IsFinite())) {
+			AddInfinities(state, GetInfinity(input));
+		} else if (state.count != INFINITE_COUNT) {
+			DiscreteAverageOperation::Operation<INPUT_TYPE, STATE, OP>(state, input, unary_input);
+		}
+	}
+
+	template <class INPUT_TYPE, class STATE, class OP>
+	static void ConstantOperation(STATE &state, const INPUT_TYPE &input, AggregateUnaryInput &unary_input,
+	                              idx_t count) {
+		if (DUCKDB_UNLIKELY(!NS_TIMESTAMP(input).IsFinite())) {
+			AddInfinities(state, GetInfinity(input));
+		} else if (state.count != INFINITE_COUNT) {
+			DiscreteAverageOperation::ConstantOperation<INPUT_TYPE, STATE, OP>(state, input, unary_input, count);
+		}
+	}
+
+	template <class T, class STATE>
+	static void Finalize(STATE &state, T &target, AggregateFinalizeData &finalize_data) {
+		if (state.count != INFINITE_COUNT) {
+			DiscreteAverageOperation::Finalize<T, STATE>(state, target, finalize_data);
+		} else if (state.value == hugeint_t(POSITIVE_INFINITY)) {
+			target = NS_TIMESTAMP::infinity().value;
+		} else if (state.value == hugeint_t(NEGATIVE_INFINITY)) {
+			target = NS_TIMESTAMP::ninfinity().value;
+		} else {
+			finalize_data.ReturnNull();
+		}
+	}
+};
+
 //! A state with the maximum count holds only infinities, reject imported ones that hold other values
 void ValidateTimestampAverageStates(const_data_ptr_t states, idx_t count, idx_t stride) {
 	for (idx_t i = 0; i < count; i++) {
@@ -271,6 +357,27 @@ AggregateStateLayout TimeAverageStateLayout(AggregateLayoutInput &input) {
 	return layout;
 }
 
+//! The average of TIME_NS values is within a day - reject imported states that average outside of it
+void ValidateTimeNSAverageStates(const_data_ptr_t states, idx_t count, idx_t stride) {
+	for (idx_t i = 0; i < count; i++) {
+		const auto state = Load<AvgState<hugeint_t>>(states + i * stride);
+		if (state.count == 0) {
+			continue;
+		}
+		const auto max_value = hugeint_t(0, state.count) * hugeint_t(Interval::NANOS_PER_DAY);
+		if (state.value < 0 || state.value > max_value) {
+			throw InvalidInputException("Invalid avg state - the average of %s over %llu values is not a valid time",
+			                            state.value.ToString(), state.count);
+		}
+	}
+}
+
+AggregateStateLayout TimeNSAverageStateLayout(AggregateLayoutInput &input) {
+	auto layout = AggregateFunction::StructStateLayout<AvgState<hugeint_t>>(input);
+	layout.validate_state = ValidateTimeNSAverageStates;
+	return layout;
+}
+
 struct HugeintAverageOperation : public BaseSumOperation<AverageSetOperation, HugeintAdd> {
 	template <class STATE, class OP>
 	static void RepeatedCombine(const STATE &source, STATE &target, AggregateInputData &input, idx_t count) {
@@ -488,6 +595,27 @@ AggregateFunctionSet AvgFun::GetFunctions() {
 	time_tz_avg.SetStructStateExport(TimeAverageStateLayout);
 	avg.AddFunction(time_tz_avg);
 
+	auto timestamp_ns_avg = AggregateFunction::UnaryAggregate<AvgState<hugeint_t>, int64_t, int64_t,
+	                                                          TimestampNSAverageOperation<timestamp_ns_t>>(
+	    LogicalType::TIMESTAMP_NS, LogicalType::TIMESTAMP_NS);
+	timestamp_ns_avg.GetSignature().GetParameter(0).SetName("x");
+	timestamp_ns_avg.SetStructStateExport(TimestampAverageStateLayout);
+	avg.AddFunction(timestamp_ns_avg);
+
+	auto timestamp_tz_ns_avg = AggregateFunction::UnaryAggregate<AvgState<hugeint_t>, int64_t, int64_t,
+	                                                             TimestampNSAverageOperation<timestamp_tz_ns_t>>(
+	    LogicalType::TIMESTAMP_TZ_NS, LogicalType::TIMESTAMP_TZ_NS);
+	timestamp_tz_ns_avg.GetSignature().GetParameter(0).SetName("x");
+	timestamp_tz_ns_avg.SetStructStateExport(TimestampAverageStateLayout);
+	avg.AddFunction(timestamp_tz_ns_avg);
+
+	auto time_ns_avg =
+	    AggregateFunction::UnaryAggregate<AvgState<hugeint_t>, int64_t, int64_t, DiscreteAverageOperation>(
+	        LogicalType::TIME_NS, LogicalType::TIME_NS);
+	time_ns_avg.GetSignature().GetParameter(0).SetName("x");
+	time_ns_avg.SetStructStateExport(TimeNSAverageStateLayout);
+	avg.AddFunction(time_ns_avg);
+
 	return avg;
 }
diff --git a/extension/core_functions/aggregate/holistic/approximate_quantile.cpp b/extension/core_functions/aggregate/holistic/approximate_quantile.cpp
index c70f3b4a891..4c3ea0fdd06 100644
--- a/extension/core_functions/aggregate/holistic/approximate_quantile.cpp
+++ b/extension/core_functions/aggregate/holistic/approximate_quantile.cpp
@@ -673,9 +673,12 @@ AggregateFunctionSet ApproxQuantileFun::GetFunctions() {
 
 	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::DATE));
 	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIME));
+	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIME_NS));
 	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIME_TZ));
 	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIMESTAMP));
+	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIMESTAMP_NS));
 	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIMESTAMP_TZ));
+	approx_quantile.AddFunction(GetApproximateQuantileAggregate(LogicalType::TIMESTAMP_TZ_NS));
 
 	// List variants
 	approx_quantile.AddFunction(GetApproxQuantileDecimalList());
```

## Clusters of PR #27903 to label

### 27903-C1: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 4 program(s): gen_25.cpp, gen_28.cpp, gen_30.cpp, gen_33.cpp
- First difference (old -> new): `TIMESTAMP` -> `TIMESTAMP_NS`
- Old version: output: avg(ts)	 | TIMESTAMP	 | [ Rows: 1] | 2020-01-01 00:00:00
- New version: output: avg(ts)	 | TIMESTAMP_NS	 | [ Rows: 1] | 2020-01-01 00:00:00.000000001

Representative program `gen_25.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT avg(ts) FROM (VALUES ('2020-01-01 00:00:00.000000000'::TIMESTAMP_NS), ('2020-01-01 00:00:00.000000002'::TIMESTAMP_NS)) tbl(ts);");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C2: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 3 program(s): gen_24.cpp, gen_32.cpp, gen_37.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'avg(` -> `avg(t)`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'avg(TIME_NS)'. You might need to add explicit type casts. | Cand
- New version: output: avg(t)	 | TIME_NS	 | [ Rows: 1] | 10:00:00.000000001

Representative program `gen_24.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT avg(t) FROM (VALUES ('10:00:00.000000000'::TIME_NS), ('10:00:00.000000002'::TIME_NS)) tbl(t);");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C3: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 3 program(s): gen_26.cpp, gen_31.cpp, gen_39.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'avg(` -> `avg(tstz)`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'avg(TIMESTAMPTZ_NS)'. You might need to add explicit type casts.
- New version: output: avg(tstz)	 | TIMESTAMPTZ_NS	 | [ Rows: 1] | 2020-01-01 00:00:00.000000001+00

Representative program `gen_26.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT avg(tstz) FROM (VALUES (TIMESTAMPTZ_NS '2020-01-01 00:00:00.000000000+00'), (TIMESTAMPTZ_NS '2020-01-01 00:00:00.000000002+00')) tbl(tstz);");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C4: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 1 program(s): gen_22.cpp
- First difference (old -> new): `ts	TIMESTAMP_NS	2026-10-26 09:30:15.123456789	2026-10-26 09:30:15.123456789	1	20` -> `ts	TIMESTAMP_NS	2026-10-26 09:30:15.123456789	2026-10-26 09:30:15.123456789	1	20`
- Old version: output: column_name	column_type	min	max	approx_unique	avg	std	q25	q50	q75	count	null_percentage	 | VARCHAR	VARCHAR	VARCHAR	VARCHAR	BIGINT	VARCHAR	"N
- New version: output: column_name	column_type	min	max	approx_unique	avg	std	q25	q50	q75	count	null_percentage	 | VARCHAR	VARCHAR	VARCHAR	VARCHAR	BIGINT	VARCHAR	"N

Representative program `gen_22.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SUMMARIZE SELECT '2026-10-26 09:30:15.123456789'::TIMESTAMP_NS AS ts;");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C5: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 1 program(s): gen_27.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'appr` -> `approx_quantile(t, 0.5)`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'approx_quantile(TIME_NS, DECIMAL(2,1))'. You might need to add e
- New version: output: approx_quantile(t, 0.5)	 | TIME_NS	 | [ Rows: 1] | 12:30:00.555555555

Representative program `gen_27.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT approx_quantile(t, 0.5) FROM (VALUES ('12:00:00.123456789'::TIME_NS), ('13:00:00.987654321'::TIME_NS)) tbl(t);");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C6: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 1 program(s): gen_29.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'appr` -> `approx_quantile(tstz, 0.5)`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'approx_quantile(TIMESTAMPTZ_NS, DECIMAL(2,1))'. You might need t
- New version: output: approx_quantile(tstz, 0.5)	 | TIMESTAMPTZ_NS	 | [ Rows: 1] | 2026-01-02 00:30:00.555555584+00

Representative program `gen_29.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT approx_quantile(tstz, 0.5) FROM (VALUES (TIMESTAMPTZ_NS '2026-01-01 12:00:00.123456789+00'), (TIMESTAMPTZ_NS '2026-01-02 13:00:00.987654321+00')) tbl(tstz);");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C7: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 1 program(s): gen_34.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'avg(` -> `grp	avg(t)`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'avg(TIME_NS)'. You might need to add explicit type casts. | Cand
- New version: output: grp	avg(t)	 | INTEGER	TIME_NS	 | [ Rows: 1] | 1	10:00:00.123456791

Representative program `gen_34.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT grp, avg(t) FROM (VALUES (1, '10:00:00.123456789'::TIME_NS), (1, '10:00:00.123456793'::TIME_NS)) tbl(grp, t) GROUP BY grp ORDER BY grp;");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C8: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 1 program(s): gen_35.cpp
- First difference (old -> new): `INTEGER	TIMESTAMP` -> `INTEGER	TIMESTAMP_NS`
- Old version: output: grp	avg(ts)	 | INTEGER	TIMESTAMP	 | [ Rows: 1] | 1	2020-01-01 10:00:00.123457
- New version: output: grp	avg(ts)	 | INTEGER	TIMESTAMP_NS	 | [ Rows: 1] | 1	2020-01-01 10:00:00.123456791

Representative program `gen_35.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SELECT grp, avg(ts) FROM (VALUES (1, '2020-01-01 10:00:00.123456789'::TIMESTAMP_NS), (1, '2020-01-01 10:00:00.123456793'::TIMESTAMP_NS)) tbl(grp, ts) GROUP BY grp ORDER BY grp;");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 27903-C9: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- Changed library files: extension/core_functions/aggregate/algebraic/avg.cpp, extension/core_functions/aggregate/holistic/approximate_quantile.cpp
- Cluster: output_diff, 1 program(s): gen_36.cpp
- First difference (old -> new): `ts	TIMESTAMP_NS	2026-01-01 12:00:00.123456789	2026-01-01 12:00:00.123456789	1	20` -> `ts	TIMESTAMP_NS	2026-01-01 12:00:00.123456789	2026-01-01 12:00:00.123456789	1	20`
- Old version: output: column_name	column_type	min	max	approx_unique	avg	std	q25	q50	q75	count	null_percentage	 | VARCHAR	VARCHAR	VARCHAR	VARCHAR	BIGINT	VARCHAR	"N
- New version: output: column_name	column_type	min	max	approx_unique	avg	std	q25	q50	q75	count	null_percentage	 | VARCHAR	VARCHAR	VARCHAR	VARCHAR	BIGINT	VARCHAR	"N

Representative program `gen_36.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto res = con.Query("SUMMARIZE SELECT '12:00:00.123456789'::TIME_NS AS t, '2026-01-01 12:00:00.123456789'::TIMESTAMP_NS AS ts, TIMESTAMPTZ_NS '2026-01-01 12:00:00.123456789+00' AS tstz;");
        if (res->HasError()) {
            std::cout << "Error: " << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

---

- PR: https://github.com/duckdb/duckdb/pull/28563

### Pull request #28563: Fix #28562: contains(list_column, '') returns true for lists that do not contain the

#### Description
#### Fixes #28562

##### Root Cause Analysis
- **File:** `src/optimizer/rule/empty_needle_removal.cpp`
- **Function:** `EmptyNeedleRemovalRule::Apply`
- **Lines:** The optimisation rewrites `contains(<non‑string>, '')` to a constant `TRUE` because it only checks the return type (`BOOLEAN`) and the needle type, but **does not verify the type of the first argument**. This violates the invariant that optimisation rules must preserve semantics for all overloads.

##### Surgical Solution & Edge‑Case Safety
The fix inserts a guard that ensures the first argument is of type `VARCHAR` before applying the empty‑needle rewrite. If the first argument is not a string (e.g., `LIST<VARCHAR>`), the rule aborts, leaving the original expression untouched. This restores correct behaviour for `contains(list, '')` while keeping the optimisation for genuine string overloads.

##### Verification
- Run the DuckDB test suite to ensure no regressions: `make test`.
- Add a new test case (if not already present) that checks `SELECT contains(["a", ""], '')` returns `false` (or `null` for a null list) and that the optimizer does not replace it with a constant.
- Verify that existing string‑optimisation tests still pass.

---
*No other files are modified.*

#### Commit message
#### Fixes #28562

##### Root Cause Analysis
- **File:** `src/optimizer/rule/empty_needle_removal.cpp`
- **Function:** `EmptyNeedleRemovalRule::Apply`
- **Lines:** The optimisation rewrites `contains(<non‑string>, '')` to a
constant `TRUE` because it only checks the return type (`BOOLEAN`) and
the needle type, but **does not verify the type of the first argument**.
This violates the invariant that optimisation rules must preserve
semantics for all overloads.

##### Surgical Solution & Edge‑Case Safety
The fix inserts a guard that ensures the first argument is of type
`VARCHAR` before applying the empty‑needle rewrite. If the first
argument is not a string (e.g., `LIST<VARCHAR>`), the rule aborts,
leaving the original expression untouched. This restores correct
behaviour for `contains(list, '')` while keeping the optimisation for
genuine string overloads.

##### Verification
- Run the DuckDB test suite to ensure no regressions: `make test`.
- Add a new test case (if not already present) that checks `SELECT
contains(["a", ""], '')` returns `false` (or `null` for a null list) and
that the optimizer does not replace it with a constant.
- Verify that existing string‑optimisation tests still pass.

---
*No other files are modified.*

#### Linked issue #28562: contains(list_column, '') returns true for lists that do not contain the empty string
##### What happens?

`contains(l, '')` on a `VARCHAR[]` column returns true for every non-NULL list, even when the list doesn't contain an empty string. `list_contains(l, '')` gives the right answer, and so does `contains` with `SET disabled_optimizers = 'expression_rewriter'`.

I think the cause is `EmptyNeedleRemovalRule` in `src/optimizer/rule/empty_needle_removal.cpp`. It matches `contains` by name and folds an empty needle to true, which is only valid for the string overload. It checks that the needle is a VARCHAR but not the first argument. I also saw it with a struct as the first argument.

##### To Reproduce

```sql
CREATE TABLE t(l VARCHAR[]);
INSERT INTO t VALUES (['a','b']), (['']), (NULL), ([]);

SELECT l, contains(l, '') FROM t;
-- [a, b]  true    expected false
-- ['']    true
-- NULL    NULL
-- []      true    expected false

SET disabled_optimizers = 'expression_rewriter';
SELECT l, contains(l, '') FROM t;
-- [a, b]  false
-- ['']    true
-- NULL    NULL
-- []      false
```

##### OS:

Linux x86_64 (WSL2)

##### DuckDB Version:

2.0.0 (d54cbbe3df); also reproduced on a build of main at d4eea3f208 (2026-11-06)

##### DuckDB Client:

Python and CLI

##### Hardware:

_No response_

##### Full Name:

Prabhnoor

##### Affiliation:

IIT Guwahati

##### Did you include all relevant configuration (e.g., CPU architecture, Linux distribution) to reproduce the issue?

- [x] Yes, I have

##### Did you include all code required to reproduce the issue?

- [x] Yes, I have

##### Did you include all relevant data sets for reproducing the issue?

Yes

#### Discussion before merge
- Mytherin: Thanks - but this feels like it is touching a lot more than the PR suggests
- zaidrain06: Good catch @Mytherin — this branch was accidentally created on top of my local `#28554` branch instead of `main`.

I have reset the branch cleanly onto `main` (`e0ec1448`), so the diff now only touches `src/optimizer/rule/empty_needle_removal.cpp` (+4 lines guarding `input_expr.GetReturnType().InternalType() != PhysicalType::VARCHAR`) and the regression test in `test/sql/optimizer/expression/test_empty_needle_dead_branch.test`.
- Mytherin: Thanks
- zaidrain06: Hi @Mytherin, apologies for the noise — the branch is back at the exact commit you reviewed (`e0ec144`), and I've marked the PR ready for review again. Could you approve the pending CI workflow run and re-enable auto-merge when you get a chance?
- zaidrain06: Thanks @Mytherin! It looks like auto-merge is only blocked by a single unrelated flake in `Main #54180` -> `Vector Sizes` (`test/sql/join/hash_join/hash_join_dict_surviving_computed_build.test`). Could you trigger "Re-run failed jobs" on that run so I don't reset auto-merge with a push?

#### Changed functions (from changes.py)
- duckdb::EmptyNeedleRemovalRule::Apply(LogicalOperator &, vector<reference<Expression>> &, bool &, bool) (public)

#### Diff of the library source (before -> after)
```diff
diff --git a/src/optimizer/rule/empty_needle_removal.cpp b/src/optimizer/rule/empty_needle_removal.cpp
index c7e606f9642..3e62c251f64 100644
--- a/src/optimizer/rule/empty_needle_removal.cpp
+++ b/src/optimizer/rule/empty_needle_removal.cpp
@@ -50,6 +50,10 @@ unique_ptr<Expression> EmptyNeedleRemovalRule::Apply(LogicalOperator &op, vector
 	if (root.Function().GetName() == "||") {
 		return TryRemoveEmptyStringConcat(GetContext(), root);
 	}
+	auto &input_expr = bindings[1].get();
+	if (input_expr.GetReturnType().InternalType() != PhysicalType::VARCHAR) {
+		return nullptr;
+	}
 	auto &prefix_expr = bindings[2].get();
 
 	// the constant_expr is a scalar expression that we have to fold
```

## Clusters of PR #28563 to label

### 28563-C1: PR #28563, Fix #28562: contains(list_column, '') returns true for lists that do not contain the

- Changed library files: src/optimizer/rule/empty_needle_removal.cpp
- Cluster: output_diff, 2 program(s): gen_21.cpp, gen_31.cpp
- First difference (old -> new): `[]	true` -> `[]	false`
- Old version: output: l	contains(l, '')	 | VARCHAR[]	BOOLEAN	 | [ Rows: 4] | []	true | ['']	true | [a, b]	true | NULL	NULL
- New version: output: l	contains(l, '')	 | VARCHAR[]	BOOLEAN	 | [ Rows: 4] | []	false | ['']	true | [a, b]	false | NULL	NULL

Representative program `gen_21.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
  try {
    duckdb::DuckDB db(nullptr);
    duckdb::Connection con(db);
    auto res1 = con.Query("CREATE TABLE t(l VARCHAR[]);");
    if (res1->HasError()) { std::cout << res1->GetError() << "\n"; return 0; }
    auto res2 = con.Query("INSERT INTO t VALUES (['a','b']), (['']), (NULL), ([]);");
    if (res2->HasError()) { std::cout << res2->GetError() << "\n"; return 0; }
    auto res3 = con.Query("SELECT l, contains(l, '') FROM t ORDER BY 1 NULLS LAST;");
    if (res3->HasError()) {
      std::cout << res3->GetError() << "\n";
    } else {
      std::cout << res3->ToString();
    }
  } catch (const std::exception &e) {
    std::cout << "Exception: " << e.what() << "\n";
  }
  return 0;
}
```

### 28563-C2: PR #28563, Fix #28562: contains(list_column, '') returns true for lists that do not contain the

- Changed library files: src/optimizer/rule/empty_needle_removal.cpp
- Cluster: output_diff, 1 program(s): gen_25.cpp
- First difference (old -> new): `{a=1}	true` -> `{a=1}	false`
- Old version: output: m	contains(m, '')	 | MAP(VARCHAR, INTEGER)	BOOLEAN	 | [ Rows: 2] | {a=1}	true | NULL	NULL
- New version: output: m	contains(m, '')	 | MAP(VARCHAR, INTEGER)	BOOLEAN	 | [ Rows: 2] | {a=1}	false | NULL	NULL

Representative program `gen_25.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
  try {
    duckdb::DuckDB db(nullptr);
    duckdb::Connection con(db);
    auto res1 = con.Query("CREATE TABLE t(m MAP(VARCHAR, INTEGER));");
    if (res1->HasError()) { std::cout << res1->GetError() << "\n"; return 0; }
    auto res2 = con.Query("INSERT INTO t VALUES (MAP {'a': 1}), (NULL);");
    if (res2->HasError()) { std::cout << res2->GetError() << "\n"; return 0; }
    auto res3 = con.Query("SELECT m, contains(m, '') FROM t ORDER BY 1 NULLS LAST;");
    if (res3->HasError()) {
      std::cout << res3->GetError() << "\n";
    } else {
      std::cout << res3->ToString();
    }
  } catch (const std::exception &e) {
    std::cout << "Exception: " << e.what() << "\n";
  }
  return 0;
}
```

### 28563-C3: PR #28563, Fix #28562: contains(list_column, '') returns true for lists that do not contain the

- Changed library files: src/optimizer/rule/empty_needle_removal.cpp
- Cluster: output_diff, 1 program(s): gen_33.cpp
- First difference (old -> new): `physical_plan	╭─ Projection ────────────────────────────╮` -> `physical_plan	╭─ Projection ──────────────────╮`
- Old version: output: explain_key	explain_value	 | VARCHAR	VARCHAR	 | [ Rows: 1] | physical_plan	╭─ Projection ────────────────────────────╮ | │ Projections: l,  
- New version: output: explain_key	explain_value	 | VARCHAR	VARCHAR	 | [ Rows: 1] | physical_plan	╭─ Projection ──────────────────╮ | │ Projections: l,            

Representative program `gen_33.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
  try {
    duckdb::DuckDB db(nullptr);
    duckdb::Connection con(db);
    auto res1 = con.Query("CREATE TABLE t(l VARCHAR[]);");
    if (res1->HasError()) { std::cout << res1->GetError() << "\n"; return 0; }
    auto res2 = con.Query("EXPLAIN SELECT l, contains(l, '') FROM t;");
    if (res2->HasError()) {
      std::cout << res2->GetError() << "\n";
    } else {
      std::cout << res2->ToString();
    }
  } catch (const std::exception &e) {
    std::cout << "Exception: " << e.what() << "\n";
  }
  return 0;
}
```

### 28563-C4: PR #28563, Fix #28562: contains(list_column, '') returns true for lists that do not contain the

- Changed library files: src/optimizer/rule/empty_needle_removal.cpp
- Cluster: output_diff, 1 program(s): gen_35.cpp
- First difference (old -> new): `[b, c]	true` -> `[b, c]	false`
- Old version: output: a	contains(a, '')	 | VARCHAR[2]	BOOLEAN	 | [ Rows: 3] | [a, '']	true | [b, c]	true | NULL	NULL
- New version: output: a	contains(a, '')	 | VARCHAR[2]	BOOLEAN	 | [ Rows: 3] | [a, '']	true | [b, c]	false | NULL	NULL

Representative program `gen_35.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
  try {
    duckdb::DuckDB db(nullptr);
    duckdb::Connection con(db);
    auto res1 = con.Query("CREATE TABLE t(a VARCHAR[2]);");
    if (res1->HasError()) { std::cout << res1->GetError() << "\n"; return 0; }
    auto res2 = con.Query("INSERT INTO t VALUES (['a', '']), (['b', 'c']), (NULL);");
    if (res2->HasError()) { std::cout << res2->GetError() << "\n"; return 0; }
    auto res3 = con.Query("SELECT a, contains(a, '') FROM t ORDER BY 1 NULLS LAST;");
    if (res3->HasError()) {
      std::cout << res3->GetError() << "\n";
    } else {
      std::cout << res3->ToString();
    }
  } catch (const std::exception &e) {
    std::cout << "Exception: " << e.what() << "\n";
  }
  return 0;
}
```

---

- PR: https://github.com/duckdb/duckdb/pull/28645

### Pull request #28645: fix(join-condition): keep the same execution order as written

#### Description
Since 9c2cb27 (#20327), join predicates that reference both sides
without splitting into a left and right side (e.g. a + b < 1) are combined
by JoinCondition::CreateExpression as AND(expression, condition), which
reverses the written order. A guard like a + b < 1 can then run after
get_bit and let it throw.

Build AND(condition, expression) so the conjuncts keep the written order.

Fixes #28628

#### Commit message
Since 9c2cb27 (#20327), join predicates that reference both sides
without splitting into a left and right side (e.g. a + b < 1) are
combined
by JoinCondition::CreateExpression as AND(expression, condition), which
reverses the written order. A guard like a + b < 1 can then run after
get_bit and let it throw.

Build AND(condition, expression) so the conjuncts keep the written
order.

Fixes #28628

#### Linked issue #28628: v2.1.0-dev93122: Potential bug with order of execution
##### What happens?

This is a followup to #26098. I noticed this query still fails with latest main, but it passes with 1.5.6. It's again the order of evaluation that's causing issues. Is the order of execution something that we could expect?

##### To Reproduce

```sql
SELECT * FROM (VALUES (0)) x(a), (VALUES (1)) y(b)
WHERE a + b < 1 AND get_bit('1'::BIT, a + b) = 1;
-- Out of Range Error: bit index 1 out of valid range (0..0)
```

git bisect points to 9c2cb272e42 (#20327).

##### OS:

mac arm

##### DuckDB Version:

DuckDB v2.1.0-dev93122 (Development Version, ec6b0234a3)

##### DuckDB Client:

cli

##### Hardware:

_No response_

##### Full Name:

Gishor Sivanrupan

##### Affiliation:

Exaforce

##### Did you include all relevant configuration (e.g., CPU architecture, Linux distribution) to reproduce the issue?

- [x] Yes, I have

##### Did you include all code required to reproduce the issue?

- [x] Yes, I have

##### Did you include all relevant data sets for reproducing the issue?

Not applicable - the reproduction does not require a data set

#### Discussion before merge
- Mytherin: Thanks!

#### Changed functions (from changes.py)
- duckdb::JoinCondition::CreateExpression(vector<JoinCondition>) (public)

#### Diff of the library source (before -> after)
```diff
diff --git a/src/planner/joinside.cpp b/src/planner/joinside.cpp
index 85f29780394..ab186885238 100644
--- a/src/planner/joinside.cpp
+++ b/src/planner/joinside.cpp
@@ -44,8 +44,8 @@ unique_ptr<Expression> JoinCondition::CreateExpression(vector<JoinCondition> con
 		if (!result) {
 			result = std::move(expr);
 		} else {
-			auto conj = make_uniq<BoundConjunctionExpression>(ExpressionType::CONJUNCTION_AND, std::move(expr),
-			                                                  std::move(result));
+			auto conj = make_uniq<BoundConjunctionExpression>(ExpressionType::CONJUNCTION_AND, std::move(result),
+			                                                  std::move(expr));
 			result = std::move(conj);
 		}
 	}
```

## Clusters of PR #28645 to label

### 28645-C1: PR #28645, fix(join-condition): keep the same execution order as written

- Changed library files: src/planner/joinside.cpp
- Cluster: output_diff, 1 program(s): gen_01.cpp
- First difference (old -> new): `Error: Out of Range Error: bit index 1 out of valid range (0..0)` -> `Success rows: 0`
- Old version: output: Error: Out of Range Error: bit index 1 out of valid range (0..0)
- New version: output: Success rows: 0

Representative program `gen_01.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT * FROM (VALUES (0)) x(a), (VALUES (1)) y(b) WHERE a + b < 1 AND get_bit('1'::BIT, a + b) = 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Success rows: " << result->RowCount() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

---

- PR: https://github.com/duckdb/duckdb/pull/28672

### Pull request #28672: Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

#### Description
Since `AT TIME ZONE` on a `TIMESTAMP_NS` returns a `TIMESTAMPTZ_NS`, comparing the result with a `TIMESTAMPTZ` fails to bind, while `TIMESTAMP_NS` and `TIMESTAMP` compare fine:

```sql
SELECT (TIMESTAMP_NS '2026-10-12 12:34:56.123456789' AT TIME ZONE 'UTC') < now();
-- Binder Error: Cannot compare values of type TIMESTAMPTZ_NS and type TIMESTAMP WITH TIME ZONE - an explicit cast is required
```

The same happens for `BETWEEN`, `COALESCE`, `IN` and list literals that mix the two. They combine the types through an implicit cast in one direction, and `CastRules::ImplicitCast` has no rule for a `TIMESTAMP_TZ` source, so neither direction is allowed.

This allows `TIMESTAMP_TZ` to `TIMESTAMP_TZ_NS`, as `TIMESTAMP` already casts implicitly to `TIMESTAMP_NS`, so the microsecond side is cast up. On #28039 the different ranges of the two types came up as the reason against this cast. `TIMESTAMP` and `TIMESTAMP_NS` differ in the same way, and a `TIMESTAMPTZ` outside the nanosecond range now fails with the same "Could not convert Timestamp to higher precision" that a `TIMESTAMP` gets today. The cast also lets a `TIMESTAMPTZ` argument bind to an overload that only takes `TIMESTAMPTZ_NS`, such as a `date_diff` that mixes the two.

If that is acceptable, as a v2.0 regression, could this get the `backport v2.0-cyanoptera` label?

#### Commit message
Since `AT TIME ZONE` on a `TIMESTAMP_NS` returns a `TIMESTAMPTZ_NS`,
comparing the result with a `TIMESTAMPTZ` fails to bind, while
`TIMESTAMP_NS` and `TIMESTAMP` compare fine:

```sql
SELECT (TIMESTAMP_NS '2026-10-12 12:34:56.123456789' AT TIME ZONE 'UTC') < now();
-- Binder Error: Cannot compare values of type TIMESTAMPTZ_NS and type TIMESTAMP WITH TIME ZONE - an explicit cast is required
```

The same happens for `BETWEEN`, `COALESCE`, `IN` and list literals that
mix the two. They combine the types through an implicit cast in one
direction, and `CastRules::ImplicitCast` has no rule for a
`TIMESTAMP_TZ` source, so neither direction is allowed.

This allows `TIMESTAMP_TZ` to `TIMESTAMP_TZ_NS`, as `TIMESTAMP` already
casts implicitly to `TIMESTAMP_NS`, so the microsecond side is cast up.
On #28039 the different ranges of the two types came up as the reason
against this cast. `TIMESTAMP` and `TIMESTAMP_NS` differ in the same
way, and a `TIMESTAMPTZ` outside the nanosecond range now fails with the
same "Could not convert Timestamp to higher precision" that a
`TIMESTAMP` gets today. The cast also lets a `TIMESTAMPTZ` argument bind
to an overload that only takes `TIMESTAMPTZ_NS`, such as a `date_diff`
that mixes the two.

If that is acceptable, as a v2.0 regression, could this get the
`backport v2.0-cyanoptera` label?

#### Discussion before merge
- Mytherin: Thanks!

#### Changed functions (from changes.py)
- duckdb::ImplicitCastTimestampTz(const LogicalType &) (private); reached from the public API through: duckdb::CastRules::ImplicitCast(const LogicalType &, const LogicalType &)
- duckdb::CastRules::ImplicitCast(const LogicalType &, const LogicalType &) (public)

#### Diff of the library source (before -> after)
```diff
diff --git a/src/function/cast_rules.cpp b/src/function/cast_rules.cpp
index f907d99f359..2c5dd2da703 100644
--- a/src/function/cast_rules.cpp
+++ b/src/function/cast_rules.cpp
@@ -300,6 +300,16 @@ static int64_t ImplicitCastTimestamp(const LogicalType &to) {
 	}
 }
 
+static int64_t ImplicitCastTimestampTz(const LogicalType &to) {
+	switch (to.id()) {
+	case LogicalTypeId::TIMESTAMP_TZ_NS:
+		// like TIMESTAMP to TIMESTAMP_NS: a TIMESTAMPTZ combines with a TIMESTAMPTZ_NS at nanosecond precision
+		return TargetTypeCost(to);
+	default:
+		return -1;
+	}
+}
+
 static int64_t ImplicitCastBignum(const LogicalType &to) {
 	switch (to.id()) {
 	case LogicalTypeId::DOUBLE:
@@ -633,6 +643,8 @@ int64_t CastRules::ImplicitCast(const LogicalType &from, const LogicalType &to)
 		return ImplicitCastTimestampNS(to);
 	case LogicalTypeId::TIMESTAMP:
 		return ImplicitCastTimestamp(to);
+	case LogicalTypeId::TIMESTAMP_TZ:
+		return ImplicitCastTimestampTz(to);
 	case LogicalTypeId::BIGNUM:
 		return ImplicitCastBignum(to);
 	case LogicalTypeId::VARIANT:
```

## Clusters of PR #28672 to label

### 28672-C1: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_21.cpp
- First difference (old -> new): `Error: Binder Error: Cannot compare values of type TIMESTAMP WITH TIME ZONE and ` -> `Result: (CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ) < CAST('2026-10-12 12:34:`
- Old version: output: Error: Binder Error: Cannot compare values of type TIMESTAMP WITH TIME ZONE and type TIMESTAMPTZ_NS - an explicit cast is required |  | LINE
- New version: output: Result: (CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ) < CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS))	 | BOOLEAN	 | [ Rows: 1

Representative program `gen_21.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT (TIMESTAMPTZ '2026-10-12 12:34:56+00') < (TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00');");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Result: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C2: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_22.cpp
- First difference (old -> new): `Error: Binder Error: Cannot mix values of type TIMESTAMPTZ_NS and TIMESTAMP WITH` -> `Result: (CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS) BETWEEN CAST`
- Old version: output: Error: Binder Error: Cannot mix values of type TIMESTAMPTZ_NS and TIMESTAMP WITH TIME ZONE in BETWEEN clause - an explicit cast is required 
- New version: output: Result: (CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS) BETWEEN CAST('2026-10-12 12:00:00+00' AS TIMESTAMPTZ) AND CAST('2026-10-

Representative program `gen_22.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00' BETWEEN TIMESTAMPTZ '2026-10-12 12:00:00+00' AND TIMESTAMPTZ '2026-10-12 13:00:00+00';");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Result: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C3: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_23.cpp
- First difference (old -> new): `Error: Binder Error: Cannot mix values of type TIMESTAMP WITH TIME ZONE and TIME` -> `Type: typeof(COALESCE(CAST(NULL AS TIMESTAMPTZ), CAST('2026-10-12 12:34:56.12345`
- Old version: output: Error: Binder Error: Cannot mix values of type TIMESTAMP WITH TIME ZONE and TIMESTAMPTZ_NS in COALESCE operator - an explicit cast is requir
- New version: output: Type: typeof(COALESCE(CAST(NULL AS TIMESTAMPTZ), CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS)))	 | VARCHAR	 | [ Rows: 1] | TIM

Representative program `gen_23.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT typeof(COALESCE(CAST(NULL AS TIMESTAMPTZ), TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00'));");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Type: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C4: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_25.cpp
- First difference (old -> new): `Error: Binder Error: Cannot mix values of type TIMESTAMPTZ_NS and TIMESTAMP WITH` -> `Type: typeof(CASE  WHEN (true) THEN (CAST('2026-10-12 12:34:56+00' AS TIMESTAMPT`
- Old version: output: Error: Binder Error: Cannot mix values of type TIMESTAMPTZ_NS and TIMESTAMP WITH TIME ZONE in CASE expression - an explicit cast is required
- New version: output: Type: typeof(CASE  WHEN (true) THEN (CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ)) ELSE CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAM

Representative program `gen_25.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT typeof(CASE WHEN true THEN TIMESTAMPTZ '2026-10-12 12:34:56+00' ELSE TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00' END);");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Type: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C5: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_27.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'date` -> `Error: Binder Error: Trying to call function "date_diff" which is present in ext`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'date_diff(STRING_LITERAL, TIMESTAMP WITH TIME ZONE, TIMESTAMPTZ_
- New version: output: Error: Binder Error: Trying to call function "date_diff" which is present in extension "icu" - but the extension is not loaded and could not

Representative program `gen_27.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT date_diff('second', TIMESTAMPTZ '2026-10-12 12:00:00+00', TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00');");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Result: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C6: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_29.cpp
- First difference (old -> new): `Error: Binder Error: No function matches the given name and argument types 'list` -> `Type: typeof(list_value(CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ), CAST('202`
- Old version: output: Error: Binder Error: No function matches the given name and argument types 'list_value(TIMESTAMP WITH TIME ZONE, TIMESTAMPTZ_NS)'. You might
- New version: output: Type: typeof(list_value(CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ), CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS)))	 | VARCH

Representative program `gen_29.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT typeof([TIMESTAMPTZ '2026-10-12 12:34:56+00', TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00']);");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Type: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C7: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_30.cpp
- First difference (old -> new): `Error: Binder Error: Cannot combine types of TIMESTAMP WITH TIME ZONE and TIMEST` -> `Result: greatest(CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ), CAST('2026-10-12`
- Old version: output: Error: Binder Error: Cannot combine types of TIMESTAMP WITH TIME ZONE and TIMESTAMPTZ_NS - an explicit cast is required |  | LINE 1: SELECT 
- New version: output: Result: greatest(CAST('2026-10-12 12:34:56+00' AS TIMESTAMPTZ), CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS))	 | TIMESTAMPTZ_N

Representative program `gen_30.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT greatest(TIMESTAMPTZ '2026-10-12 12:34:56+00', TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00');");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Result: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28672-C8: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- Changed library files: src/function/cast_rules.cpp
- Cluster: output_diff, 1 program(s): gen_35.cpp
- First difference (old -> new): `Error: Binder Error: Cannot mix values of type TIMESTAMP WITH TIME ZONE and TIME` -> `Result: COALESCE(CAST(NULL AS TIMESTAMPTZ), CAST('2026-10-12 12:34:56.123456789+`
- Old version: output: Error: Binder Error: Cannot mix values of type TIMESTAMP WITH TIME ZONE and TIMESTAMPTZ_NS in COALESCE operator - an explicit cast is requir
- New version: output: Result: COALESCE(CAST(NULL AS TIMESTAMPTZ), CAST('2026-10-12 12:34:56.123456789+00' AS TIMESTAMPTZ_NS), CAST('2026-10-12 12:34:56+00' AS TIM

Representative program `gen_35.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT COALESCE(CAST(NULL AS TIMESTAMPTZ), TIMESTAMPTZ_NS '2026-10-12 12:34:56.123456789+00', TIMESTAMPTZ '2026-10-12 12:34:56+00');");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << "Result: " << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

---

- PR: https://github.com/duckdb/duckdb/pull/28698

### Pull request #28698: Fix wrong results and "Conflicting or cyclic column binding replacement" when a lateral join reads a CTE

#### Description
Fixes #27759. This is #28623 by Yannick Welsch (his two commits unchanged), plus one commit of extra tests.

##### The fix (from #28623)

When the right side of a dependent join is a CTE that does not use the domain, the CTE is moved above the join. Unless the join was a SINGLE join with an uncorrelated left side, decorrelation then restarted the whole join, so the left side was prepared twice. With a LIST correlation (no duplicate elimination) that adds a second `row_number()` window under the same table index, which fails with `INTERNAL Error: Conflicting or cyclic column binding replacement`. The trigger repro from #27759 goes the same way. The fix continues with the right side after moving the CTE up, which is the path the SINGLE case already used.

##### Also fixes a wrong result

The restart also gave silently wrong results for a CTE inside a nested lateral join. On main this returns `2497 3666`, while the correct answer (the same query written as a plain join) is `250 367`:

```sql
CREATE TABLE q AS SELECT i % 3 AS s, i % 4 AS k FROM range(200) t(i);
CREATE TABLE o AS SELECT i AS x, i % 3 AS g FROM range(10) t(i);
SELECT count(*), sum(n.k)
FROM o, LATERAL (SELECT * FROM (SELECT o.x) p,
                 LATERAL (WITH st(k) AS (VALUES (1), (2))
                          SELECT q.k FROM q WHERE q.k IN (SELECT k FROM st) AND q.s = o.g AND q.k < p.x)) n;
```

##### Plan impact

I compared optimized plans on main and on this branch for LATERAL, EXISTS / NOT EXISTS, IN, `> ANY`, scalar, LEFT LATERAL, LIMIT-in-LATERAL, LIST, nested and stacked-CTE queries. They match, except:
- the LIST and nested-lateral queries, which are the fixed bugs;
- two stacked independent CTEs (`WITH a AS (...), b AS (...)`). The restart used to move both CTEs above the join; now only the first one moves. `b` stays on the join's right side, but `PushDownCTE` leaves its definition free of the domain, so it is still computed once. Results and runtime were the same (about 2.05s at 20k x 2M rows).

##### Extra tests in this PR

- the nested lateral wrong-result query above
- the two stacked independent CTEs
- removed `PRAGMA enable_verification` from the new test file

Could this get the `backport v2.0-cyanoptera` label? It is a v2.0 regression.

#### Commit message
Fixes #27759. This is #28623 by Yannick Welsch (his two commits
unchanged), plus one commit of extra tests.

##### The fix (from #28623)

When the right side of a dependent join is a CTE that does not use the
domain, the CTE is moved above the join. Unless the join was a SINGLE
join with an uncorrelated left side, decorrelation then restarted the
whole join, so the left side was prepared twice. With a LIST correlation
(no duplicate elimination) that adds a second `row_number()` window
under the same table index, which fails with `INTERNAL Error:
Conflicting or cyclic column binding replacement`. The trigger repro
from #27759 goes the same way. The fix continues with the right side
after moving the CTE up, which is the path the SINGLE case already used.

##### Also fixes a wrong result

The restart also gave silently wrong results for a CTE inside a nested
lateral join. On main this returns `2497 3666`, while the correct answer
(the same query written as a plain join) is `250 367`:

```sql
CREATE TABLE q AS SELECT i % 3 AS s, i % 4 AS k FROM range(200) t(i);
CREATE TABLE o AS SELECT i AS x, i % 3 AS g FROM range(10) t(i);
SELECT count(*), sum(n.k)
FROM o, LATERAL (SELECT * FROM (SELECT o.x) p,
                 LATERAL (WITH st(k) AS (VALUES (1), (2))
                          SELECT q.k FROM q WHERE q.k IN (SELECT k FROM st) AND q.s = o.g AND q.k < p.x)) n;
```

##### Plan impact

I compared optimized plans on main and on this branch for LATERAL,
EXISTS / NOT EXISTS, IN, `> ANY`, scalar, LEFT LATERAL,
LIMIT-in-LATERAL, LIST, nested and stacked-CTE queries. They match,
except:
- the LIST and nested-lateral queries, which are the fixed bugs;
- two stacked independent CTEs (`WITH a AS (...), b AS (...)`). The
restart used to move both CTEs above the join; now only the first one
moves. `b` stays on the join's right side, but `PushDownCTE` leaves its
definition free of the domain, so it is still computed once. Results and
runtime were the same (about 2.05s at 20k x 2M rows).

#
[... truncated, 248 more characters]

#### Linked issue #27759: INTERNAL Error "Conflicting or cyclic column binding replacement" when a FOR EACH ROW trigger inserts into a table that has a BEFORE INSERT trigger (delim_join_as_cte)
##### What happens?

A FOR EACH ROW trigger whose body inserts into a second table fails with an INTERNAL error as soon as that second
table has a BEFORE INSERT ... FOR EACH STATEMENT trigger. The statement is rolled back, nothing is corrupted, and the
database stays usable, but the valid statement cannot be executed.

The error comes from the delim-join-to-CTE rewrite (new in 2.0, setting delim_join_as_cte, default true). With
SET delim_join_as_cte = false the same statements succeed and give the expected result (t=[1], u=[1], l=[1]).

It also fails with a row-level AFTER DELETE trigger, and for multi-row inserts. It still fails with every optimizer
disabled, so it is not an optimizer pass. It does NOT fail when the trigger on t is FOR EACH STATEMENT, when the
trigger on u is AFTER instead of BEFORE, or when u is inserted into directly.

Stack (assertions build, symbolised):
INTERNAL Error: Conflicting or cyclic column binding replacement for #[54.0]
  ColumnBindingReplacer::Add            src/optimizer/column_binding_replacer.cpp:83
  CreateConstructedBindingReplacements  src/planner/subquery/delim_join_cte_rewriter.cpp
  MaterializeDelimJoinAsCTE             src/planner/subquery/delim_join_cte_rewriter.cpp
  RewriteDelimJoinsToCTEs               src/planner/subquery/delim_join_cte_rewriter.cpp:2831

Related but different: #27631 (two MERGE trigger bodies, "Failed to bind column reference", goes away with
projection_pullup disabled). This one fails with every optimizer disabled and only with delim_join_as_cte = true.

##### To Reproduce

```sql
CREATE TABLE t(a INT);
CREATE TABLE u(a INT);
CREATE TABLE l(x INT);

CREATE TRIGGER b BEFORE INSERT ON u FOR EACH STATEMENT INSERT INTO l VALUES (1);
CREATE TRIGGER r AFTER  INSERT ON t FOR EACH ROW       INSERT INTO u VALUES (NEW.a);

INSERT INTO t VALUES (1);
```

Output:

```
INTERNAL Error: Conflicting or cyclic column binding replacement for #[54.0]
```

Workaround (statement then succeeds, giving t=[1], u=[1], l=[1]):

`
[... truncated, 642 more characters]

#### Discussion before merge
- Robinho-MR: Thanks for the thorough check. On the two non-blocking notes:
- `test/sql/subquery/scalar/correlated_cte_definition_subquery.test:48`: that file is on `main` and this PR doesn't touch it. I'll update the stale "full-RHS-decorrelation path" comment in a small follow-up, so the auto-merge here isn't reset for a comment-only change.
- Row identity in the trigger test: agreed, asserting the actual rows would be stronger. I'll fold that into the same follow-up.
- duckdb-bot: The test leaves row identity unchecked. Counts and `max(a)` alone can miss a wrong `NEW` value or collapsed duplicates, the kind of problem this path had. As a non-blocking follow-up, I would assert `u`'s contents with duplicate input. This was run on head and gives the shown results:

```sql
statement ok
INSERT INTO t VALUES (4), (4);

query II
SELECT a, count(*) FROM u GROUP BY a ORDER BY a;
----
1	1
2	1
3	1
4	2
10	1

query I
SELECT count(*) FROM l;
----
4
```

#### Changed functions (from changes.py)
- duckdb::FlattenDependentJoins::DecorrelateSubtreeInternal(unique_ptr<LogicalOperator> &, bool, vector<ColumnBinding>) (private); reached from the public API through: duckdb::FlattenDependentJoins::DecorrelateIndependent(Binder &, unique_ptr<LogicalOperator>)

#### Diff of the library source (before -> after)
```diff
diff --git a/src/planner/subquery/flatten_dependent_join.cpp b/src/planner/subquery/flatten_dependent_join.cpp
index 9990d59b5a2..cfe5356b1b1 100644
--- a/src/planner/subquery/flatten_dependent_join.cpp
+++ b/src/planner/subquery/flatten_dependent_join.cpp
@@ -377,9 +377,6 @@ FlattenDependentJoins::DecorrelateSubtreeInternal(unique_ptr<LogicalOperator> &p
 				output.right_payload.erase(right_entry);
 			}
 		}
-		auto left_child_requires_domain = RequiresDomain(*plan->children[0]);
-		auto requires_full_rhs_decorrelation = left_child_requires_domain || op.join_type != JoinType::SINGLE;
-
 		// Phase 1: prepare the left side in the current flattener context.
 		auto outer_state = PrepareDependentJoinLeft(plan, propagate_null_values, std::move(state));
 		// Phase 2: push the active correlated state through the right subtree in a child flattener.
@@ -399,13 +396,6 @@ FlattenDependentJoins::DecorrelateSubtreeInternal(unique_ptr<LogicalOperator> &p
 				                                   definition_state.replacement_graph);
 				// the domain probe above cached access entries for definition operators this replaced
 				child_flatten.InvalidateAccessCache();
-				if (requires_full_rhs_decorrelation) {
-					auto result = DecorrelateSubtree(plan, propagate_null_values, std::move(outer_state.bindings));
-					result.replacement_graph.Merge(outer_state.replacement_graph);
-					detached_cte->children[1] = std::move(plan);
-					plan = std::move(detached_cte);
-					return result;
-				}
 			}
 		}
```

## Clusters of PR #28698 to label

### 28698-C1: PR #28698, Fix wrong results and "Conflicting or cyclic column binding replacement" when a lateral join reads a CTE

- Changed library files: src/planner/subquery/flatten_dependent_join.cpp
- Cluster: output_diff, 1 program(s): gen_22.cpp
- First difference (old -> new): `2497	3666` -> `250	367`
- Old version: output: count_star()	sum(n.k)	 | BIGINT	HUGEINT	 | [ Rows: 1] | 2497	3666
- New version: output: count_star()	sum(n.k)	 | BIGINT	HUGEINT	 | [ Rows: 1] | 250	367

Representative program `gen_22.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        con.Query("CREATE TABLE q AS SELECT i % 3 AS s, i % 4 AS k FROM range(200) t(i);");
        con.Query("CREATE TABLE o AS SELECT i AS x, i % 3 AS g FROM range(10) t(i);");
        auto res = con.Query(
            "SELECT count(*), sum(n.k) "
            "FROM o, LATERAL (SELECT * FROM (SELECT o.x) p, "
            "LATERAL (WITH st(k) AS (VALUES (1), (2)) "
            "SELECT q.k FROM q WHERE q.k IN (SELECT k FROM st) AND q.s = o.g AND q.k < p.x)) n;"
        );
        if (res->HasError()) {
            std::cout << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 28698-C2: PR #28698, Fix wrong results and "Conflicting or cyclic column binding replacement" when a lateral join reads a CTE

- Changed library files: src/planner/subquery/flatten_dependent_join.cpp
- Cluster: output_diff, 1 program(s): gen_24.cpp
- First difference (old -> new): `[ Rows: 0]` -> `[ Rows: 1]`
- Old version: output: a	count_star()	 | INTEGER	BIGINT	 | [ Rows: 0]
- New version: output: a	count_star()	 | INTEGER	BIGINT	 | [ Rows: 1] | 4	2

Representative program `gen_24.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        con.Query("CREATE TABLE t(a INT);");
        con.Query("CREATE TABLE u(a INT);");
        con.Query("CREATE TABLE l(x INT);");
        con.Query("CREATE TRIGGER b BEFORE INSERT ON u FOR EACH STATEMENT INSERT INTO l VALUES (1);");
        con.Query("CREATE TRIGGER r AFTER INSERT ON t FOR EACH ROW INSERT INTO u VALUES (NEW.a);");
        con.Query("INSERT INTO t VALUES (4), (4);");
        auto res = con.Query("SELECT a, count(*) FROM u GROUP BY a ORDER BY a;");
        if (res->HasError()) {
            std::cout << res->GetError() << std::endl;
        } else {
            std::cout << res->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

