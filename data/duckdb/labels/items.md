# Labeling sheet: duckdb

37 clusters to label. Label each as intended, unintended or unclear in your own `labels_<name>.csv` (columns key, label, note). See the top of pipeline/labels.py for the rules. Use only what the PR said at merge time. Do not look at the other labeler's file or at classification.json.

## 28692-C5: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 1 program(s): gen_33.cpp
- First difference (old -> new): `42` -> `42.0`
- Old version: output: x	 | VARCHAR	 | [ Rows: 3] | 42 | abc | NULL
- New version: output: x	 | VARCHAR	 | [ Rows: 3] | 42.0 | abc | NULL

Representative program `gen_33.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("(SELECT NULL::DOUBLE AS x UNION SELECT 42::INTEGER) UNION SELECT 'abc'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 28692-C6: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 1 program(s): gen_34.cpp
- First difference (old -> new): `1` -> `1.0`
- Old version: output: x	 | VARCHAR	 | [ Rows: 4] | 1 | 2.0 | 3.0 | 4
- New version: output: x	 | VARCHAR	 | [ Rows: 4] | 1.0 | 2.0 | 3.0 | 4

Representative program `gen_34.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("((SELECT 1::INTEGER AS x UNION SELECT 2::DOUBLE) UNION SELECT 3::REAL) UNION SELECT '4'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27289-C10: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_11.cpp
- First difference (old -> new): `Error caught: Catalog Error: Table Function with name remove_grammar_extension d` -> `Error caught: Invalid Input Error: Cannot change configuration option "active_gr`
- Old version: output: Error caught: Catalog Error: Table Function with name remove_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"?
- New version: output: Error caught: Invalid Input Error: Cannot change configuration option "active_grammar_extensions" - the configuration has been locked

Representative program `gen_11.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto r1 = con.Query("SET lock_configuration = true;");
        if (r1->HasError()) std::cout << r1->GetError() << std::endl;
        auto r2 = con.Query("CALL remove_grammar_extension('shell');");
        if (r2->HasError()) {
            std::cout << "Error caught: " << r2->GetError() << std::endl;
        } else {
            std::cout << "Unexpected success" << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27289-C6: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_05.cpp
- First difference (old -> new): `Error: Catalog Error: Table Function with name remove_grammar_extension does not` -> `Error: Invalid Input Error: The name of the grammar extension cannot be NULL`
- Old version: output: Error: Catalog Error: Table Function with name remove_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"?
- New version: output: Error: Invalid Input Error: The name of the grammar extension cannot be NULL

Representative program `gen_05.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("CALL remove_grammar_extension(NULL);");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 28672-C2: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 27289-C1: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 4 program(s): gen_06.cpp, gen_08.cpp, gen_13.cpp, gen_14.cpp
- First difference (old -> new): `Catalog Error: Table Function with name remove_grammar_extension does not exist!` -> `Invalid Input Error: Grammar extension "shell" does not exist`
- Old version: output: Catalog Error: Table Function with name remove_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"? | Binder Error:
- New version: output: Invalid Input Error: Grammar extension "shell" does not exist | active	 | BOOLEAN	 | [ Rows: 0] |  |  | Invalid Input Error: Grammar extensi

Representative program `gen_06.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto r1 = con.Query("CALL remove_grammar_extension('shell');");
        if (r1->HasError()) std::cout << r1->GetError() << std::endl;
        auto r2 = con.Query("SELECT active FROM duckdb_grammar_extensions() WHERE name = 'shell';");
        std::cout << r2->ToString() << std::endl;
        auto r3 = con.Query("CALL add_grammar_extension('shell');");
        if (r3->HasError()) std::cout << r3->GetError() << std::endl;
        auto r4 = con.Query("SELECT active FROM duckdb_grammar_extensions() WHERE name = 'shell';");
        std::cout << r4->ToString() << std::endl;
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27903-C9: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 28672-C4: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 27289-C7: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_07.cpp
- First difference (old -> new): `Catalog Error: Table Function with name add_grammar_extension does not exist!` -> `Invalid Input Error: Grammar extension "shell" does not exist`
- Old version: output: Catalog Error: Table Function with name add_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"? | Catalog Error: T
- New version: output: Invalid Input Error: Grammar extension "shell" does not exist | Invalid Input Error: Grammar extension "shell" does not exist | active	 | BO

Representative program `gen_07.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto r1 = con.Query("CALL add_grammar_extension('shell');");
        if (r1->HasError()) std::cout << r1->GetError() << std::endl;
        auto r2 = con.Query("CALL add_grammar_extension('shell');");
        if (r2->HasError()) std::cout << r2->GetError() << std::endl;
        auto r3 = con.Query("SELECT active FROM duckdb_grammar_extensions() WHERE name = 'shell';");
        std::cout << r3->ToString() << std::endl;
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27903-C5: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 27289-C8: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_09.cpp
- First difference (old -> new): `Catalog Error: Table Function with name remove_grammar_extension does not exist!` -> `Invalid Input Error: Grammar extension "sHeLl" does not exist`
- Old version: output: Catalog Error: Table Function with name remove_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"? | Binder Error:
- New version: output: Invalid Input Error: Grammar extension "sHeLl" does not exist | active	 | BOOLEAN	 | [ Rows: 0] |  |  | Invalid Input Error: Grammar extensi

Representative program `gen_09.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto r1 = con.Query("CALL remove_grammar_extension('sHeLl');");
        if (r1->HasError()) std::cout << r1->GetError() << std::endl;
        auto r2 = con.Query("SELECT active FROM duckdb_grammar_extensions() WHERE name = 'shell';");
        std::cout << r2->ToString() << std::endl;
        auto r3 = con.Query("CALL add_grammar_extension('ShElL');");
        if (r3->HasError()) std::cout << r3->GetError() << std::endl;
        auto r4 = con.Query("SELECT active FROM duckdb_grammar_extensions() WHERE name = 'shell';");
        std::cout << r4->ToString() << std::endl;
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 28645-C1: PR #28645, fix(join-condition): keep the same execution order as written

- PR: https://github.com/duckdb/duckdb/pull/28645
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

## 28672-C8: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 27289-C2: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_01.cpp
- First difference (old -> new): `Error: Binder Error: Referenced column "active" not found in FROM clause!` -> `name	description	active`
- Old version: output: Error: Binder Error: Referenced column "active" not found in FROM clause! | Candidate bindings: "name" |  | LINE 1: SELECT name, description
- New version: output: name	description	active	 | VARCHAR	VARCHAR	BOOLEAN	 | [ Rows: 0]

Representative program `gen_01.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT name, description, active FROM duckdb_grammar_extensions() ORDER BY name;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27903-C6: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 28672-C6: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 28692-C4: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 1 program(s): gen_32.cpp
- First difference (old -> new): `56` -> `56.00`
- Old version: output: x	 | VARCHAR	 | [ Rows: 3] | 12.34 | 56 | end
- New version: output: x	 | VARCHAR	 | [ Rows: 3] | 12.34 | 56.00 | end

Representative program `gen_32.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("(SELECT 12.34::DECIMAL(5,2) AS x UNION SELECT 56::INTEGER) UNION SELECT 'end'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 28692-C7: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 1 program(s): gen_40.cpp
- First difference (old -> new): `other` -> `1`
- Old version: output: x	 | VARCHAR	 | [ Rows: 3] | 0 | other | true
- New version: output: x	 | VARCHAR	 | [ Rows: 3] | 0 | 1 | other

Representative program `gen_40.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("(SELECT true AS x UNION SELECT 0::INTEGER) UNION SELECT 'other'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27903-C2: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 28672-C1: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 27903-C7: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 27903-C1: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 28692-C3: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 1 program(s): gen_31.cpp
- First difference (old -> new): `1.1` -> `1.100000023841858`
- Old version: output: x	 | VARCHAR	 | [ Rows: 3] | 1.1 | 2.2 | hello
- New version: output: x	 | VARCHAR	 | [ Rows: 3] | 1.100000023841858 | 2.2 | hello

Representative program `gen_31.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("(SELECT 1.1::FLOAT AS x UNION SELECT 2.2::DOUBLE) UNION SELECT 'hello'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 28672-C5: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 28692-C1: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 2 program(s): gen_21.cpp, gen_38.cpp
- First difference (old -> new): `87` -> `87.0`
- Old version: output: x	 | VARCHAR	 | [ Rows: 3] | 1.5 | 87 | text
- New version: output: x	 | VARCHAR	 | [ Rows: 3] | 1.5 | 87.0 | text

Representative program `gen_21.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("(SELECT 1.5::DOUBLE AS x UNION SELECT 87::INTEGER) UNION SELECT 'text'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27289-C11: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_12.cpp
- First difference (old -> new): `Binder Error: Referenced column "active" not found in FROM clause!` -> `name	active`
- Old version: output: Binder Error: Referenced column "active" not found in FROM clause! | Candidate bindings: "name" |  | LINE 1: SELECT name, active FROM duckdb
- New version: output: name	active	 | VARCHAR	BOOLEAN	 | [ Rows: 0] |  |  | Invalid Input Error: Can't set 'active_grammar_extensions', the following extensions do

Representative program `gen_12.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto r1 = con.Query("SET active_grammar_extensions = [];");
        if (r1->HasError()) std::cout << r1->GetError() << std::endl;
        auto r2 = con.Query("SELECT name, active FROM duckdb_grammar_extensions() ORDER BY name;");
        std::cout << r2->ToString() << std::endl;
        auto r3 = con.Query("SET active_grammar_extensions = ['shell'];");
        if (r3->HasError()) std::cout << r3->GetError() << std::endl;
        auto r4 = con.Query("SELECT name, active FROM duckdb_grammar_extensions() ORDER BY name;");
        std::cout << r4->ToString() << std::endl;
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27289-C3: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_02.cpp
- First difference (old -> new): `Error: Catalog Error: Table Function with name add_grammar_extension does not ex` -> `Error: Invalid Input Error: Grammar extension "nonexistent_ext_abc" does not exi`
- Old version: output: Error: Catalog Error: Table Function with name add_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"?
- New version: output: Error: Invalid Input Error: Grammar extension "nonexistent_ext_abc" does not exist

Representative program `gen_02.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("CALL add_grammar_extension('nonexistent_ext_abc');");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 28672-C3: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 27289-C9: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_10.cpp
- First difference (old -> new): `Error caught: Catalog Error: Table Function with name add_grammar_extension does` -> `Error caught: Invalid Input Error: Cannot change configuration option "active_gr`
- Old version: output: Error caught: Catalog Error: Table Function with name add_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"?
- New version: output: Error caught: Invalid Input Error: Cannot change configuration option "active_grammar_extensions" - the configuration has been locked

Representative program `gen_10.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto r1 = con.Query("SET lock_configuration = true;");
        if (r1->HasError()) std::cout << r1->GetError() << std::endl;
        auto r2 = con.Query("CALL add_grammar_extension('shell');");
        if (r2->HasError()) {
            std::cout << "Error caught: " << r2->GetError() << std::endl;
        } else {
            std::cout << "Unexpected success" << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27903-C8: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 27903-C3: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 28672-C7: PR #28672, Compare TIMESTAMPTZ_NS with TIMESTAMPTZ without an explicit cast

- PR: https://github.com/duckdb/duckdb/pull/28672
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

## 28692-C2: PR #28692, Union staged type casts operand

- PR: https://github.com/duckdb/duckdb/pull/28692
- Changed library files: src/parser/peg/transformer/transform_select.cpp
- Cluster: output_diff, 2 program(s): gen_25.cpp, gen_39.cpp
- First difference (old -> new): `2` -> `2.0`
- Old version: output: x	 | VARCHAR	 | [ Rows: 4] | 1.0 | 2 | 3 | abc
- New version: output: x	 | VARCHAR	 | [ Rows: 4] | 1.0 | 2.0 | 3.0 | abc

Representative program `gen_25.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("((SELECT 1.0::DOUBLE AS x UNION SELECT 2::INTEGER) UNION SELECT 3::INTEGER) UNION SELECT 'abc'::VARCHAR ORDER BY 1;");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27289-C4: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_03.cpp
- First difference (old -> new): `Error: Catalog Error: Table Function with name remove_grammar_extension does not` -> `Error: Invalid Input Error: Grammar extension "nonexistent_ext_abc" does not exi`
- Old version: output: Error: Catalog Error: Table Function with name remove_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"?
- New version: output: Error: Invalid Input Error: Grammar extension "nonexistent_ext_abc" does not exist

Representative program `gen_03.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("CALL remove_grammar_extension('nonexistent_ext_abc');");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27903-C4: PR #27903, Fix: SUMMARIZE over nanosecond temporal types (TIMESTAMP_NS, TIME_NS, TIMESTAMPTZ_NS)

- PR: https://github.com/duckdb/duckdb/pull/27903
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

## 27289-C12: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_15.cpp
- First difference (old -> new): `Binder Error: Referenced column "active" not found in FROM clause!` -> `name`
- Old version: output: Binder Error: Referenced column "active" not found in FROM clause! | Candidate bindings: "name" |  | LINE 1: SELECT name FROM duckdb_grammar
- New version: output: name	 | VARCHAR	 | [ Rows: 0]

Representative program `gen_15.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("SELECT name FROM duckdb_grammar_extensions() WHERE active = true ORDER BY name DESC;");
        if (result->HasError()) {
            std::cout << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 27289-C5: PR #27289, Add functions to add, list and remove grammar extensions

- PR: https://github.com/duckdb/duckdb/pull/27289
- Changed library files: src/function/table/system/duckdb_grammar_extensions.cpp, src/function/table/system_functions.cpp, src/include/duckdb/function/table/system_functions.hpp
- Cluster: output_diff, 1 program(s): gen_04.cpp
- First difference (old -> new): `Error: Catalog Error: Table Function with name add_grammar_extension does not ex` -> `Error: Invalid Input Error: The name of the grammar extension cannot be NULL`
- Old version: output: Error: Catalog Error: Table Function with name add_grammar_extension does not exist! | Did you mean "duckdb_grammar_extensions"?
- New version: output: Error: Invalid Input Error: The name of the grammar extension cannot be NULL

Representative program `gen_04.cpp`:

```cpp
#include "duckdb.hpp"
#include <iostream>
int main() {
    try {
        duckdb::DuckDB db(nullptr);
        duckdb::Connection con(db);
        auto result = con.Query("CALL add_grammar_extension(NULL);");
        if (result->HasError()) {
            std::cout << "Error: " << result->GetError() << std::endl;
        } else {
            std::cout << result->ToString() << std::endl;
        }
    } catch (const std::exception &e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

