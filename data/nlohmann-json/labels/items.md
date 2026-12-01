# Labeling sheet: nlohmann-json

23 clusters to label. Label each as intended, unintended or unclear in your own `labels_<name>.csv` (columns key, label, note). See the top of pipeline/labels.py for the rules. Use only what the PR said at merge time. Do not look at the other labeler's file or at classification.json.

## 5459-C6: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 5890-C2: PR #5890, json_view: comparison without temporaries and a faster image float check

- PR: https://github.com/nlohmann/json/pull/5890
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

## 5459-C2: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 4958-C2: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 5459-C5: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 5459-C8: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 4958-C5: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 4958-C8: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 4958-C1: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 6005-C1: PR #6005, basic_json, iterators, serializer: remove checks that invariants make dead

- PR: https://github.com/nlohmann/json/pull/6005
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

## 4958-C4: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 5459-C7: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 4958-C7: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 5890-C3: PR #5890, json_view: comparison without temporaries and a faster image float check

- PR: https://github.com/nlohmann/json/pull/5890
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

## 4958-C3: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 5459-C3: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 4958-C9: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 5459-C1: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 5795-C1: PR #5795, Restore v3.12.0 support for custom object key types

- PR: https://github.com/nlohmann/json/pull/5795
- Changed library files: include/nlohmann/detail/meta/type_traits.hpp, include/nlohmann/detail/output/binary_writer.hpp, include/nlohmann/json.hpp
- Cluster: compile_diff (fails to compile on old), 1 program(s): gen_39.cpp
- Old version: compile error: ‘detect_equal_comparable’ is not a member of ‘nlohmann::json_abi_v3_12_0::detail’; did you mean ‘detect_key_compare’?
- New version: output: has_eq_1: 1 | has_eq_2: 0 | has_eq: true | has_eq: false

Representative program `gen_39.cpp`:

```cpp
#include <nlohmann/json.hpp>
#include <iostream>
#include <map>
#include <string>

struct key_with_eq {
    std::string val;
    bool operator==(const key_with_eq& o) const { return val == o.val; }
    bool operator<(const key_with_eq& o) const { return val < o.val; }
};

struct key_without_eq {
    std::string val;
    bool operator<(const key_without_eq& o) const { return val < o.val; }
};

template <class T, class = void>
struct can_detect_eq : std::false_type {};

template <class T>
struct can_detect_eq<T, std::void_t<decltype(std::declval<const T&>() == std::declval<const T&>())>> : std::true_type {};

template <class K>
void probe() {
    if constexpr (can_detect_eq<K>::value) {
        std::cout << "has_eq: true\n";
    } else {
        std::cout << "has_eq: false\n";
    }
}

int main() {
    std::cout << "has_eq_1: " << nlohmann::detail::is_detected<nlohmann::detail::detect_equal_comparable, key_with_eq>::value << "\n";
    std::cout << "has_eq_2: " << nlohmann::detail::is_detected<nlohmann::detail::detect_equal_comparable, key_without_eq>::value << "\n";
    probe<key_with_eq>();
    probe<key_without_eq>();
}
```

## 6005-C2: PR #6005, basic_json, iterators, serializer: remove checks that invariants make dead

- PR: https://github.com/nlohmann/json/pull/6005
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

## 4958-C6: PR #4958, Enable string_view keys in operator[] by updating is_usable_as_basic_json_key_type (#3912)

- PR: https://github.com/nlohmann/json/pull/4958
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

## 5459-C4: PR #5459, Compare integers with floats exactly instead of widening the integer

- PR: https://github.com/nlohmann/json/pull/5459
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

## 5890-C1: PR #5890, json_view: comparison without temporaries and a faster image float check

- PR: https://github.com/nlohmann/json/pull/5890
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

