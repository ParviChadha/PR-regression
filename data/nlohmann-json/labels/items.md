# Labeling sheet: nlohmann-json

27 clusters to label. Label each as intended, unintended or unclear in your own `labels_<name>.csv` (columns key, label, note). See the top of pipeline/labels.py for the rules. Use only what the PR said at merge time. Do not look at the other labeler's file or at classification.json.

---

- PR: https://github.com/nlohmann/json/pull/4958

### Pull request #4958: Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

#### Description
This pull request adds std::string_view support for operator[] to improve usability with modern C++ (C++17 and later). The behavior now matches the existing std::string overloads. Additionally, the exception messages were updated for consistency when operator[] is used with non-object types and a string_view key.

This change addresses and fixes issue #3912.

- [x] The changes are described in detail, both the what and why.
- [x] An existing issue is referenced (Fixes #3912).
- [x] The Code coverage remains at 100%.. A test case for every new line of code.
- [ ] If applicable, the [documentation](https://json.nlohmann.me) is updated.
- [x] The source code is amalgamated by running `make amalgamate`.

Read the [Contribution Guidelines](https://github.com/nlohmann/json/blob/develop/.github/CONTRIBUTING.md) for detailed information.

#### Commit message
Signed-off-by: khloodelhossiny <khloood.elhossiny@gmail.com>
Co-authored-by: khloodelhossiny <khloood.elhossiny@gmail.com>

#### Linked issue #3912: inconsistency with string/string_view lookups
##### Description

`operator string_view()` isn't used, whereas `operator string()` _is_.

##### Reproduction steps

https://godbolt.org/z/MYEYG3Gao

##### Expected vs. actual results

compiles

##### Minimal code example

```c++
#include <iostream>
#include <string>
#include "nlohmann/json.hpp"

using json = nlohmann::json;

struct Foo {
	operator std::string() const { return "foo"; }
};

struct Bar {
	operator std::string_view() const { return "bar"; }
};

int main() {

	json js {
		{ "foo", "string" },
		{ "bar", "string_view" },
	};

	std::cout << js[std::string{"foo"}] << "\n";
	std::cout << js[Foo{}] << "\n";

	std::cout << js[std::string_view{"bar"}] << "\n";
	std::cout << js[Bar{}] << "\n";
}
```


##### Error messages

```Shell
<source>: In function 'int main()':
<source>:26:24: error: no match for 'operator[]' (operand types are 'json' {aka 'nlohmann::json_abi_v3_11_2::basic_json<>'} and 'Bar')
   26 |         std::cout << js[Bar{}] << "\n";
      |                        ^
```
```


### Compiler and operating system

linux gcc 12.2

### Library version

trunk

### Validation

- [x] The bug also occurs if the latest version from the [`develop`](https://github.com/nlohmann/json/tree/develop) branch is used.
- [ ] I can successfully [compile and run the unit tests](https://github.com/nlohmann/json#execute-unit-tests).

## Discussion before merge
- gregmarr: `string_view` support already exists through this function:

```
    /// @brief access specified object element
    /// @sa https://json.nlohmann.me/api/basic_json/operator%5B%5D/
    template<class KeyType, detail::enable_if_t<
                 detail::is_usable_as_basic_json_key_type<basic_json_t, KeyType>::value, int > = 0 >
    reference operator[](KeyType && key)
```
https://github.com/nlohmann/json/pull/3423

As you can see from the godbolt link in the original issue, the issue isn't that `string_view` doesn't work, it's that the compiler doesn't pick up that the `operator string_view()` from the type should allow it to work.

The thing that should really be updated is `is_usable_as_basic_json_key_type`, and then all of the existing functions will work.  I think it currently asks "can this type be used as a key" when this scenario needs it to ask "can this type be converted to a type that can be used as a key".

You can update the test code like this to see the missing piece.
```
	std::cout << js[static_cast<std::string_view>(Bar{})] << "\n";  // Okay
	std::cout << js[Bar{}] << "\n"; // Not okay
```
- khloodelhossiny: @gregmarr 
Yes, I understand that `string_view` is supported through the existing template function, and the issue arises with js[Bar{}] due to ambiguity between the two overloads, causing the compiler to fail. 

My idea is to add specific `string_view` overloads for operator[] to guide the compiler in choosing the correct one, resolving the ambiguity.
- github-actions[bot]: ## 🔴 Amalgamation check failed! 🔴
The source code has not been amalgamated. @khloodelhossiny
 Please read and follow the [Contribution Guidelines](https://github.com/nlohmann/json/blob/develop/.github/CONTRIBUTING.md#files-to-change).
- gregmarr: >My idea is to add specific string_view overloads for operator[] to guide the compiler in choosing the correct one, resolving the ambiguity.

Okay, that's not what your PR description says, so it wasn't clear that you knew that.  

I'd be worried about the compiler potentially having a problem selecting between `operator[](KeyType && key)` and `operator[](std::string_view key)` and there also being unnecessary duplication.  I still think that making  `is_usable_as_basic_json_key_type` work with it is a better route here, but @nlohmann may be okay with the new functions.
- nlohmann: I think a cleaner approach would be indeed to fix `is_usable_as_basic_json_key_type` to also work with string views.
- khloodelhossiny: > > My idea is to add specific string_view overloads for operator[] to guide the compiler in choosing the correct one, resolving the ambiguity.
> 
> Okay, that's not what your PR description says, so it wasn't clear that you knew that.
> 
> I'd be worried about the compiler potentially having a problem selecting between `operator[](KeyType && key)` and `operator[](std::string_view key)` and there also being unnecessary duplication. I still think that making `is_usable_as_basic_json_key_type` work with it is a better route here, but @nlohmann may be okay with the new functions.

Thanks a lot for the explanation. I see your point, and I’ll update the code to follow that approach.

## Changed functions (from changes.py)
- nlohmann::detail::is_usable_as_basic_json_key_type (private); reached from the public API through: nlohmann::basic_json::at(KeyType &&), nlohmann::basic_json::contains(KeyType &&), nlohmann::basic_json::count(KeyType &&), nlohmann::basic_json::erase(KeyType &&), nlohmann::basic_json::find(KeyType &&), nlohmann::basic_json::operator[](KeyType &&)

## Diff of the library source (before -> after)
```diff
diff --git a/include/nlohmann/detail/meta/type_traits.hpp b/include/nlohmann/detail/meta/type_traits.hpp
index 4a1f346f9..3299549fb 100644
--- a/include/nlohmann/detail/meta/type_traits.hpp
+++ b/include/nlohmann/detail/meta/type_traits.hpp
@@ -636,11 +636,14 @@ using is_usable_as_key_type = typename std::conditional <
 template<typename BasicJsonType, typename KeyTypeCVRef, bool RequireTransparentComparator = true,
          bool ExcludeObjectKeyType = RequireTransparentComparator, typename KeyType = uncvref_t<KeyTypeCVRef>>
 using is_usable_as_basic_json_key_type = typename std::conditional <
-    is_usable_as_key_type<typename BasicJsonType::object_comparator_t,
-    typename BasicJsonType::object_t::key_type, KeyTypeCVRef,
-    RequireTransparentComparator, ExcludeObjectKeyType>::value
-    && !is_json_iterator_of<BasicJsonType, KeyType>::value,
-    std::true_type,
+    (is_usable_as_key_type<typename BasicJsonType::object_comparator_t,
+     typename BasicJsonType::object_t::key_type, KeyTypeCVRef,
+     RequireTransparentComparator, ExcludeObjectKeyType>::value
+     && !is_json_iterator_of<BasicJsonType, KeyType>::value)
+#ifdef JSON_HAS_CPP_17
+    || std::is_convertible<KeyType, std::string_view>::value
+#endif
+    , std::true_type,
     std::false_type >::type;
 
 template<typename ObjectType, typename KeyType>
```

## Clusters of PR #4958 to label

### 4958-C1: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: compile_diff (fails to compile on both), 6 program(s): gen_02.cpp, gen_03.cpp, gen_04.cpp, gen_05.cpp, gen_06.cpp, gen_15.cpp
- Old version: compile error: no matching function for call to ‘nlohmann::json_abi_v3_12_0::basic_json<>::contains(MyKeyType)’
- New version: compile error: no match for call to ‘(const std::less<void>) (const MyKeyType&, const std::__cxx11::basic_string<char>&)’

Representative program `gen_02.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <string_view>

struct MyKeyType {
    operator std::string_view() const { return "hello"; }
};

int main() {
    nlohmann::json j = {{"hello", 100}};
    std::cout << std::boolalpha << j.contains(MyKeyType{}) << std::endl;
}
```

### 4958-C2: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: output_diff, 4 program(s): gen_26.cpp, gen_27.cpp, gen_28.cpp, gen_29.cpp
- First difference (old -> new): `supported: false` -> `supported: true`
- Old version: output: supported: false
- New version: output: supported: true | 42

Representative program `gen_26.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <string_view>

struct ConvertibleToStringView {
    operator std::string_view() const { return "key_val"; }
};

template <class J, class K, class = void> struct can_use : std::false_type {};
template <class J, class K>
struct can_use<J, K, std::void_t<decltype(std::declval<J&>()[std::declval<K>()])>> : std::true_type {};

template <class J, class K> void probe(J& j, K&& k) {
    std::cout << "supported: " << (can_use<J, K>::value ? "true" : "false") << "\n";
    if constexpr (can_use<J, K>::value) {
        try {
            std::cout << j[k] << std::endl;
        } catch (const std::exception& e) {
            std::cout << "Exception: " << e.what() << std::endl;
        }
    }
}

int main() {
    nlohmann::json j = {{"key_val", 42}};
    ConvertibleToStringView key;
    probe(j, key);
}
```

### 4958-C3: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: output_diff, 3 program(s): gen_31.cpp, gen_32.cpp, gen_33.cpp
- First difference (old -> new): `supported: 0` -> `supported: 1`
- Old version: output: supported: 0
- New version: output: supported: 1 | {"new_field":9999}

Representative program `gen_31.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <string_view>

struct WriteKey {
    operator std::string_view() const { return "new_field"; }
};

template <class J, class K, class = void> struct can_use_17 : std::false_type {};
template <class J, class K>
struct can_use_17<J, K, std::void_t<decltype(std::declval<J&>()[std::declval<K>()])>> : std::true_type {};

template <class J, class K>
void probe(J& j, K&& k) {
    std::cout << "supported: " << can_use_17<J, K>::value << "\n";
    if constexpr (can_use_17<J, K>::value) {
        try {
            j[k] = 9999;
            std::cout << j.dump() << std::endl;
        } catch (const std::exception& e) {
            std::cout << "Exception: " << e.what() << std::endl;
        }
    }
}

int main() {
    nlohmann::json j;
    WriteKey wk;
    probe(j, wk);
}
```

### 4958-C4: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_07.cpp
- Old version: compile error: no match for ‘operator[]’ (operand types are ‘const nlohmann::json_abi_v3_12_0::json’ {aka ‘const nlohmann::json_abi_v3_12_0::basic_json<>’}
- New version: compile error: no match for call to ‘(const std::less<void>) (const ConstKeyType&, const std::__cxx11::basic_string<char>&)’

Representative program `gen_07.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <string_view>

struct ConstKeyType {
    operator std::string_view() const { return "cval"; }
};

int main() {
    const nlohmann::json j = {{"cval", 77}};
    try {
        std::cout << j[ConstKeyType{}] << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
}
```

### 4958-C5: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: output_diff, 1 program(s): gen_08.cpp
- First difference (old -> new): `false` -> `true`
- Old version: output: false
- New version: output: true

Representative program `gen_08.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <string_view>

struct TraitTestType {
    operator std::string_view() const { return "trait_check"; }
};

int main() {
    constexpr bool val = nlohmann::detail::is_usable_as_basic_json_key_type<nlohmann::json, TraitTestType>::value;
    std::cout << std::boolalpha << val << std::endl;
}
```

### 4958-C6: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_13.cpp
- Old version: compile error: no match for ‘operator[]’ (operand types are ‘nlohmann::json_abi_v3_12_0::ordered_json’ {aka ‘nlohmann::json_abi_v3_12_0::basic_json<nlohman
- New version: compile error: no matching function for call to ‘nlohmann::json_abi_v3_12_0::ordered_map<std::__cxx11::basic_string<char>, nlohmann::json_abi_v3_12_0::basi

Representative program `gen_13.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <string_view>

struct OrderedKey {
    operator std::string_view() const { return "first"; }
};

int main() {
    nlohmann::ordered_json j = {{"first", 1}};
    try {
        std::cout << j[OrderedKey{}] << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
}
```

### 4958-C7: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: output_diff, 1 program(s): gen_22.cpp
- First difference (old -> new): `is_usable_as_basic_json_key_type non-transparent: false\n` -> `is_usable_as_basic_json_key_type non-transparent: true\n`
- Old version: output: is_usable_as_basic_json_key_type non-transparent: false\n
- New version: output: is_usable_as_basic_json_key_type non-transparent: true\n

Representative program `gen_22.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
struct CustomViewConvertible {
    operator std::string_view() const { return "key"; }
};
int main() {
    constexpr bool val = nlohmann::detail::is_usable_as_basic_json_key_type<nlohmann::json, CustomViewConvertible, false, false>::value;
    std::cout << "is_usable_as_basic_json_key_type non-transparent: " << (val ? "true" : "false") << "\\n";
}
```

### 4958-C8: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: output_diff, 1 program(s): gen_23.cpp
- First difference (old -> new): `is_usable_as_basic_json_key_type cv-ref: false\n` -> `is_usable_as_basic_json_key_type cv-ref: true\n`
- Old version: output: is_usable_as_basic_json_key_type cv-ref: false\n
- New version: output: is_usable_as_basic_json_key_type cv-ref: true\n

Representative program `gen_23.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
struct ViewHolder {
    operator std::string_view() const { return "abc"; }
};
int main() {
    using ref_type = const ViewHolder&;
    constexpr bool val = nlohmann::detail::is_usable_as_basic_json_key_type<nlohmann::json, ref_type>::value;
    std::cout << "is_usable_as_basic_json_key_type cv-ref: " << (val ? "true" : "false") << "\\n";
}
```

### 4958-C9: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- Changed library files: include/nlohmann/detail/meta/type_traits.hpp
- Cluster: output_diff, 1 program(s): gen_24.cpp
- First difference (old -> new): `is_usable_as_basic_json_key_type ordered_json: false\n` -> `is_usable_as_basic_json_key_type ordered_json: true\n`
- Old version: output: is_usable_as_basic_json_key_type ordered_json: false\n
- New version: output: is_usable_as_basic_json_key_type ordered_json: true\n

Representative program `gen_24.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
struct AnotherView {
    operator std::string_view() const { return "ordered"; }
};
int main() {
    constexpr bool val = nlohmann::detail::is_usable_as_basic_json_key_type<nlohmann::ordered_json, AnotherView>::value;
    std::cout << "is_usable_as_basic_json_key_type ordered_json: " << (val ? "true" : "false") << "\\n";
}
```

---

- PR: https://github.com/nlohmann/json/pull/5459

### Pull request #5459: Compare integers with floats exactly instead of widening the integer

#### Description
Fixes #5401.

The mixed number arms of `JSON_IMPLEMENT_OPERATOR` widen the integer to `number_float_t` before comparing, which is lossy past the mantissa. Reproducing the triple from the issue:

```
== x==y:1 y==z:1 x==z:0 | SWO eq(x,y):1 eq(y,z):1 eq(x,z):0 (x<z):1
```

Comparing exactly instead is enough to fix both the equality and the ordering. The integer's range is a power of two that the float represents exactly, so a float outside it is ordered by magnitude alone; inside it, truncating the float is exact, and then the integer parts and any fractional part decide.

The helper returns a pair whose comparison with the original operator reproduces that ordering, rather than an ordering value directly. That keeps each operator's return type exactly as it was, including `partial_ordering` for `<=>`, and it gives NaN somewhere to go: a NaN operand comes back in both members, so it stays false for the relational operators and unordered for the spaceship, which is what the float comparison did before.

##### Checking

The ordering axioms, over a set concentrated on the lossy boundary and checked exhaustively rather than sampled:

| | transitivity of `<` | transitivity of equivalence |
|---|---|---|
| before | 0 | **30** |
| after | 0 | 0 |

(24 values, 13824 triples. Sampling triples at random is not much use here, the failing combination is too rare to land on.)

The comparison itself was then differentially tested against Python, which compares int and float exactly: 20221 signed and 20108 unsigned pairs, covering the boundaries at 2^53, 2^63 and 2^64, both infinities, and fractional values. No mismatches, first against the algorithm on its own and then through the library's operators.

Behaviour that should not move, and does not: `json(1) == json(1.0)`, `json(1u) == json(1.0)`, `json(-3) == json(-3.0)`, fractional ordering either way round, and NaN unordered against both integer kinds. The new section in `unit-comparison.cpp` sits next to the existing signed/unsigned one since it is the same family of problem; reverting the two headers with it in place fails 8 of its assertions.

Full suite passes, 91 of 91, and `make check-amalgamation` is clean.

#### Commit message
The mixed number arms of JSON_IMPLEMENT_OPERATOR cast the integer to
number_float_t before comparing. Past the float's mantissa that cast is lossy:
2^63-2 and 2^63-1 both round to 2^63, so each compares equal to that float
while differing from each other. Equality is therefore intransitive and the
ordering is not a strict weak ordering, which makes std::sort over such values,
or using them as keys in std::set or std::map, undefined behavior.

Compare the two exactly instead. The integer's range is a power of two the
float represents exactly, so a float outside it is ordered by magnitude alone;
inside it, truncating the float is exact, and the integer parts and then any
fractional part decide. The helper hands back a pair whose comparison with the
original operator reproduces that ordering, which keeps every operator's return
type as it was, including partial_ordering for the spaceship.

A NaN operand is returned in both members, so NaN stays false for the
relational operators and unordered for <=>. Values a float represents exactly
still compare equal, so json(1) == json(1.0) is unchanged.

Signed-off-by: qatcod <79017227+qatcod@users.noreply.github.com>

#### Linked issue #5401: Mixed integer/float comparison near 2^63 is intransitive, violating strict-weak-ordering (std::sort/std::set on such values is UB)
##### Description

When one operand of a comparison is an integer and the other a float, the integer is cast to `number_float_t` (double) before comparing (`JSON_IMPLEMENT_OPERATOR` in [`include/nlohmann/json.hpp`](https://github.com/nlohmann/json/blob/develop/include/nlohmann/json.hpp), used by `operator==`, `operator<`, and `operator<=>`). Near 2^63 this cast is lossy, which makes equality **intransitive** and the ordering **not a strict weak ordering**. Passing such values to `std::sort`, or using them as keys in `std::set`/`std::map`, is therefore undefined behavior.

Both `9223372036854775806` (2^63−2) and `9223372036854775807` (2^63−1) round to the same double `9223372036854775808.0` (2^63). With `x = int64(2^63−2)`, `y = double(2^63)`, `z = int64(2^63−1)`:

- `x == y` is `true` and `y == z` is `true`, but `x == z` is `false` (both integers, `2^63−2 ≠ 2^63−1`) → equality is intransitive.
- `equiv(x,y)` and `equiv(y,z)` are both `true` (where `equiv(p,q) = !(p<q) && !(q<p)`), yet `x < z` is `true`, so `equiv(x,z)` is `false` → transitivity of incomparability fails, which is exactly the property `std::sort`/`std::set` rely on.

The docs for the comparison operators only document NaN as unordered; the finite-number precision-loss inconsistency is not documented (they merely say numbers "are automatically converted before comparison"). This is distinct from the already-fixed unsigned-vs-signed integer case in #5210 — here the loss comes from the integer→`double` conversion.

##### Reproduction steps

Compare the three values above; observe the intransitive equality and the SWO violation.

##### Expected vs. actual results

- **Expected:** a consistent equivalence relation and a valid strict weak ordering (e.g. exact integer/float comparison, as `operator<=>` implementations for mixed int/float types can do without precision loss).
- **Actual:** `x==y` and `y==z` but `x!=z`; `equiv(x,y)` and `equiv(y,z)` but `x<z`.

##### Minimal code example

```cpp
#include <nlohmann/jso
[... truncated, 1062 more characters]

## Discussion before merge
- chatgpt-codex-connector[bot]: <!-- codex-pull-request-review-summary -->

## Codex Review Summary

This comment shows the latest Codex review activity on this pull request.

| Review | Status | Commit | Review trigger |
| --- | --- | --- | --- |
| 📝 **Code Review** | ✅ **Completed** <relative-time datetime="2026-09-02T22:10:10.935493Z">2026-09-02T22:10:10.935493Z</relative-time> | `b9066aa` | PR opened |



<details> <summary>ℹ️ About Codex in GitHub</summary>
<br/>

[Your team has set up Codex to review pull requests in this repo](https://chatgpt.com/codex/cloud/settings/general). Reviews are triggered when you
- Open a pull request for review
- Mark a draft as ready
- Comment "@codex review" or "@codex security review".

Codex reacts with 👀 while any review is running, comments if it has suggestions, and reacts with 👍 once all reviews finish with no findings.

</details>
- nlohmann: Thanks!
- gregmarr: @nlohmann There are workflows awaiting approval to run.
- gregmarr: `clang_tidy` doesn't like this line.

value_t.hpp:171:65: error: conditional operator is used as sub-expression of parent conditional operator, refrain from using nested conditional operators [readability-avoid-nested-conditional-operator,-warnings-as-errors]
  171 |     return ordered(fraction > static_cast<FloatType>(0) ? -1 : (fraction < static_cast<FloatType>(0) ? 1 : 0));
      |                                                                 ^
- gregmarr: /json.hpp:3706:119: error: macro argument should be enclosed in parentheses [bugprone-macro-parentheses,-warnings-as-errors]
 3706 |         return detail::compare_integer_with_float(lhs.m_data.m_value.number_integer, rhs.m_data.m_value.number_float) op static_cast<number_float_t>(0); \
      |                                                                                                                       ^
      |                                                                                                                       ( )
- gregmarr: /__w/json/json/include/nlohmann/json.hpp:3714:120: error: macro argument should be enclosed in parentheses [bugprone-macro-parentheses,-warnings-as-errors]
 3714 |         return detail::compare_integer_with_float(lhs.m_data.m_value.number_unsigned, rhs.m_data.m_value.number_float) op static_cast<number_float_t>(0); \

## Changed functions (from changes.py)
- nlohmann::detail::compare_integer_with_float(const IntegerType, const FloatType) (private); reached from the public API through: nlohmann::operator<(const_reference, const_reference), nlohmann::operator==(const_reference, const_reference)
- JSON_IMPLEMENT_OPERATOR

## Diff of the library source (before -> after)
```diff
diff --git a/include/nlohmann/detail/value_t.hpp b/include/nlohmann/detail/value_t.hpp
index 06aefa5ac..9fc217bcc 100644
--- a/include/nlohmann/detail/value_t.hpp
+++ b/include/nlohmann/detail/value_t.hpp
@@ -9,9 +9,12 @@
 #pragma once
 
 #include <array> // array
+#include <cmath> // isnan, ldexp, trunc
 #include <cstddef> // size_t
 #include <cstdint> // uint8_t
+#include <limits> // numeric_limits
 #include <string> // string
+#include <type_traits> // is_signed
 
 #include <nlohmann/detail/macro_scope.hpp>
 #if JSON_HAS_THREE_WAY_COMPARISON
@@ -114,5 +117,67 @@ inline bool operator<(const value_t lhs, const value_t rhs) noexcept
 }
 #endif
 
+
+/*!
+@brief compare an integer with a floating point number without precision loss
+
+Widening the integer to the floating point type loses precision beyond the
+float's mantissa, which makes equality intransitive: both 2^63-2 and 2^63-1
+round to 2^63, so each compares equal to that float while differing from each
+other. Ordering built on that is not a strict weak ordering, so sorting such
+values, or using them as keys in an ordered container, is undefined behavior.
+
+Returns a value to be compared against zero with the original operator, which
+reproduces the exact ordering. A NaN operand is returned as is, so comparing it
+against zero keeps NaN's semantics: false for the relational operators and
+unordered for `<=>`.
+*/
+template<typename IntegerType, typename FloatType>
+FloatType compare_integer_with_float(const IntegerType i, const FloatType f) noexcept
+{
+    const auto ordered = [](int c) noexcept
+    {
+        return static_cast<FloatType>(c);
+    };
+
+    if (std::isnan(f))
+    {
+        return f;
+    }
+
+    // values of IntegerType lie in [-bound, bound) when signed and in
+    // [0, bound) when unsigned; digits excludes the sign bit, so bound is a
+    // power of two that the float represents exactly
+    const FloatType bound = std::ldexp(static_cast<FloatType>(1), std::numeric_limits<IntegerType>::digits);
+    if (f >= bound)
+    {
+        return ordered(-1);
+    }
+    if (std::is_signed<IntegerType>::value ? (f < -bound) : (f < static_cast<FloatType>(0)))
+    {
+        return ordered(1);
+    }
+
+    // f is now within the integer's range, so truncating it is exact
+    const FloatType truncated = std::trunc(f);
+    const auto as_integer = static_cast<IntegerType>(truncated);
+    if (i != as_integer)
+    {
+        return ordered(i < as_integer ? -1 : 1);
+    }
+
+    // the integer parts agree, so any fractional part decides
+    const FloatType fraction = f - truncated;
+    if (fraction > static_cast<FloatType>(0))
+    {
+        return ordered(-1);
+    }
+    if (fraction < static_cast<FloatType>(0))
+    {
+        return ordered(1);
+    }
+    return ordered(0);
+}
+
 }  // namespace detail
 NLOHMANN_JSON_NAMESPACE_END
diff --git a/include/nlohmann/json.hpp b/include/nlohmann/json.hpp
index 4e057068c..969942183 100644
--- a/include/nlohmann/json.hpp
+++ b/include/nlohmann/json.hpp
@@ -3703,19 +3703,19 @@ class basic_json // NOLINT(cppcoreguidelines-special-member-functions,hicpp-spec
     }                                                                                                    \
     else if (lhs_type == value_t::number_integer && rhs_type == value_t::number_float)                   \
     {                                                                                                    \
-        return static_cast<number_float_t>(lhs.m_data.m_value.number_integer) op rhs.m_data.m_value.number_float;      \
+        return (detail::compare_integer_with_float(lhs.m_data.m_value.number_integer, rhs.m_data.m_value.number_float)) op (static_cast<number_float_t>(0)); \
     }                                                                                                    \
     else if (lhs_type == value_t::number_float && rhs_type == value_t::number_integer)                   \
     {                                                                                                    \
-        return lhs.m_data.m_value.number_float op static_cast<number_float_t>(rhs.m_data.m_value.number_integer);      \
+        return (static_cast<number_float_t>(0)) op (detail::compare_integer_with_float(rhs.m_data.m_value.number_integer, lhs.m_data.m_value.number_float)); \
     }                                                                                                    \
     else if (lhs_type == value_t::number_unsigned && rhs_type == value_t::number_float)                  \
     {                                                                                                    \
-        return static_cast<number_float_t>(lhs.m_data.m_value.number_unsigned) op rhs.m_data.m_value.number_float;     \
+        return (detail::compare_integer_with_float(lhs.m_data.m_value.number_unsigned, rhs.m_data.m_value.number_float)) op (static_cast<number_float_t>(0)); \
     }                                                                                                    \
     else if (lhs_type == value_t::number_float && rhs_type == value_t::number_unsigned)                  \
     {                                                                                                    \
-        return lhs.m_data.m_value.number_float op static_cast<number_float_t>(rhs.m_data.m_value.number_unsigned);     \
+        return (static_cast<number_float_t>(0)) op (detail::compare_integer_with_float(rhs.m_data.m_value.number_unsigned, lhs.m_data.m_value.number_float)); \
     }                                                                                                    \
     else if (lhs_type == value_t::number_unsigned && rhs_type == value_t::number_integer)                \
     {                                                                                                    \
```

## Clusters of PR #5459 to label

### 5459-C1: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_01.cpp
- First difference (old -> new): `x==y: 1` -> `x==y: 0`
- Old version: output: x==y: 1 | y==z: 1 | x==z: 0
- New version: output: x==y: 0 | y==z: 0 | x==z: 0

Representative program `gen_01.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json x = 9223372036854775806LL;
    nlohmann::json y = 9223372036854775808.0;
    nlohmann::json z = 9223372036854775807LL;
    std::cout << "x==y: " << (x == y) << '\n';
    std::cout << "y==z: " << (y == z) << '\n';
    std::cout << "x==z: " << (x == z) << '\n';
}
```

### 5459-C2: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_02.cpp
- First difference (old -> new): `x<y: 0` -> `x<y: 1`
- Old version: output: x<y: 0 | y<z: 0 | x<z: 1
- New version: output: x<y: 1 | y<z: 0 | x<z: 1

Representative program `gen_02.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json x = 9223372036854775806LL;
    nlohmann::json y = 9223372036854775808.0;
    nlohmann::json z = 9223372036854775807LL;
    std::cout << "x<y: " << (x < y) << '\n';
    std::cout << "y<z: " << (y < z) << '\n';
    std::cout << "x<z: " << (x < z) << '\n';
}
```

### 5459-C3: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_03.cpp
- First difference (old -> new): `u < f: 0` -> `u < f: 1`
- Old version: output: u < f: 0 | u == f: 1 | f > u: 0
- New version: output: u < f: 1 | u == f: 0 | f > u: 1

Representative program `gen_03.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json u = 18446744073709551615ULL;
    nlohmann::json f = 18446744073709551616.0;
    std::cout << "u < f: " << (u < f) << '\n';
    std::cout << "u == f: " << (u == f) << '\n';
    std::cout << "f > u: " << (f > u) << '\n';
}
```

### 5459-C4: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_09.cpp
- First difference (old -> new): `neg y < z: 0` -> `neg y < z: 1`
- Old version: output: neg x < y: 0 | neg y < z: 0 | neg x < z: 0
- New version: output: neg x < y: 0 | neg y < z: 1 | neg x < z: 0

Representative program `gen_09.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json x = -9223372036854775806LL;
    nlohmann::json y = -9223372036854775808.0;
    nlohmann::json z = -9223372036854775807LL;
    std::cout << "neg x < y: " << (x < y) << '\n';
    std::cout << "neg y < z: " << (y < z) << '\n';
    std::cout << "neg x < z: " << (x < z) << '\n';
}
```

### 5459-C5: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_14.cpp
- First difference (old -> new): `equiv(x,y): 1` -> `equiv(x,y): 0`
- Old version: output: equiv(x,y): 1 | equiv(y,z): 1 | equiv(x,z): 0
- New version: output: equiv(x,y): 0 | equiv(y,z): 0 | equiv(x,z): 0

Representative program `gen_14.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json x = 9223372036854775806LL;
    nlohmann::json y = 9223372036854775808.0;
    nlohmann::json z = 9223372036854775807LL;
    auto equiv = [](const nlohmann::json& a, const nlohmann::json& b) {
        return !(a < b) && !(b < a);
    };
    std::cout << "equiv(x,y): " << equiv(x, y) << '\n';
    std::cout << "equiv(y,z): " << equiv(y, z) << '\n';
    std::cout << "equiv(x,z): " << equiv(x, z) << '\n';
}
```

### 5459-C6: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_15.cpp
- First difference (old -> new): `map size: 2` -> `map size: 3`
- Old version: output: map size: 2
- New version: output: map size: 3

Representative program `gen_15.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <map>
int main() {
    std::map<nlohmann::json, std::string> my_map;
    my_map[9223372036854775806LL] = "x";
    my_map[9223372036854775808.0] = "y";
    my_map[9223372036854775807LL] = "z";
    std::cout << "map size: " << my_map.size() << '\n';
}
```

### 5459-C7: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_17.cpp
- First difference (old -> new): `y == x: 1` -> `y == x: 0`
- Old version: output: y == x: 1 | y == z: 1 | y > x: 0
- New version: output: y == x: 0 | y == z: 0 | y > x: 1

Representative program `gen_17.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json j_float = 9223372036854775808.0;
    nlohmann::json j_int1 = 9223372036854775806LL;
    nlohmann::json j_int2 = 9223372036854775807LL;
    std::cout << "y == x: " << (j_float == j_int1) << '\n';
    std::cout << "y == z: " << (j_float == j_int2) << '\n';
    std::cout << "y > x: " << (j_float > j_int1) << '\n';
}
```

### 5459-C8: PR #5459, Compare integers with floats exactly instead of widening the integer

- Changed library files: include/nlohmann/detail/value_t.hpp, include/nlohmann/json.hpp
- Cluster: output_diff, 1 program(s): gen_20.cpp
- First difference (old -> new): `<: 0` -> `<: 1`
- Old version: output: <: 0 | <=: 1 | >: 0 | >=: 1 | ==: 1 | !=: 0
- New version: output: <: 1 | <=: 1 | >: 0 | >=: 0 | ==: 0 | !=: 1

Representative program `gen_20.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json a = 9223372036854775806LL;
    nlohmann::json b = 9223372036854775808.0;
    std::cout << "<: " << (a < b) << '\n';
    std::cout << "<=: " << (a <= b) << '\n';
    std::cout << ">: " << (a > b) << '\n';
    std::cout << ">=: " << (a >= b) << '\n';
    std::cout << "==: " << (a == b) << '\n';
    std::cout << "!=: " << (a != b) << '\n';
}
```

---

- PR: https://github.com/nlohmann/json/pull/5758

### Pull request #5758: Add with_*_t alias templates to create basic_json types with changed template parameters

#### Description
Adds member alias templates to `basic_json` that create a `basic_json` type with one of its template parameters replaced, so you don't have to spell out all eleven:

```cpp
using my_json = nlohmann::json::with_string_t<my_string>;
// instead of
using my_json = nlohmann::basic_json<std::map, std::vector, my_string, bool, std::int64_t, std::uint64_t,
                                     double, std::allocator, nlohmann::adl_serializer, std::vector<std::uint8_t>>;
```

Aliases: `with_object_t`, `with_array_t`, `with_string_t`, `with_boolean_t`, `with_integers_t<I, U>`, `with_float_t`, `with_allocator_t`, `with_json_serializer_t`, `with_binary_t`, `with_base_class_t`. Together they cover all template parameters. They are members, so they also work from `ordered_json` or any other specialization and keep its other parameters.

This takes over #3898 by @barcode, which went stale. Their commit is included with them as author. On top of it, following the review in #3898:

- `with_changed_*_t` is renamed to the shorter `with_*_t`.
- The separate signed and unsigned integer aliases are merged into `with_integers_t<I, U>` (@gregmarr's suggestion), because the two are usually changed together.
- New documentation page `api/basic_json/with_t.md` with an example, linked from the `basic_json` index and `mkdocs.yml`.
- `std::is_same` tests for every alias in `unit-udt.cpp`, including one that checks `ordered_json::with_string_t` keeps `ordered_map`.
- Tests and examples that spelled out the full parameter list now use the aliases.

Supersedes #3898. Thanks @barcode!

#### Public API

Only additions: ten new public member alias templates on `basic_json`. Nothing existing changes. No breaking changes.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

#### Commit message
* Add helper types to make it easier to create a basic_json type with modified template parameters

Signed-off-by: Niels Lohmann <mail@nlohmann.me>

* Rename with_changed_*_t aliases to with_*_t and merge integer/unsigned aliases

Per review discussion on #3898 between gregmarr and nlohmann:
- rename with_changed_X_t to with_X_t for brevity
- replace the separate with_changed_integer_t/with_changed_unsigned_t
  aliases with a single with_integers_t<NumberIntegerType2, NumberUnsignedType2>
- add @sa doc comment links for the upcoming documentation page

Co-authored-by: Raphael Grimm <1005058+barcode@users.noreply.github.com>
Signed-off-by: Niels Lohmann <mail@nlohmann.me>

* Add documentation for the with_*_t member alias templates

Add docs/mkdocs/docs/api/basic_json/with_t.md documenting with_object_t,
with_array_t, with_string_t, with_boolean_t, with_integers_t, with_float_t,
with_allocator_t, with_json_serializer_t, with_binary_t and with_base_class_t,
with an accompanying example, and link the page from the basic_json member
types list and the mkdocs navigation.

Co-authored-by: Raphael Grimm <1005058+barcode@users.noreply.github.com>
Signed-off-by: Niels Lohmann <mail@nlohmann.me>

* Add tests for the with_*_t member alias templates

Check with std::is_same that each with_*_t alias produces the expected
basic_json type, and that with_string_t keeps nlohmann::ordered_map as
the object type when used on ordered_json.

Co-authored-by: Raphael Grimm <1005058+barcode@users.noreply.github.com>
Signed-off-by: Niels Lohmann <mail@nlohmann.me>

* Fix with_t nav entry and document chaining of the with_*_t aliases

Indent the with_t entry in mkdocs.yml so it is listed under basic_json,
explain that the aliases can be chained and work on ordered_json, and
test both, including json::with_object_t<ordered_map> == ordered_json.

Signed-off-by: Niels Lohmann <mail@nlohmann.me>

* Add docset entry for basic_json::with_t

Signed-off-by: Niels Lohmann <mail@nlohmann.me>

--------
[... truncated, 169 more characters]

#### Discussion before merge
- gregmarr: Because this is a nested template type, these can chain.  This is not obvious and should probably be called out with an example.  Also, that it can start with `ordered_json` as well.

```
  using my_json = nlohmann::json::with_integers_t<int, unsigned int>::with_float_t<float>;
```

I did verify that  `nlohmann::json::with_object_t<nlohmann::ordered_map>` and `nlohmann::ordered_json` are the same type, as least as far as `typeid().name()` is concerned.  That's what I would expect.
- nlohmann: Good point, thanks for checking. 8ab8fa934 adds a paragraph to `with_t.md` explaining that the aliases are members of every `basic_json` specialization (including `ordered_json`), so they can be chained:

```cpp
using my_json = nlohmann::json::with_integers_t<int, unsigned int>::with_float_t<float>;
```

It also notes that the order of chained aliases does not matter and that `json::with_object_t<nlohmann::ordered_map>` is `ordered_json`. These are now checked with `std::is_same` in `unit-udt.cpp` (both chaining orders, and `json` ↔ `ordered_json` in both directions).

*(Written by Claude Code.)*
- gregmarr: Seems weird that this isn't indented.  Intentional?
- nlohmann: Not intentional, thanks — the entry ended up at the top level of `nav`. Fixed in 8ab8fa934.

*(Written by Claude Code.)*

#### Changed functions (from changes.py)
- nlohmann::basic_json (public)
- nlohmann::basic_json::with_allocator_t (public)
- nlohmann::basic_json::with_array_t (public)
- nlohmann::basic_json::with_base_class_t (public)
- nlohmann::basic_json::with_binary_t (public)
- nlohmann::basic_json::with_boolean_t (public)
- nlohmann::basic_json::with_float_t (public)
- nlohmann::basic_json::with_integers_t (public)
- nlohmann::basic_json::with_json_serializer_t (public)
- nlohmann::basic_json::with_object_t (public)
- nlohmann::basic_json::with_string_t (public)

#### Diff of the library source (before -> after)
```diff
diff --git a/include/nlohmann/json.hpp b/include/nlohmann/json.hpp
index 8cf3f8397..4eeb326b8 100644
--- a/include/nlohmann/json.hpp
+++ b/include/nlohmann/json.hpp
@@ -226,6 +226,70 @@ class basic_json // NOLINT(cppcoreguidelines-special-member-functions,hicpp-spec
     /// SAX interface type, see @ref nlohmann::json_sax
     using json_sax_t = json_sax<basic_json>;
 
+    ////////////////////////////////////////////////////////////////////////////////
+    // utility templates to create a json type with different template parameters //
+    ////////////////////////////////////////////////////////////////////////////////
+
+    /// Json type using a different type for storing objects
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<template<typename, typename, typename...> class ObjectType2>
+    using with_object_t = basic_json<ObjectType2, ArrayType, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type for storing arrays
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<template<typename, typename...> class ArrayType2>
+    using with_array_t =  basic_json<ObjectType, ArrayType2, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type for storing strings
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<class StringType2>
+    using with_string_t =  basic_json<ObjectType, ArrayType, StringType2, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type for storing booleans
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<class BooleanType2>
+    using with_boolean_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType2,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using different types for storing signed and unsigned integers
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<class NumberIntegerType2, class NumberUnsignedType2>
+    using with_integers_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType,
+          NumberIntegerType2, NumberUnsignedType2, NumberFloatType, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type for storing floating point numbers
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<class NumberFloatType2>
+    using with_float_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType2, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type as base allocator
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<template<typename> class AllocatorType2>
+    using with_allocator_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType2, JSONSerializer, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type as json serializer
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<template<typename, typename = void> class JSONSerializer2>
+    using with_json_serializer_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer2, BinaryType, CustomBaseClass>;
+
+    /// Json type using a different type for storing binary data
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<class BinaryType2>
+    using with_binary_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer, BinaryType2, CustomBaseClass>;
+
+    /// Json type using a different type as base class
+    /// @sa https://json.nlohmann.me/api/basic_json/with_t/
+    template<class CustomBaseClass2>
+    using with_base_class_t =  basic_json<ObjectType, ArrayType, StringType, BooleanType,
+          NumberIntegerType, NumberUnsignedType, NumberFloatType, AllocatorType, JSONSerializer, BinaryType, CustomBaseClass2>;
+
     ////////////////
     // exceptions //
     ////////////////
```

## Clusters of PR #5758 to label

### 5758-C1: PR #5758, Add with_*_t alias templates to create basic_json types with changed template parameters

- Changed library files: include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on old), 13 program(s): gen_12.cpp, gen_13.cpp, gen_14.cpp, gen_15.cpp, gen_16.cpp, gen_17.cpp
- Old version: compile error: ‘with_float_t’ in ‘using nlohmann::json_abi_v3_12_0::json = class nlohmann::json_abi_v3_12_0::basic_json<>’ {aka ‘class nlohmann::json_abi_v
- New version: output: 1 | 1 | 5

Representative program `gen_12.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <cstdint>
#include <type_traits>
#include <iostream>

int main() {
    using my_json = nlohmann::json::with_float_t<float>::with_integers_t<int, unsigned int>;
    std::cout << std::is_same<typename my_json::number_integer_t, int>::value << "\n";
    std::cout << std::is_same<typename my_json::number_float_t, float>::value << "\n";
    my_json j = 5;
    std::cout << j.dump() << "\n";
}
```

### 5758-C2: PR #5758, Add with_*_t alias templates to create basic_json types with changed template parameters

- Changed library files: include/nlohmann/json.hpp
- Cluster: output_diff, 8 program(s): gen_26.cpp, gen_27.cpp, gen_28.cpp, gen_29.cpp, gen_31.cpp, gen_32.cpp
- First difference (old -> new): `supported: 0` -> `supported: 1`
- Old version: output: supported: 0
- New version: output: supported: 1 | 1 | "hello"

Representative program `gen_26.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <string>
#include <type_traits>
#include <iostream>

struct custom_string : public std::string {
    using std::string::string;
};

template <class T, class = void>
struct can_use_with_string : std::false_type {};

template <class T>
struct can_use_with_string<T, std::void_t<typename T::template with_string_t<custom_string>>> : std::true_type {};

template <class T>
void probe() {
    std::cout << "supported: " << can_use_with_string<T>::value << "\n";
    if constexpr (can_use_with_string<T>::value) {
        using my_json = typename T::template with_string_t<custom_string>;
        std::cout << std::is_same<typename my_json::string_t, custom_string>::value << "\n";
        my_json j = "hello";
        std::cout << j.dump() << "\n";
    }
}

int main() {
    probe<nlohmann::json>();
}
```

### 5758-C3: PR #5758, Add with_*_t alias templates to create basic_json types with changed template parameters

- Changed library files: include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_06.cpp
- Old version: compile error: ‘with_float_t’ in ‘using nlohmann::json_abi_v3_12_0::json = class nlohmann::json_abi_v3_12_0::basic_json<>’ {aka ‘class nlohmann::json_abi_v
- New version: compile error: unable to find numeric literal operator ‘operator""m’

Representative program `gen_06.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <type_traits>
#include <iostream>

int main() {
    using my_json = nlohmann::json::with_float_t<long double>;
    std::cout << std::is_same<typename my_json::number_float_t, long double>::value << "\n";
    my_json j = 3.14m;
    std::cout << j.dump() << "\n";
}
```

### 5758-C4: PR #5758, Add with_*_t alias templates to create basic_json types with changed template parameters

- Changed library files: include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_07.cpp
- Old version: compile error: ‘with_allocator_t’ in ‘using nlohmann::json_abi_v3_12_0::json = class nlohmann::json_abi_v3_12_0::basic_json<>’ {aka ‘class nlohmann::json_a
- New version: compile error: wrong number of template arguments (1, should be 2)

Representative program `gen_07.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <memory>
#include <type_traits>
#include <iostream>

int main() {
    using my_json = nlohmann::json::with_allocator_t<std::allocator>;
    std::cout << std::is_same<typename my_json::allocator_type<my_json>::value_type, my_json>::value << "\n";
    my_json j = "test";
    std::cout << j.dump() << "\n";
}
```

### 5758-C5: PR #5758, Add with_*_t alias templates to create basic_json types with changed template parameters

- Changed library files: include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_08.cpp
- Old version: compile error: ‘with_json_serializer_t’ in ‘using nlohmann::json_abi_v3_12_0::json = class nlohmann::json_abi_v3_12_0::basic_json<>’ {aka ‘class nlohmann::
- New version: compile error: invalid use of template-name ‘nlohmann::json_abi_v3_12_0::basic_json<>::json_serializer’ without an argument list

Representative program `gen_08.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <type_traits>
#include <iostream>

int main() {
    using my_json = nlohmann::json::with_json_serializer_t<nlohmann::adl_serializer>;
    std::cout << std::is_same<typename my_json::json_serializer, nlohmann::adl_serializer<void, void>>::value << "\n";
    my_json j = 123;
    std::cout << j.dump() << "\n";
}
```

---

- PR: https://github.com/nlohmann/json/pull/5890

### Pull request #5890: json_view: comparison without temporaries and a faster image float check

#### Description
1. **Compare json_view values without a vector per container and a `basic_json` per number.**
   - Objects are compared in a lockstep walk over the equal text, where the member order matches.
   - A type and array-size pre-check comes first.
   - The member vectors grow geometrically.
2. **Check the float tokens of a json_document image without a sort and a scan of every character.**
   - The tokens are sorted only when they are unsorted.
   - The recorded float shape is checked 8 digits per step.
3. **No per-object allocations when `ordered_json` objects are resolved.**
   - Duplicate keys are resolved in one working vector owned by the comparison, whose capacity is reused. Before, each compared object allocated one vector, or two per side when the key order differs.
   - Objects with unique keys need no working memory at all.

#### Numbers

Instructions vs develop (Linux GCC 13 / Clang 18):

| case | change |
|---|---|
| `==` of equal copies, twitter | -49 % / -52 % |
| `==` of equal copies, citm | -90 % / -89 % |
| `==` of equal copies, jeopardy | -85 % |
| `ordered_json` documents | -89 ... -91 % |
| editable documents | -46 ... -88 % |
| view against `json` | -14 ... -66 % |
| `load(image_check::full)` canada | -50 % / -42 % |
| `load(image_check::full)` twitter | -31 % / -35 % |

Commit 3 alone, on top of commits 1–2, in instructions (callgrind, GCC 13 / Clang 18), with timings from the A/B harness on the VPS:

| case | instructions | time |
|---|---|---|
| `ordered_json` view `==` `ordered_json`, twitter | -6.1 % / -5.9 % | -5.2 % |
| `ordered_json`, 20,000 small objects with a duplicate key | -23 ... -26 % | -31 % |
| all other rows (`json`, citm, canada, view `==` view) | -1.2 ... +0.3 % | — |

#### Validation

- **Sweep:** one difference placed at about 1,900 positions in 7 documents, for 5 comparison kinds, gives the same results as develop.
  - No placement is slower beyond noise, with one exception: a difference in the first token of an ordered editable document is +3 ... 8 % slower (about 10 ns of 220 ns), with fewer instructions.
- **Fuzzed differential check:** comparison, and image save/load, with corrupted images, equal to develop.
- All json_view unit tests with ASan/UBSan, in C++11 and C++20.
- Commit 3: a new test of `ordered_json` objects with duplicate keys (3 to 40 members, keys in either order, many objects in one comparison) against `ordered_json`; the full suite with ASan/UBSan.
- All commits build on their own, and each commit's `single_include` is a fresh `make amalgamate`.

#### Public API

No breaking changes.

Written by Claude Code on behalf of @nlohmann.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

#### Commit message
* Compare json_view values without a vector per container and a basic_json per number

operator== of views (view/view, view/json, and editable documents) built two
vectors of members for every object it entered, sorted them with stable_sort
for every object, and converted each number to a basic_json value. It now:

- keeps the members of all open objects in one vector (reserved with
  geometric growth, so that nested objects do not reallocate), and orders
  them by insertion sort for up to 16 members, or not at all when the keys
  ascend already;
- compares numbers of one type directly, and builds a basic_json only for
  numbers of different types;
- compares short texts (keys, numbers, most strings) with two overlapping
  loads (bytes_equal(), in node.hpp);
- first walks both documents in lockstep, in the order of their text, which
  finds most pairs of equal values without the work of the comparison. The
  walk only enters an object if the comparison would visit its members in the
  same order (the object type keeps the order, the keys ascend, or all values
  are scalars), so a difference is never found later than before, and it
  records the containers it found different, so that the comparison does not
  walk them again;
- rejects values of different types and arrays of different sizes before any
  of this, and, for an object type that keeps the order, objects whose first
  (up to four) members have different keys, which ends a comparison that
  differs near the start without preparing the members.

Results are unchanged: numbers compare by value across types, duplicate keys
resolve as parse() resolves them, and objects compare in document order for
ordered_json and by key otherwise.

Instructions of one comparison of a document with an equal copy, macOS arm64
(develop -> now), json_document / ordered_json_document / editable:

  twitter    16.1M -> 7.0M   17.7M -> 1.5M    16.6M -> 7.3M
  citm       45.0M -> 3.4M   47.0M -> 3.2M    45.7M -> 4.3M
  canada    111.
[... truncated, 7014 more characters]

#### Discussion before merge
- github-advanced-security[bot]: ## Flawfinder / Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

misc/open:Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

[Show more details](https://github.com/nlohmann/json/security/code-scanning/1031)
- github-advanced-security[bot]: ## Flawfinder / Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

misc/open:Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

[Show more details](https://github.com/nlohmann/json/security/code-scanning/1032)
- github-advanced-security[bot]: ## Flawfinder / Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

misc/open:Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

[Show more details](https://github.com/nlohmann/json/security/code-scanning/1033)
- github-advanced-security[bot]: ## Flawfinder / Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

misc/open:Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

[Show more details](https://github.com/nlohmann/json/security/code-scanning/1034)
- github-advanced-security[bot]: ## Flawfinder / Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

misc/open:Check when opening files - can an attacker redirect it (via symlinks), force the opening of special file type (e.g., device files), move things around to create a race condition, control its ancestors, or change its contents? (CWE-362).

[Show more details](https://github.com/nlohmann/json/security/code-scanning/1030)
- nlohmann: False positive: this is the comparison cursor's own `open(cursor&)` method, not a file function. Renamed it to `enter()` in 89bd5d63e.

_🤖 Addressed by [Claude Code](https://claude.com/claude-code)_

#### Headers the programs must include
- Also write #include <nlohmann/json_view.hpp>. The json_view feature (json_document, json_view and their image loading and editing API) is declared only in this header; nlohmann/json.hpp does not include it, so without this line those names do not exist. Use only names you can see in the diff or the context below.

#### Changed functions (from changes.py)
- nlohmann::detail::view::equal(const A &, const B &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::view_side::members(std::vector<std::pair<...>> &, bool) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::check_float_ranges(std::vector<float_range> &, const unsigned char *) (private); reached from the public API through: nlohmann::basic_json_document::load(std::vector<std::uint8_t> &&, const image_check), nlohmann::basic_json_document::load(const std::uint8_t *, std::size_t, const image_check)
- nlohmann::detail::view::view_side (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::json_side::members(std::vector<std::pair<...>> &, bool) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::scan_number_token(const unsigned char *, std::size_t, number_token &) (private); reached from the public API through: nlohmann::basic_json_document::load(std::vector<std::uint8_t> &&, const image_check), nlohmann::basic_json_document::load(const std::uint8_t *, std::size_t, const image_check)
- nlohmann::detail::view::check_distinct_ranges(std::vector<byte_range> &, Check) (private); reached from the public API through: nlohmann::basic_json_document::load(std::vector<std::uint8_t> &&, const image_check), nlohmann::basic_json_document::load(const std::uint8_t *, std::size_t, const image_check)
- nlohmann::detail::view::json_side::m_json (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::resolve_members(std::vector<std::pair<StringView, Side>> &, std::size_t, bool, std::vector<std::uint32_t> &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::resolve_indices(const Entry *, std::size_t, bool, std::vector<std::uint32_t> &, std::vector<std::uint32_t> &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::same(const node *, const node *, unsigned int) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::bytes_equal(const char *, const char *, std::size_t) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::all_digits(const unsigned char *, std::size_t) (private); reached from the public API through: nlohmann::basic_json_document::load(std::vector<std::uint8_t> &&, const image_check), nlohmann::basic_json_document::load(const std::uint8_t *, std::size_t, const image_check)
- nlohmann::detail::view::sort_by_key(std::uint32_t *, std::size_t, const Entry *) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::certainly_equal(const view_side<BasicJsonType, ViewA> &, const view_side<BasicJsonType, ViewB> &, lockstep_path &, bool) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::keys_differ_early(const SideA &, const SideB &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::visits_in_order(const node *) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::bytes_less(const char *, std::size_t, const char *, std::size_t) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::digit_run(const unsigned char *, const unsigned char *) (private); reached from the public API through: nlohmann::basic_json_document::load(std::vector<std::uint8_t> &&, const image_check), nlohmann::basic_json_document::load(const std::uint8_t *, std::size_t, const image_check)
- nlohmann::detail::view::lockstep::members(const node *, const node *, unsigned int) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::elements(const node *, const node *, unsigned int, lockstep_path::entry &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::plain_float_token(const unsigned char *, std::size_t, std::uint16_t) (private); reached from the public API through: nlohmann::basic_json_document::load(std::vector<std::uint8_t> &&, const image_check), nlohmann::basic_json_document::load(const std::uint8_t *, std::size_t, const image_check)
- nlohmann::detail::view::lockstep_path (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::same_keys(const EntryA *, const EntryB *, std::size_t) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::resume_array(const lockstep_path &, const view_side<BasicJsonType, ViewA> &, const view_side<BasicJsonType, ViewB> &, typename view_side<BasicJsonType, ViewA>::cursor &, typename view_side<BasicJsonType, ViewB>::cursor &, std::size_t &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::record(const lockstep_path::entry &, unsigned int) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::reserve_more(std::vector<T> &, std::size_t) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::first_keys(string_view_t *, std::size_t) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::json_side::take(cursor &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::certainly_equal(const A &, const B &, lockstep_path &, bool) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::floats_equal(const A &, const B &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::floats_equal(const view_side<BasicJsonType, ViewA> &, const view_side<BasicJsonType, ViewB> &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::key_less(const Key &, const Key &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::keys_differ_early(const SideA &, const SideB &, std::false_type) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::keys_differ_early(const SideA &, const SideB &, std::true_type) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::view_side::take(cursor &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::json_side::boolean() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::enter(cursor &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::first_keys(string_view_t *, std::size_t) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::floating() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::integer() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::unsigned_integer() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::lockstep::scalar_values_only(const node *, std::false_type) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::scalar_values_only(const node *, std::true_type) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::budget() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::levels() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::view_side::boolean() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::document() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::float_token() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::floating() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::integer() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::unsigned_integer() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::value_node() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::json_side::cursor (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::lockstep::lockstep<EA, EB>(const document_data &, const document_data &, lockstep_path &, bool) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::entry (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::lockstep_path(entry *) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::resume_array(const lockstep_path &, const A &, const B &, CursorA &, CursorB &, std::size_t &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::view_side::cursor (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::view_side<BasicJsonType, View>() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::enter(cursor &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::basic_json_view::is_editable (private); reached from the public API through: nlohmann::basic_json_view::back(), nlohmann::basic_json_view::count(string_view_t), nlohmann::basic_json_view::dump(const int, const char, const bool, const number_format), nlohmann::basic_json_view::materialize(), nlohmann::basic_json_view::at(size_type), nlohmann::basic_json_view::operator[](size_type), nlohmann::basic_json_view::contains(string_view_t), nlohmann::basic_json_view::find(string_view_t), nlohmann::basic_json_view::at(string_view_t), nlohmann::basic_json_view::operator[](string_view_t)
- nlohmann::detail::view::document_order (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::equal::frame::array_a (private)
- nlohmann::detail::view::equal::frame::array_b (private)
- nlohmann::detail::view::equal::frame::base_a (private)
- nlohmann::detail::view::equal::frame::base_b (private)
- nlohmann::detail::view::equal::frame::count (private)
- nlohmann::detail::view::equal::frame::cursor_a (private)
- nlohmann::detail::view::equal::frame::cursor_b (private)
- nlohmann::detail::view::equal::frame::index_a (private)
- nlohmann::detail::view::equal::frame::index_b (private)
- nlohmann::detail::view::equal::frame::index_mark (private)
- nlohmann::detail::view::json_side::cursor::it (private)
- nlohmann::detail::view::json_side::json_side<BasicJsonType, StringView>() (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::number_float_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::number_integer_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::json_side::number_unsigned_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::keys_differ_early::string_view_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::m_a (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::m_b (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::m_ordered (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::m_path (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::nav_a (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep::nav_b (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::entry::a (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::entry::b (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::entry::element_a (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::entry::element_b (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::entry::index (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::length (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::next (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::nodes (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::lockstep_path::resume (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::resolve_members::entry (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &)
- nlohmann::detail::view::view_side::cursor::pos (private)
- nlohmann::detail::view::view_side::is_editable (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::nav (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::number_float_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::number_integer_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::number_unsigned_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::view_side::elements(std::vector<view_side<BasicJsonType, View>> &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::json_side::elements(std::vector<json_side<BasicJsonType, StringView>> &) (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::view_side::members::member (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::detail::view::editor (private); reached from the public API through: nlohmann::basic_json_document::erase(view_type, string_view_t), nlohmann::basic_json_document::push_back(view_type, V &&), nlohmann::basic_json_document::set(view_type, V &&), nlohmann::basic_json_document::set(view_type, string_view_t, V &&), nlohmann::basic_json_document::erase(view_type, I), nlohmann::basic_json_document::insert(view_type, I, V &&), nlohmann::basic_json_document::set(view_type, I, V &&)
- nlohmann::detail::view::equal::frame::elements_a (private)
- nlohmann::detail::view::equal::frame::elements_b (private)
- nlohmann::detail::view::equal::frame::members_a (private)
- nlohmann::detail::view::equal::frame::members_b (private)
- nlohmann::detail::view::equal::frame::next (private)
- nlohmann::detail::view::json_side::string_view_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &)
- nlohmann::detail::view::view_side::members::member::key (private)
- nlohmann::detail::view::view_side::members::member::position (private)
- nlohmann::detail::view::view_side::members::member::value (private)
- nlohmann::detail::view::view_side::string_view_t (private); reached from the public API through: nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, M> &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const BasicJsonType &), nlohmann::operator==(const basic_json_view<BasicJsonType, Mode> &, const basic_json_view<BasicJsonType, Mode> &)
- nlohmann::basic_json_view (public)

#### Diff of the library source (before -> after)
```diff
diff --git a/include/nlohmann/detail/view/compare.hpp b/include/nlohmann/detail/view/compare.hpp
index 8ca6058f0..96a14efbb 100644
--- a/include/nlohmann/detail/view/compare.hpp
+++ b/include/nlohmann/detail/view/compare.hpp
@@ -8,14 +8,22 @@
 
 #pragma once
 
-#include <algorithm> // sort, stable_sort
+#include <algorithm> // is_sorted, sort, stable_sort
+#include <array> // array
 #include <cstddef> // size_t
+#include <cstdint> // int64_t, uint32_t, uint64_t
+#include <cstring> // memcpy
+#include <functional> // equal_to
 #include <string> // string
-#include <utility> // move, pair
+#include <utility> // move, pair, swap
 #include <vector> // vector
 
 #include <nlohmann/json.hpp>
+#include <nlohmann/detail/view/document_data.hpp>
 #include <nlohmann/detail/view/macro_scope.hpp>
+#include <nlohmann/detail/view/node.hpp>
+#include <nlohmann/detail/view/number.hpp>
+#include <nlohmann/detail/view/string_ref.hpp>
 
 NLOHMANN_JSON_NAMESPACE_BEGIN
 namespace detail
@@ -30,17 +38,355 @@ namespace view
 // value, at the position of the first occurrence), and in document order if
 // the object type keeps an order (ordered_json), by key otherwise.
 
+/// whether n bytes are equal; the short texts of JSON (keys, numbers, most
+/// strings) are compared by two overlapping loads instead of a library call
+NLOHMANN_VIEW_ALWAYS_INLINE bool bytes_equal(const char* x, const char* y, std::size_t n) noexcept
+{
+    const auto load8 = [](const char* p)
+    {
+        std::uint64_t v = 0;
+        std::memcpy(&v, p, sizeof(v));
+        return v;
+    };
+    const auto load4 = [](const char* p)
+    {
+        std::uint32_t v = 0;
+        std::memcpy(&v, p, sizeof(v));
+        return v;
+    };
+    if (n >= 8)
+    {
+        for (std::size_t i = 0; i + 8 < n; i += 8)
+        {
+            if (load8(x + i) != load8(y + i))
+            {
+                return false;
+            }
+        }
+        return load8(x + n - 8) == load8(y + n - 8);
+    }
+    if (n >= 4)
+    {
+        return load4(x) == load4(y) && load4(x + n - 4) == load4(y + n - 4);
+    }
+    for (std::size_t i = 0; i < n; ++i)
+    {
+        if (x[i] != y[i])
+        {
+            return false;
+        }
+    }
+    return true;
+}
+
+/// whether the n1 bytes at x are before the n2 bytes at y (memcmp() order, then the shorter first);
+/// the first difference is found eight bytes at a time
+NLOHMANN_VIEW_ALWAYS_INLINE bool bytes_less(const char* x, std::size_t n1, const char* y, std::size_t n2) noexcept
+{
+    const std::size_t n = n1 < n2 ? n1 : n2;
+    std::size_t i = 0;
+    for (; i + 8 <= n; i += 8)
+    {
+        const std::uint64_t u = read_eight_bytes(x + i);
+        const std::uint64_t v = read_eight_bytes(y + i);
+        if (u != v)
+        {
+            const auto shift = static_cast<unsigned>(count_trailing_zeros(u ^ v)) & ~7u; // (the first byte that differs)
+            return ((u >> shift) & 0xFFu) < ((v >> shift) & 0xFFu);
+        }
+    }
+    for (; i < n; ++i)
+    {
+        if (x[i] != y[i])
+        {
+            return static_cast<unsigned char>(x[i]) < static_cast<unsigned char>(y[i]);
+        }
+    }
+    return n1 < n2;
+}
+
+/// whether the key a is before the key b
+template<typename Key>
+NLOHMANN_VIEW_ALWAYS_INLINE bool key_less(const Key& a, const Key& b) noexcept
+{
+    return bytes_less(a.data(), a.size(), b.data(), b.size());
+}
+
+/// sorts the indices order[0..n) of the members m by key; equal keys stay in
+/// document order (small objects with an insertion sort, which needs no memory)
+template<typename Entry>
+void sort_by_key(std::uint32_t* order, std::size_t n, const Entry* m)
+{
+    for (std::size_t i = 0; i < n; ++i)
+    {
+        order[i] = static_cast<std::uint32_t>(i);
+    }
+    if (n <= 16)
+    {
+        for (std::size_t i = 1; i < n; ++i)
+        {
+            const std::uint32_t x = order[i];
+            std::size_t j = i;
+            for (; j > 0 && key_less(m[x].first, m[order[j - 1]].first); --j)
+            {
+                order[j] = order[j - 1];
+            }
+            order[j] = x;
+        }
+    }
+    else
+    {
+        std::stable_sort(order, order + n, [m](std::uint32_t x, std::uint32_t y)
+        {
+            return key_less(m[x].first, m[y].first);
+        });
+    }
+}
+
+/// The members of an object as parse() keeps them: one per key, the last
+/// value at the position of the first occurrence, in the order of the
+/// comparison (sorted by key, or, if the object type keeps the order, the order
+/// of first occurrence). The members m[0..n) are in document order; this
+/// appends to out the indices of the member of each key that has its value
+/// (its last one), in the order of the comparison. Most objects have unique
+/// keys. scratch is working memory, kept by the caller so that its capacity
+/// is reused.
+template<typename Entry>
+void resolve_indices(const Entry* m, std::size_t n, bool ordered, std::vector<std::uint32_t>& out, std::vector<std::uint32_t>& scratch)
+{
+    const std::size_t start = out.size();
+    out.resize(start + n);
+    std::uint32_t* const order = out.data() + start;
+    sort_by_key(order, n, m);
+    if (!ordered)
+    {
+        // the last of each run of equal keys
+        std::size_t w = 0;
+        for (std::size_t i = 0; i < n;)
+        {
+            std::size_t last = i;
+            while (last + 1 < n && m[order[last + 1]].first == m[order[i]].first)
+            {
+                ++last;
+            }
+            order[w++] = order[last];
+            i = last + 1;
+        }
+        out.resize(start + w);
+        return;
+    }
+    // (document order) the value of the last occurrence at the first occurrence of each key
+    constexpr std::uint32_t none = 0xFFFFFFFFu;
+    bool any = false;
+    for (std::size_t i = 0; i < n;)
+    {
+        std::size_t last = i;
+        while (last + 1 < n && m[order[last + 1]].first == m[order[i]].first)
+        {
+            ++last;
+        }
+        if (last != i)
+        {
+            if (!any)
+            {
+                scratch.assign(n, none);
+                for (std::size_t k = 0; k < i; ++k)
+                {
+                    scratch[order[k]] = order[k];
+                }
+                any = true;
+            }
+            scratch[order[i]] = order[last]; // (stable: order[i] is the first occurrence)
+        }
+        else if (any)
+        {
+            scratch[order[i]] = order[i];
+        }
+        i = last + 1;
+    }
+    if (!any)
+    {
+        // unique keys: document order
+        for (std::size_t i = 0; i < n; ++i)
+        {
+            order[i] = static_cast<std::uint32_t>(i);
+        }
+        return;
+    }
+    std::size_t w = 0;
+    for (std::size_t i = 0; i < n; ++i)
+    {
+        if (scratch[i] != none)
+        {
+            order[w++] = scratch[i];
+        }
+    }
+    out.resize(start + w);
+}
+
+/// whether the keys of n members are the same, in the same order
+template<typename EntryA, typename EntryB>
+bool same_keys(const EntryA* a, const EntryB* b, std::size_t n)
+{
+    for (std::size_t i = 0; i < n; ++i)
+    {
+        if (!(a[i].first == b[i].first))
+        {
+            return false;
+        }
+    }
+    return true;
+}
+
+/// The members of an object as parse() keeps them (one per key: the last
+/// value at the position of the first occurrence), sorted by key or, if the
+/// object type keeps the order, in the order of first occurrence. The
+/// members are given in document order, at the end of m (from the position
+/// base on); most objects have unique keys, in which case they are only sorted
+/// (for small objects with an insertion sort, which keeps equal keys in order
+/// and needs no memory). scratch is working memory, kept by the caller.
+template<typename Side, typename StringView>
+void resolve_members(std::vector<std::pair<StringView, Side>>& m, std::size_t base, bool ordered, std::vector<std
[... truncated, 35710 more characters]
diff --git a/include/nlohmann/detail/view/image.hpp b/include/nlohmann/detail/view/image.hpp
index 545e04a6a..9e57082de 100644
--- a/include/nlohmann/detail/view/image.hpp
+++ b/include/nlohmann/detail/view/image.hpp
@@ -258,6 +258,81 @@ struct number_token
     bool is_float; ///< a fraction or an exponent
 };
 
+/// advance over ASCII digits, eight bytes at a time
+inline const unsigned char* digit_run(const unsigned char* p, const unsigned char* e) noexcept
+{
+    constexpr std::uint64_t ones = 0x0101010101010101ull;
+    while (e - p >= 8)
+    {
+        // (the digits become 0..9; a byte above 9, or with bit 7 set, is no digit. A carry
+        // out of a byte with bit 7 set only affects the bytes above, after the first one
+        // that count_trailing_zeros finds.)
+        const std::uint64_t x = read_eight_bytes(p) ^ (ones * 0x30u);
+        const std::uint64_t not_digit = ((x + (ones * 0x76u)) | x) & (ones * 0x80u);
+        if (not_digit != 0)
+        {
+            return p + (static_cast<std::size_t>(count_trailing_zeros(not_digit)) / 8);
+        }
+        p += 8;
+    }
+    while (p != e && is_digit(*p))
+    {
+        ++p;
+    }
+    return p;
+}
+
+/// whether the n bytes at p are ASCII digits (n > 0)
+inline bool all_digits(const unsigned char* p, std::size_t n) noexcept
+{
+    const auto digits = [](const unsigned char* q)
+    {
+        constexpr std::uint64_t ones = 0x0101010101010101ull;
+        const std::uint64_t x = read_eight_bytes(q) ^ (ones * 0x30u);
+        return (((x + (ones * 0x76u)) | x) & (ones * 0x80u)) == 0;
+    };
+    if (n >= 8)
+    {
+        for (std::size_t i = 0; i + 8 < n; i += 8)
+        {
+            if (!digits(p + i))
+            {
+                return false;
+            }
+        }
+        return digits(p + n - 8); // (overlapping the bytes before: they are digits)
+    }
+    for (std::size_t i = 0; i < n; ++i)
+    {
+        if (!is_digit(p[i]))
+        {
+            return false;
+        }
+    }
+    return true;
+}
+
+/// Whether a float token has the shape that the parser records for most of
+/// them: [-]digits.digits, with the numbers of digits of the node's layout
+/// (extra). Then the token is a number of that layout, and the general scan
+/// that follows is not needed.
+inline bool plain_float_token(const unsigned char* s, std::size_t len, std::uint16_t extra) noexcept
+{
+    const std::size_t int_digits = extra & 0xFFu;
+    const std::size_t frac_digits = extra >> 8u;
+    if (int_digits == 0 || int_digits >= 255 || frac_digits == 0 || frac_digits >= 255 || len == 0)
+    {
+        return false;
+    }
+    const std::size_t negative = *s == '-' ? 1 : 0;
+    if (len != negative + int_digits + 1 + frac_digits)
+    {
+        return false;
+    }
+    const unsigned char* const p = s + negative;
+    return !(int_digits > 1 && *p == '0') && p[int_digits] == '.' && all_digits(p, int_digits) && all_digits(p + int_digits + 1, frac_digits);
+}
+
 /// whether [s, s + len) is a JSON number (the grammar the parser accepts)
 inline bool scan_number_token(const unsigned char* s, std::size_t len, number_token& t)
 {
@@ -276,11 +351,7 @@ inline bool scan_number_token(const unsigned char* s, std::size_t len, number_to
     }
     else if (*p >= '1' && *p <= '9')
     {
-        do
-        {
-            ++p;
-        }
-        while (p != e && is_digit(*p));
+        p = digit_run(p + 1, e);
     }
     else
     {
@@ -292,10 +363,7 @@ inline bool scan_number_token(const unsigned char* s, std::size_t len, number_to
     if (p != e && *p == '.')
     {
         const unsigned char* const f0 = ++p;
-        while (p != e && is_digit(*p))
-        {
-            ++p;
-        }
+        p = digit_run(p, e);
         if (p == f0)
         {
             return false;
@@ -406,10 +474,15 @@ struct float_range
 template<typename Check>
 bool check_distinct_ranges(std::vector<byte_range>& ranges, Check check)
 {
-    std::sort(ranges.begin(), ranges.end(), [](const byte_range & a, const byte_range & b)
+    // (save() writes the ranges in the order of the nodes, which is sorted already)
+    const auto before = [](const byte_range & a, const byte_range & b)
     {
         return a.off != b.off ? a.off < b.off : a.len < b.len;
-    });
+    };
+    if (!std::is_sorted(ranges.begin(), ranges.end(), before))
+    {
+        std::sort(ranges.begin(), ranges.end(), before);
+    }
     std::size_t end = 0;
     for (std::size_t i = 0; i < ranges.size(); ++i)
     {
@@ -431,7 +504,8 @@ bool check_distinct_ranges(std::vector<byte_range>& ranges, Check check)
 /// record layouts that match it), tokens must not overlap.
 inline bool check_float_ranges(std::vector<float_range>& ranges, const unsigned char* text)
 {
-    std::sort(ranges.begin(), ranges.end(), [](const float_range & a, const float_range & b)
+    // (save() writes the tokens in the order of the nodes, which is sorted already)
+    const auto before = [](const float_range & a, const float_range & b)
     {
         if (a.off != b.off)
         {
@@ -442,7 +516,11 @@ inline bool check_float_ranges(std::vector<float_range>& ranges, const unsigned
             return a.len < b.len;
         }
         return a.extra < b.extra;
-    });
+    };
+    if (!std::is_sorted(ranges.begin(), ranges.end(), before))
+    {
+        std::sort(ranges.begin(), ranges.end(), before);
+    }
     std::size_t end = 0;
     std::size_t i = 0;
     while (i < ranges.size())
@@ -452,14 +530,18 @@ inline bool check_float_ranges(std::vector<float_range>& ranges, const unsigned
         {
             return false;
         }
-        number_token t{};
         const unsigned char* const s = text + r.off;
-        if (!scan_number_token(s, r.len, t) || !float_token_finite(s, r.len, t))
+        std::uint16_t layout = r.extra;
+        if (!plain_float_token(s, r.len, r.extra))
         {
-            return false;
+            number_token t{};
+            if (!scan_number_token(s, r.len, t) || !float_token_finite(s, r.len, t))
+            {
+                return false;
+            }
+            // the digit layout the parser records (or "many", as compaction writes it)
+            layout = float_layout(t);
         }
-        // the digit layout the parser records (or "many", as compaction writes it)
-        const std::uint16_t layout = float_layout(t);
         for (; i < ranges.size() && ranges[i].off == r.off && ranges[i].len == r.len; ++i)
         {
             if (ranges[i].extra != layout && ranges[i].extra != 0xFFFFu)
diff --git a/include/nlohmann/json_view.hpp b/include/nlohmann/json_view.hpp
index d413a55b9..0c6c7410b 100644
--- a/include/nlohmann/json_view.hpp
+++ b/include/nlohmann/json_view.hpp
@@ -763,8 +763,12 @@ class basic_json_view
     template<typename, view_mode> friend class basic_json_document;
     template<typename, view_mode> friend class basic_json_view;
     template<typename, typename> friend class detail::view::editor;
+    template<typename, typename> friend class detail::view::view_side;
     friend iterator;
 
+    /// whether the view is one of an editable document
+    static constexpr bool is_editable = Editable;
+
     basic_json_view(const document_data* d, const node* n) noexcept
         : m_doc(d), m_node(n)
     {}
```

## Clusters of PR #5890 to label

### 5890-C1: PR #5890, json_view: comparison without temporaries and a faster image float check

- Changed library files: include/nlohmann/detail/view/compare.hpp, include/nlohmann/detail/view/image.hpp, include/nlohmann/json_view.hpp
- Cluster: compile_diff (fails to compile on new), 19 program(s): gen_01.cpp, gen_02.cpp, gen_03.cpp, gen_06.cpp, gen_07.cpp, gen_08.cpp
- Old version: output: Equal: 1
- New version: compile error: ‘Editable’ was not declared in this scope

Representative program `gen_01.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <nlohmann/json_view.hpp>
#include <iostream>
int main() {
    try {
        nlohmann::ordered_json j1 = nlohmann::ordered_json::parse(R"({"a": 1, "b": 2, "a": 3})");
        nlohmann::ordered_json j2 = nlohmann::ordered_json::parse(R"({"a": 1, "b": 2, "a": 3})");
        std::cout << "Equal: " << (j1 == j2) << "\n";
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << "\n";
    }
    return 0;
}
```

### 5890-C2: PR #5890, json_view: comparison without temporaries and a faster image float check

- Changed library files: include/nlohmann/detail/view/compare.hpp, include/nlohmann/detail/view/image.hpp, include/nlohmann/json_view.hpp
- Cluster: compile_diff (fails to compile on both), 5 program(s): gen_04.cpp, gen_10.cpp, gen_14.cpp, gen_18.cpp, gen_25.cpp
- Old version: compile error: ‘nlohmann::image_check’ has not been declared
- New version: compile error: ‘Editable’ was not declared in this scope

Representative program `gen_04.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <nlohmann/json_view.hpp>
#include <iostream>
#include <vector>
int main() {
    try {
        std::string s = R"({"pi": 3.14159})";
        std::vector<std::uint8_t> bytes(s.begin(), s.end());
        nlohmann::json_document doc = nlohmann::json_document::load(std::move(bytes), nlohmann::image_check::full);
        std::cout << "Loaded root type: " << doc.root().is_object() << "\n";
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << "\n";
    }
    return 0;
}
```

### 5890-C3: PR #5890, json_view: comparison without temporaries and a faster image float check

- Changed library files: include/nlohmann/detail/view/compare.hpp, include/nlohmann/detail/view/image.hpp, include/nlohmann/json_view.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_05.cpp
- Old version: compile error: ‘constexpr const bool nlohmann::json_abi_v3_12_0::basic_json_view<nlohmann::json_abi_v3_12_0::basic_json<>, nlohmann::json_abi_v3_12_0::view
- New version: compile error: ‘Editable’ was not declared in this scope

Representative program `gen_05.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <nlohmann/json_view.hpp>
#include <iostream>
int main() {
    try {
        nlohmann::json_editable_document edoc = nlohmann::json_editable_document::parse(R"([1, 2, 3])");
        auto v = edoc.root();
        std::cout << "Is Editable: " << decltype(v)::is_editable << "\n";
        std::cout << "Element count: " << v.size() << "\n";
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << "\n";
    }
    return 0;
}
```

---

- PR: https://github.com/nlohmann/json/pull/6005

### Pull request #6005: basic_json, iterators, serializer: remove checks that invariants make dead

#### Description
#### Summary

Removes runtime checks in `basic_json` and the serializer that the surrounding code already guarantees, so they can never fire. Each condition was shown dead by branch coverage and by a build that aborts on the removed side (see below).

This PR is stacked on #5997 (which removed the surrogate-pair branch of the serializer's `ensure_ascii` path) and on the lexer/parser PR of this series.

- `json.hpp`, `copy_object_level()`: `src_it != src_object.cend()`. `dst` was built from exactly `src_object.size()` unique keys, and `src_it` advances at most once per member of `dst`.
- `json.hpp`, the general comparison operators (`equal_general`, `less_general`, `three_way_general`, built by `JSON_IMPLEMENT_OPERATOR`): the five same-type scalar cases (null, boolean, integer, unsigned, float). Every operator runs `JSON_IMPLEMENT_SCALAR_FAST` first, which returns for exactly these cases, and `equal_structured()` only calls `equal_general()` after `equal_leaf()` declined, which it never does for them. The cases now assert and return the unordered result. In the same macro, `compares_unordered(lhs, rhs)` in the mixed-type branch is reduced to its discarded half: it is reached only after all six number-pair branches returned, and a float with a non-number operand is never "unordered" there.
- `serializer.hpp`, `ensure_ascii`: the reset of `bytes` under `error_handler_t::keep` in the `UTF8_ACCEPT` case. Every well-formed multi-byte character is escaped by `write_u_escapes()` before `decode()` sees it, so `decode()` only ever accepts DEL (0x7F) here, a single byte of which nothing was buffered. Both facts are now asserts.
- ~~`iter_impl.hpp`, `iter_impl(pointer)`: the if/else chain assigned value-initialized iterators to the value-initialized `m_it`.~~ **Dropped** (commit 7196bc5b22): the chain is dead for correctness, but removing it made iteration slower with GCC 13. A recursive range-for over a parsed document took 0.5–2.7 % longer on x86-64; callgrind counted +1.9 % instructions on twitter.json and +0.95 % on canada.json. Clang generates identical code either way. The constructor is back as it was, with a comment saying why it stays. Measurements are in the performance comment below.
- `JSON_IMPLEMENT_OPERATOR` loses its `null_result` parameter, which only the removed scalar cases used (review follow-up). `JSON_IMPLEMENT_SCALAR_CASES` keeps it, since `JSON_IMPLEMENT_SCALAR_FAST` still uses it.

Net: 23 insertions, 22 deletions in `include/` (including the comment that keeps `iter_impl` as it was); no test changes.

#### How the checks were found and verified

1. Branch coverage of the whole test suite (clang `-fprofile-instr-generate`) plus 24,380 mutated JSON and binary inputs through the `tests/src/fuzzer-*.cpp` drivers listed the branch sides never taken in `include/nlohmann/`.
2. Each candidate was read for the invariant that makes it dead and the line that establishes it (the commit message names them).
3. A copy of the tree with `abort()` on the supposedly dead side of every check was run through the full test suite under ASan/UBSan, the fuzz corpora and dedicated drivers: no trap fired. (One claim was disproved this way and is not part of these PRs.)
4. With the checks removed, the full test suite passes under ASan/UBSan, and a wide translation unit compiles without a new warning under the CI clang flag set (C++11 and C++17, with and without `JSON_DIAGNOSTICS` / `JSON_DIAGNOSTIC_POSITIONS`).

The full list of findings, including checks that are dead only in the shipped configurations and were left in place, is in a separate report; this PR covers the high-confidence items of its area only.

In addition, a serializer driver dumped all 1-byte, 2-byte and boundary 4-byte strings (23.2M dumps) in both `ensure_ascii` modes with every error handler against the trap build.

#### Breaking changes

No breaking changes. The removed checks are internal; the comparison operators and `dump()` behave as before for every value, and the publi
[... truncated, 100 more characters]

#### Commit message
Without the same-type scalar cases, the macro body has no use for it, and
JSON_IMPLEMENT_SCALAR_CASES is now used only by JSON_IMPLEMENT_SCALAR_FAST.

Signed-off-by: Niels Lohmann <mail@nlohmann.me>

#### Discussion before merge
- nlohmann: ### Performance check

**Copy, comparison and `dump()` are neutral. Iteration gets slightly slower with GCC**, which comes from the `iter_impl` constructor change.

- **Generated code** (clang, arm64): `copy_object_level()` loses its cold block. `equal_general()`/`less_general()` get 1–3 blocks shorter, and `compares_unordered()` disappears. The `serializer` grows by 3 blocks with the `keep` branch gone (layout only, see the `dump()` rows). The `iter_impl` change produces **identical code** in every caller on clang: the type-dependent initialization was already folded away.
- **GCC is different.** Without the `if`/`else if` chain in `iter_impl(pointer)`, GCC 13 builds the loop of a plain recursive walk (`for (const auto& e : j)`) differently, and it executes more instructions. Presumably GCC had jump-threaded the type test into the following `set_begin()`/`set_end()` switch; I did not verify that.

| case | clang/arm64 instr PR/base | GCC/x86-64 instr (callgrind, exact) PR/base | GCC time, VPS (geomean of layouts) |
|---|---:|---:|---:|
| iterate twitter (recursive range-for) | 0.9988 | **1.0191** | 1.006–1.012 |
| iterate canada | 1.0006 | **1.0095** | 1.024–1.027 |
| copy twitter
[... truncated, 1833 more characters]

#### Changed functions (from changes.py)
- nlohmann::basic_json::equal_general(const_reference, const_reference) (private); reached from the public API through: nlohmann::operator==(const_reference, const_reference)
- nlohmann::basic_json::less_general(const_reference, const_reference) (private); reached from the public API through: nlohmann::operator<(const_reference, const_reference)
- nlohmann::basic_json (public)
- JSON_IMPLEMENT_OPERATOR
- JSON_IMPLEMENT_OPERATOR

#### Diff of the library source (before -> after)
```diff
diff --git a/include/nlohmann/json.hpp b/include/nlohmann/json.hpp
index 0447f8823..33ea53a08 100644
--- a/include/nlohmann/json.hpp
+++ b/include/nlohmann/json.hpp
@@ -5388,8 +5388,7 @@ public:
     /// @name lexicographical comparison operators
     /// @{
 
-    // the same-type cases for non-owning scalars, shared by JSON_IMPLEMENT_OPERATOR
-    // and JSON_IMPLEMENT_SCALAR_FAST
+    // the same-type cases for non-owning scalars, used by JSON_IMPLEMENT_SCALAR_FAST
 #define JSON_IMPLEMENT_SCALAR_CASES(op, null_result)                                                     \
   case value_t::null:                                                                                  \
         return (null_result);                                                                            \
@@ -5411,7 +5410,7 @@ public:
     // because any negative signed value is smaller than any unsigned value.
     // Otherwise, the non-negative signed value is cast to unsigned before the
     // comparison to avoid wraparound.
-#define JSON_IMPLEMENT_OPERATOR(op, null_result, unordered_result, default_result, deep_result, may_descend) \
+#define JSON_IMPLEMENT_OPERATOR(op, unordered_result, default_result, deep_result, may_descend)          \
     const auto lhs_type = lhs.type();                                                                    \
     const auto rhs_type = rhs.type();                                                                    \
     \
@@ -5548,7 +5547,7 @@ public:
         JSON_HEDLEY_DIAGNOSTIC_PUSH
         JSON_HEDLEY_PRAGMA(GCC diagnostic ignored "-Wfloat-equal")
 #endif
-        JSON_IMPLEMENT_OPERATOR( ==, true, false, false,
+        JSON_IMPLEMENT_OPERATOR( ==, false, false,
                                  compare_iteratively<false>(lhs, rhs, false) == compare_result::equal, true)
 #ifdef __GNUC__
         JSON_HEDLEY_DIAGNOSTIC_POP
@@ -5562,7 +5561,6 @@ public:
         // default_result is used if we cannot compare values. In that case,
         // we compare types.
         JSON_IMPLEMENT_OPERATOR(<=>, // *NOPAD*
-                                std::partial_ordering::equivalent,
                                 std::partial_ordering::unordered,
                                 lhs_type <=> rhs_type, // *NOPAD*
                                 to_partial_ordering(compare_iteratively<true>(lhs, rhs, false)), true)
@@ -5574,7 +5572,7 @@ public:
         // default_result is used if we cannot compare values. In that case,
         // we compare types. Note we have to call the operator explicitly,
         // because MSVC has problems otherwise.
-        JSON_IMPLEMENT_OPERATOR( <, false, false, operator<(lhs_type, rhs_type),
+        JSON_IMPLEMENT_OPERATOR( <, false, operator<(lhs_type, rhs_type),
                                  compare_iteratively<true>(lhs, rhs, true) == compare_result::less, false)
     }
 #endif
```

## Clusters of PR #6005 to label

### 6005-C1: PR #6005, basic_json, iterators, serializer: remove checks that invariants make dead

- Changed library files: include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on new), 23 program(s): gen_01.cpp, gen_02.cpp, gen_03.cpp, gen_04.cpp, gen_05.cpp, gen_06.cpp
- Old version: output: null equal: 1
- New version: compile error: ‘null_result’ was not declared in this scope

Representative program `gen_01.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    nlohmann::json a = nullptr;
    nlohmann::json b = nullptr;
    std::cout << "null equal: " << (a == b) << std::endl;
    return 0;
}
```

### 6005-C2: PR #6005, basic_json, iterators, serializer: remove checks that invariants make dead

- Changed library files: include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on both), 2 program(s): gen_23.cpp, gen_24.cpp
- Old version: compile error: expected ‘,’ or ‘;’ before ‘nlohmann’
- New version: compile error: ‘null_result’ was not declared in this scope

Representative program `gen_23.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
int main() {
    try {
        nlohmann::json j1 = {{"a", {{"b", 1}}}}
        nlohmann::json j2 = {{"a", {{"b", 1}}}}
        bool res = (j1 == j2);
        std::cout << std::boolalpha << res << std::endl;
    } catch (const std::exception& e) {
        std::cout << "EXCEPTION: " << e.what() << std::endl;
    }
    return 0;
}
```

