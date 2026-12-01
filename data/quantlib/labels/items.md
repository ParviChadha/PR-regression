# Labeling sheet: QuantLib

31 clusters to label. Label each as intended, unintended or unclear in your own `labels_<name>.csv` (columns key, label, note). See the top of pipeline/labels.py for the rules. Use only what the PR said at merge time. Do not look at the other labeler's file or at classification.json.

## 3051-C8: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_14.cpp
- First difference (old -> new): `Advanced date: May 6th, 2025` -> `Advanced date: May 7th, 2025`
- Old version: output: Advanced date: May 6th, 2025
- New version: output: Advanced date: May 7th, 2025

Representative program `gen_14.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <ql/time/period.hpp>
#include <ql/time/frequency.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date d(28, April, 2025);
        Date advanced = cal.advance(d, 5, Days);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Advanced date: " << advanced << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3050-C9: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_15.cpp
- First difference (old -> new): `November 1st, 2024: BIZ` -> `November 1st, 2024: HOL`
- Old version: output: November 1st, 2024: BIZ | November 2nd, 2024: HOL | November 3rd, 2024: HOL | November 4th, 2024: BIZ | November 5th, 2024: BIZ | November 6
- New version: output: November 1st, 2024: HOL | November 2nd, 2024: HOL | November 3rd, 2024: HOL | November 4th, 2024: BIZ | November 5th, 2024: BIZ | November 6

Representative program `gen_15.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    std::cout << std::fixed << std::setprecision(10);
    for (int day = 1; day <= 30; ++day) {
        QuantLib::Date d(day, QuantLib::November, 2024);
        std::cout << d << ": " << (croatia.isBusinessDay(d) ? "BIZ" : "HOL") << std::endl;
    }
    return 0;
}
```

## 3050-C3: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_05.cpp
- First difference (old -> new): `Date: April 17th, 2024 Is business day: true` -> `Date: April 17th, 2024 Is business day: false`
- Old version: output: Date: April 17th, 2024 Is business day: true
- New version: output: Date: April 17th, 2024 Is business day: false

Representative program `gen_05.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date d(17, QuantLib::April, 2024);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Date: " << d << " Is business day: " << (croatia.isBusinessDay(d) ? "true" : "false") << std::endl;
    return 0;
}
```

## 3050-C2: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_04.cpp
- First difference (old -> new): `Date: November 1st, 2027 Is business day: true` -> `Date: November 1st, 2027 Is business day: false`
- Old version: output: Date: November 1st, 2027 Is business day: true
- New version: output: Date: November 1st, 2027 Is business day: false

Representative program `gen_04.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date d(1, QuantLib::November, 2027);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Date: " << d << " Is business day: " << (croatia.isBusinessDay(d) ? "true" : "false") << std::endl;
    return 0;
}
```

## 3051-C6: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_08.cpp
- First difference (old -> new): `May 3rd, 2022 is business day: true` -> `May 3rd, 2022 is business day: false`
- Old version: output: May 3rd, 2022 is business day: true
- New version: output: May 3rd, 2022 is business day: false

Representative program `gen_08.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        // May 3, 2022 (May 1 was Sunday, May 2 Monday, so May 3 moved? Wait, May 1 2022 was Sunday).
        Date d(3, May, 2022);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << d << " is business day: " << (cal.isBusinessDay(d) ? "true" : "false") << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3033-C1: PR #3033, Fixes for Japan calendar

- PR: https://github.com/lballabio/QuantLib/pull/3033
- Changed library files: ql/time/calendars/japan.cpp
- Cluster: output_diff, 1 program(s): gen_01.cpp
- First difference (old -> new): `1984-05-04 is business day: no` -> `1984-05-04 is business day: yes`
- Old version: output: 1984-05-04 is business day: no | 1985-05-04 is business day: no | 1986-05-04 is business day: no | 1987-05-04 is business day: no | 1988-05-
- New version: output: 1984-05-04 is business day: yes | 1985-05-04 is business day: no | 1986-05-04 is business day: no | 1987-05-04 is business day: no | 1988-05

Representative program `gen_01.cpp`:

```cpp
#include <ql/time/calendars/japan.hpp>
#include <ql/time/date.hpp>
#include <ql/time/weekday.hpp>
#include <iostream>
using namespace QuantLib;
int main() {
    Japan cal;
    for (int y = 1984; y <= 1988; ++y) {
        Date d(4, May, y);
        std::cout << y << "-05-04 is business day: " << (cal.isBusinessDay(d) ? "yes" : "no") << "\n";
    }
    return 0;
}
```

## 3033-C2: PR #3033, Fixes for Japan calendar

- PR: https://github.com/lballabio/QuantLib/pull/3033
- Changed library files: ql/time/calendars/japan.cpp
- Cluster: output_diff, 1 program(s): gen_02.cpp
- First difference (old -> new): `1970-05-04 (Monday) is business day: no` -> `1970-05-04 (Monday) is business day: yes`
- Old version: output: 1981-05-04 (Monday) is business day: no | 1970-05-04 (Monday) is business day: no
- New version: output: 1981-05-04 (Monday) is business day: no | 1970-05-04 (Monday) is business day: yes

Representative program `gen_02.cpp`:

```cpp
#include <ql/time/calendars/japan.hpp>
#include <ql/time/date.hpp>
#include <iostream>
using namespace QuantLib;
int main() {
    Japan cal;
    Date d(4, May, 1981);
    std::cout << "1981-05-04 (Monday) is business day: " << (cal.isBusinessDay(d) ? "yes" : "no") << "\n";
    Date d2(4, May, 1970);
    std::cout << "1970-05-04 (Monday) is business day: " << (cal.isBusinessDay(d2) ? "yes" : "no") << "\n";
    return 0;
}
```

## 3080-C1: PR #3080, Fix theta and vanna in BachelierCalculator

- PR: https://github.com/lballabio/QuantLib/pull/3080
- Changed library files: ql/pricingengines/bacheliercalculator.cpp
- Cluster: output_diff, 1 program(s): gen_11.cpp
- First difference (old -> new): `-2.0682740966` -> `-2.0682740965`
- Old version: output: -2.0682740966
- New version: output: -2.0682740965

Representative program `gen_11.cpp`:

```cpp
#include <ql/pricingengines/bacheliercalculator.hpp>
#include <ql/instruments/payoffs.hpp>
#include <iostream>
#include <iomanip>
using namespace QuantLib;
int main() {
    try {
        Real spot = 100.0;
        Real strike = 100.0;
        Real forward = 105.0;
        Real stdDev = 0.8;
        Real discount = 0.9;
        Time maturity = 2.0;
        BachelierCalculator calc(Option::Call, strike, forward, stdDev, discount);
        Real t = calc.theta(spot, maturity);
        std::cout << std::fixed << std::setprecision(10) << t << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3050-C1: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_01.cpp
- First difference (old -> new): `Date: November 1st, 2024 Is business day: true` -> `Date: November 1st, 2024 Is business day: false`
- Old version: output: Date: November 1st, 2024 Is business day: true
- New version: output: Date: November 1st, 2024 Is business day: false

Representative program `gen_01.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date d(1, QuantLib::November, 2024);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Date: " << d << " Is business day: " << (croatia.isBusinessDay(d) ? "true" : "false") << std::endl;
    return 0;
}
```

## 3050-C8: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_12.cpp
- First difference (old -> new): `ZSE market date November 1st, 2027 is business day: true` -> `ZSE market date November 1st, 2027 is business day: false`
- Old version: output: ZSE market date November 1st, 2027 is business day: true
- New version: output: ZSE market date November 1st, 2027 is business day: false

Representative program `gen_12.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia(QuantLib::Croatia::ZSE);
    QuantLib::Date d(1, QuantLib::November, 2027);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "ZSE market date " << d << " is business day: " << (croatia.isBusinessDay(d) ? "true" : "false") << std::endl;
    return 0;
}
```

## 3050-C11: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_17.cpp
- First difference (old -> new): `November 1st, 2027: BIZ` -> `November 1st, 2027: HOL`
- Old version: output: November 1st, 2027: BIZ | November 2nd, 2027: BIZ | November 3rd, 2027: BIZ | November 4th, 2027: BIZ | November 5th, 2027: BIZ
- New version: output: November 1st, 2027: HOL | November 2nd, 2027: BIZ | November 3rd, 2027: BIZ | November 4th, 2027: BIZ | November 5th, 2027: BIZ

Representative program `gen_17.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    std::cout << std::fixed << std::setprecision(10);
    for (int day = 1; day <= 5; ++day) {
        QuantLib::Date d(day, QuantLib::November, 2027);
        std::cout << d << ": " << (croatia.isBusinessDay(d) ? "BIZ" : "HOL") << std::endl;
    }
    return 0;
}
```

## 3051-C10: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_19.cpp
- First difference (old -> new): `Number of holidays Jan-Apr 2026: 6` -> `Number of holidays Jan-Apr 2026: 7`
- Old version: output: Number of holidays Jan-Apr 2026: 6
- New version: output: Number of holidays Jan-Apr 2026: 7

Representative program `gen_19.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date start(1, January, 2026);
        Date end(30, April, 2026);
        std::vector<Date> holidays = cal.holidayList(start, end, false);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Number of holidays Jan-Apr 2026: " << holidays.size() << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3051-C9: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_15.cpp
- First difference (old -> new): `Business days between: 6` -> `Business days between: 5`
- Old version: output: Business days between: 6
- New version: output: Business days between: 5

Representative program `gen_15.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date d1(2, May, 2025);
        Date d2(12, May, 2025);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Business days between: " << cal.businessDaysBetween(d1, d2) << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3050-C5: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_08.cpp
- First difference (old -> new): `Original: November 1st, 2024 Adjusted: November 1st, 2024` -> `Original: November 1st, 2024 Adjusted: November 4th, 2024`
- Old version: output: Original: November 1st, 2024 Adjusted: November 1st, 2024
- New version: output: Original: November 1st, 2024 Adjusted: November 4th, 2024

Representative program `gen_08.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <ql/time/businessdayconvention.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date d(1, QuantLib::November, 2024);
    QuantLib::Date adjusted = croatia.adjust(d, QuantLib::Following);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Original: " << d << " Adjusted: " << adjusted << std::endl;
    return 0;
}
```

## 3051-C12: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_22.cpp
- First difference (old -> new): `April 10th, 2026 is business day: true` -> `April 10th, 2026 is business day: false`
- Old version: output: April 10th, 2026 is business day: true | April 13th, 2026 is business day: true
- New version: output: April 10th, 2026 is business day: false | April 13th, 2026 is business day: false

Representative program `gen_22.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <iostream>
#include <iomanip>

int main() {
    try {
        QuantLib::Serbia serbia;
        QuantLib::Date d1(10, QuantLib::April, 2026);
        QuantLib::Date d2(13, QuantLib::April, 2026);
        std::cout << std::boolalpha;
        std::cout << d1 << " is business day: " << serbia.isBusinessDay(d1) << std::endl;
        std::cout << d2 << " is business day: " << serbia.isBusinessDay(d2) << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3001-C1: PR #3001, Reject payoff-at-expiry exercise in Qd+/QdFp American engines

- PR: https://github.com/lballabio/QuantLib/pull/3001
- Changed library files: ql/pricingengines/vanilla/qdplusamericanengine.cpp
- Cluster: compile_diff (fails to compile on both), 5 program(s): gen_39.cpp, gen_40.cpp, gen_41.cpp, gen_42.cpp, gen_43.cpp
- Old version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/40af289be9c5aad1bdfe5b98b6a78c6bb6b2c248/./ql/errors.hpp:29,
- New version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/c06a9ff807ce97f67d82e8d36a21e3b5bf038a09/./ql/errors.hpp:29,

Representative program `gen_39.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/vanillaoption.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/pricingengines/vanilla/qdplusamericanengine.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/handle.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date maturityDate(15, January, 2027);

        auto spot = ext::make_shared<SimpleQuote>(100.0);
        auto qRate = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.01, Actual365Fixed());
        auto rRate = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.05, Actual365Fixed());
        auto vol = ext::make_shared<BlackConstantVol>(Date(15, January, 2026), NullCalendar(), 0.20, Actual365Fixed());

        auto process = ext::make_shared<BlackScholesProcess>(Handle<Quote>(spot), Handle<YieldTermStructure>(qRate), Handle<YieldTermStructure>(rRate), Handle<BlackVolatilityTermStructure>(vol));

        auto payoff = ext::make_shared<PlainVanillaPayoff>(Option::Put, 100.0);
        auto exercise = ext::make_shared<AmericanExercise>(Date(15, January, 2026), maturityDate, true);

        VanillaOption option(payoff, exercise);
        auto engine = ext::make_shared<QdPlusAmericanEngine>(process);
        option.setPricingEngine(engine);

        std::cout << std::fixed << std::setprecision(10);
        std::cout << "NPV: " << option.NPV() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception caught: " << e.what() << std::endl;
    } catch (...) {
        std::cout << "Unknown exception caught" << std::endl;
    }
    return 0;
}
```

## 3051-C11: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_21.cpp
- First difference (old -> new): `Is April 13 2026 business day (Orthodox Easter Monday): true` -> `Is April 13 2026 business day (Orthodox Easter Monday): false`
- Old version: output: Calendar Name: Belgrade stock exchange | Is April 13 2026 business day (Orthodox Easter Monday): true
- New version: output: Calendar Name: Belgrade stock exchange | Is April 13 2026 business day (Orthodox Easter Monday): false

Representative program `gen_21.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <iostream>
#include <iomanip>

int main() {
    try {
        QuantLib::Serbia serbiaCalendar;
        QuantLib::Calendar baseCalendar = serbiaCalendar;
        std::cout << std::boolalpha;
        std::cout << "Calendar Name: " << baseCalendar.name() << std::endl;
        std::cout << "Is April 13 2026 business day (Orthodox Easter Monday): " << baseCalendar.isBusinessDay(QuantLib::Date(13, QuantLib::April, 2026)) << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3051-C3: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_03.cpp
- First difference (old -> new): `February 17th, 2026 is business day: true` -> `February 17th, 2026 is business day: false`
- Old version: output: February 15th, 2026 is business day: false | February 16th, 2026 is business day: false | February 17th, 2026 is business day: true
- New version: output: February 15th, 2026 is business day: false | February 16th, 2026 is business day: false | February 17th, 2026 is business day: false

Representative program `gen_03.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date d1(15, February, 2026);
        Date d2(16, February, 2026);
        Date d3(17, February, 2026);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << d1 << " is business day: " << (cal.isBusinessDay(d1) ? "true" : "false") << std::endl;
        std::cout << d2 << " is business day: " << (cal.isBusinessDay(d2) ? "true" : "false") << std::endl;
        std::cout << d3 << " is business day: " << (cal.isBusinessDay(d3) ? "true" : "false") << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3033-C4: PR #3033, Fixes for Japan calendar

- PR: https://github.com/lballabio/QuantLib/pull/3033
- Changed library files: ql/time/calendars/japan.cpp
- Cluster: output_diff, 1 program(s): gen_12.cpp
- First difference (old -> new): `2100-09-21 holiday: yes` -> `2100-09-21 holiday: no`
- Old version: output: 2100-03-19 holiday: no | 2100-03-20 holiday: yes | 2100-03-21 holiday: yes | 2100-03-22 holiday: no | 2100-03-23 holiday: no | 2100-09-21 ho
- New version: output: 2100-03-19 holiday: no | 2100-03-20 holiday: yes | 2100-03-21 holiday: yes | 2100-03-22 holiday: no | 2100-03-23 holiday: no | 2100-09-21 ho

Representative program `gen_12.cpp`:

```cpp
#include <ql/time/calendars/japan.hpp>
#include <ql/time/date.hpp>
#include <iostream>
using namespace QuantLib;
int main() {
    Japan cal;
    for (int d = 19; d <= 23; ++d) {
        Date v(d, March, 2100);
        std::cout << "2100-03-" << d << " holiday: " << (cal.isHoliday(v) ? "yes" : "no") << "\n";
    }
    for (int d = 21; d <= 24; ++d) {
        Date a(d, September, 2100);
        std::cout << "2100-09-" << d << " holiday: " << (cal.isHoliday(a) ? "yes" : "no") << "\n";
    }
    return 0;
}
```

## 3050-C4: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_07.cpp
- First difference (old -> new): `Date: November 1st, 2024 Is holiday: false` -> `Date: November 1st, 2024 Is holiday: true`
- Old version: output: Date: November 1st, 2024 Is holiday: false
- New version: output: Date: November 1st, 2024 Is holiday: true

Representative program `gen_07.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date d(1, QuantLib::November, 2024);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Date: " << d << " Is holiday: " << (croatia.isHoliday(d) ? "true" : "false") << std::endl;
    return 0;
}
```

## 3051-C2: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_02.cpp
- First difference (old -> new): `May 2nd, 2025 is business day: true` -> `May 2nd, 2025 is business day: false`
- Old version: output: May 1st, 2025 is business day: false | May 2nd, 2025 is business day: true
- New version: output: May 1st, 2025 is business day: false | May 2nd, 2025 is business day: false

Representative program `gen_02.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date d1(1, May, 2025);
        Date d2(2, May, 2025);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << d1 << " is business day: " << (cal.isBusinessDay(d1) ? "true" : "false") << std::endl;
        std::cout << d2 << " is business day: " << (cal.isBusinessDay(d2) ? "true" : "false") << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3050-C6: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_09.cpp
- First difference (old -> new): `Business days between October 25th, 2024 and November 5th, 2024: 7` -> `Business days between October 25th, 2024 and November 5th, 2024: 6`
- Old version: output: Business days between October 25th, 2024 and November 5th, 2024: 7
- New version: output: Business days between October 25th, 2024 and November 5th, 2024: 6

Representative program `gen_09.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date start(25, QuantLib::October, 2024);
    QuantLib::Date end(5, QuantLib::November, 2024);
    QuantLib::Integer bdays = croatia.businessDaysBetween(start, end);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Business days between " << start << " and " << end << ": " << bdays << std::endl;
    return 0;
}
```

## 3050-C7: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_10.cpp
- First difference (old -> new): `Start: October 31st, 2024 Advanced: November 4th, 2024` -> `Start: October 31st, 2024 Advanced: November 5th, 2024`
- Old version: output: Start: October 31st, 2024 Advanced: November 4th, 2024
- New version: output: Start: October 31st, 2024 Advanced: November 5th, 2024

Representative program `gen_10.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <ql/time/period.hpp>
#include <ql/time/businessdayconvention.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    QuantLib::Date start(31, QuantLib::October, 2024);
    QuantLib::Date advanced = croatia.advance(start, QuantLib::Period(2, QuantLib::Days), QuantLib::Following);
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Start: " << start << " Advanced: " << advanced << std::endl;
    return 0;
}
```

## 3033-C5: PR #3033, Fixes for Japan calendar

- PR: https://github.com/lballabio/QuantLib/pull/3033
- Changed library files: ql/time/calendars/japan.cpp
- Cluster: output_diff, 1 program(s): gen_14.cpp
- First difference (old -> new): `1998-05-06 business day: no` -> `1998-05-06 business day: yes`
- Old version: output: 1998-05-03 (Sunday) holiday: yes | 1998-05-06 business day: no
- New version: output: 1998-05-03 (Sunday) holiday: yes | 1998-05-06 business day: yes

Representative program `gen_14.cpp`:

```cpp
#include <ql/time/calendars/japan.hpp>
#include <ql/time/date.hpp>
#include <iostream>
using namespace QuantLib;
int main() {
    Japan cal;
    Date d1998_05_03(3, May, 1998);
    Date d1998_05_06(6, May, 1998);
    std::cout << "1998-05-03 (Sunday) holiday: " << (cal.isHoliday(d1998_05_03) ? "yes" : "no") << "\n";
    std::cout << "1998-05-06 business day: " << (cal.isBusinessDay(d1998_05_06) ? "yes" : "no") << "\n";
    return 0;
}
```

## 3050-C10: PR #3050, Add All Saints' Day to the Croatia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3050
- Changed library files: ql/time/calendars/croatia.cpp, ql/time/calendars/croatia.hpp
- Cluster: output_diff, 1 program(s): gen_16.cpp
- First difference (old -> new): `April 17th, 2024: BIZ` -> `April 17th, 2024: HOL`
- Old version: output: April 15th, 2024: BIZ | April 16th, 2024: BIZ | April 17th, 2024: BIZ | April 18th, 2024: BIZ | April 19th, 2024: BIZ | April 20th, 2024: HO
- New version: output: April 15th, 2024: BIZ | April 16th, 2024: BIZ | April 17th, 2024: HOL | April 18th, 2024: BIZ | April 19th, 2024: BIZ | April 20th, 2024: HO

Representative program `gen_16.cpp`:

```cpp
#include <ql/time/calendars/croatia.hpp>
#include <ql/time/date.hpp>
#include <iostream>
#include <iomanip>
int main() {
    QuantLib::Croatia croatia;
    std::cout << std::fixed << std::setprecision(10);
    for (int day = 15; day <= 20; ++day) {
        QuantLib::Date d(day, QuantLib::April, 2024);
        std::cout << d << ": " << (croatia.isBusinessDay(d) ? "BIZ" : "HOL") << std::endl;
    }
    return 0;
}
```

## 3033-C3: PR #3033, Fixes for Japan calendar

- PR: https://github.com/lballabio/QuantLib/pull/3033
- Changed library files: ql/time/calendars/japan.cpp
- Cluster: output_diff, 1 program(s): gen_03.cpp
- First difference (old -> new): `2003-05-06 (Tuesday) is business day: no` -> `2003-05-06 (Tuesday) is business day: yes`
- Old version: output: 2002-05-06 (Monday) is business day: no | 2008-05-06 (Tuesday) is business day: no | 2003-05-06 (Tuesday) is business day: no
- New version: output: 2002-05-06 (Monday) is business day: no | 2008-05-06 (Tuesday) is business day: no | 2003-05-06 (Tuesday) is business day: yes

Representative program `gen_03.cpp`:

```cpp
#include <ql/time/calendars/japan.hpp>
#include <ql/time/date.hpp>
#include <iostream>
using namespace QuantLib;
int main() {
    Japan cal;
    Date d2002_05_06(6, May, 2002);
    std::cout << "2002-05-06 (Monday) is business day: " << (cal.isBusinessDay(d2002_05_06) ? "yes" : "no") << "\n";
    Date d2008_05_06(6, May, 2008);
    std::cout << "2008-05-06 (Tuesday) is business day: " << (cal.isBusinessDay(d2008_05_06) ? "yes" : "no") << "\n";
    Date d2003_05_06(6, May, 2003);
    std::cout << "2003-05-06 (Tuesday) is business day: " << (cal.isBusinessDay(d2003_05_06) ? "yes" : "no") << "\n";
    return 0;
}
```

## 3051-C4: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_06.cpp
- First difference (old -> new): `January 3rd, 2023 is business day: true` -> `January 3rd, 2023 is business day: false`
- Old version: output: January 3rd, 2023 is business day: true
- New version: output: January 3rd, 2023 is business day: false

Representative program `gen_06.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        // January 1, 2023 was a Sunday. Jan 3 should be non-working.
        Date d(3, January, 2023);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << d << " is business day: " << (cal.isBusinessDay(d) ? "true" : "false") << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3051-C5: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_07.cpp
- First difference (old -> new): `November 12th, 2018 is business day: true` -> `November 12th, 2018 is business day: false`
- Old version: output: November 12th, 2018 is business day: true
- New version: output: November 12th, 2018 is business day: false

Representative program `gen_07.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        // November 11, 2018 was a Sunday. Nov 12 should be non-working.
        Date d(12, November, 2018);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << d << " is business day: " << (cal.isBusinessDay(d) ? "true" : "false") << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3051-C7: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_13.cpp
- First difference (old -> new): `Original: May 1st, 2025, Adjusted following: May 2nd, 2025` -> `Original: May 1st, 2025, Adjusted following: May 5th, 2025`
- Old version: output: Original: May 1st, 2025, Adjusted following: May 2nd, 2025
- New version: output: Original: May 1st, 2025, Adjusted following: May 5th, 2025

Representative program `gen_13.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <ql/time/businessdayconvention.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date d(1, May, 2025); // Holiday (Labour Day)
        Date adjusted = cal.adjust(d, Following);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Original: " << d << ", Adjusted following: " << adjusted << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3051-C1: PR #3051, Fix Easter, Labour Day and Sunday holidays in the Serbia calendar

- PR: https://github.com/lballabio/QuantLib/pull/3051
- Changed library files: ql/time/calendars/serbia.cpp, ql/time/calendars/serbia.hpp
- Cluster: output_diff, 1 program(s): gen_01.cpp
- First difference (old -> new): `April 3rd, 2026 is business day: false` -> `April 3rd, 2026 is business day: true`
- Old version: output: April 3rd, 2026 is business day: false | April 6th, 2026 is business day: false | April 10th, 2026 is business day: true | April 13th, 2026 
- New version: output: April 3rd, 2026 is business day: true | April 6th, 2026 is business day: true | April 10th, 2026 is business day: false | April 13th, 2026 i

Representative program `gen_01.cpp`:

```cpp
#include <ql/time/calendars/serbia.hpp>
#include <ql/time/date.hpp>
/* removed #include <ql/time/month.hpp>: no such header in the library */
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Serbia cal;
        Date d1(3, April, 2026);
        Date d2(6, April, 2026);
        Date d3(10, April, 2026);
        Date d4(13, April, 2026);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << d1 << " is business day: " << (cal.isBusinessDay(d1) ? "true" : "false") << std::endl;
        std::cout << d2 << " is business day: " << (cal.isBusinessDay(d2) ? "true" : "false") << std::endl;
        std::cout << d3 << " is business day: " << (cal.isBusinessDay(d3) ? "true" : "false") << std::endl;
        std::cout << d4 << " is business day: " << (cal.isBusinessDay(d4) ? "true" : "false") << std::endl;
    } catch (std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

## 3001-C2: PR #3001, Reject payoff-at-expiry exercise in Qd+/QdFp American engines

- PR: https://github.com/lballabio/QuantLib/pull/3001
- Changed library files: ql/pricingengines/vanilla/qdplusamericanengine.cpp
- Cluster: output_diff, 1 program(s): gen_25.cpp
- First difference (old -> new): `NPV: 7.0690894622` -> `NPV: Caught expected exception: payoff at expiry not handled`
- Old version: output: NPV: 7.0690894622
- New version: output: NPV: Caught expected exception: payoff at expiry not handled

Representative program `gen_25.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/time/date.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/period.hpp>
#include <ql/time/calendar.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/vanillaoption.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <ql/pricingengines/vanilla/qdplusamericanengine.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date maturity(15, January, 2027);
        ext::shared_ptr<Exercise> ex = ext::make_shared<AmericanExercise>(Settings::instance().evaluationDate(), maturity, true);
        ext::shared_ptr<StrikedTypePayoff> payoff = ext::make_shared<PlainVanillaPayoff>(Option::Put, 100.0);
        VanillaOption option(payoff, ex);
        
        Handle<Quote> spot(ext::make_shared<SimpleQuote>(100.0));
        Handle<YieldTermStructure> qTs(ext::make_shared<FlatForward>(Settings::instance().evaluationDate(), 0.01, Actual365Fixed()));
        Handle<YieldTermStructure> rTs(ext::make_shared<FlatForward>(Settings::instance().evaluationDate(), 0.03, Actual365Fixed()));
        Handle<BlackVolTermStructure> volTs(ext::make_shared<BlackConstantVol>(Settings::instance().evaluationDate(), NullCalendar(), 0.20, Actual365Fixed()));
        
        auto process = ext::make_shared<BlackScholesMertonProcess>(spot, qTs, rTs, volTs);
        auto engine = ext::make_shared<QdPlusAmericanEngine>(process);
        option.setPricingEngine(engine);
        
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "NPV: " << option.NPV() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Caught expected exception: " << e.what() << std::endl;
    } catch (...) {
        std::cout << "Caught unknown exception" << std::endl;
    }
    return 0;
}
```

