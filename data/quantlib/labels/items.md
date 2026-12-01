# Labeling sheet: quantlib

20 clusters to label. Label each as intended, unintended or unclear in your own `labels_<name>.csv` (columns key, label, note). See the top of pipeline/labels.py for the rules. Use only what the PR said at merge time. Do not look at the other labeler's file or at classification.json.

---

- PR: https://github.com/lballabio/QuantLib/pull/2986

### Pull request #2986: Add optional equity-coupon frequency to equity total return swaps

#### Description
Related to #2862
In equity total return swaps, the equity leg has only one payment. Extended EquityTotalReturnSwap with an optional equity payment frequency, reusing EquityCashFlow for each settlement period.

#### Commit message


#### Discussion before merge
- CLAassistant: [![CLA assistant check](https://cla-assistant.io/pull/badge/signed)](https://cla-assistant.io/lballabio/QuantLib?pullRequest=2986) <br/>All committers have signed the CLA.
- boring-cyborg[bot]: Thanks for opening this pull request!  It might take a while before we look at it, so don't worry if there seems to be no feedback.  We'll get to it.
- coveralls: [![Coverage Status](https://coveralls.io/builds/82871293/badge)](https://coveralls.io/builds/82871293)

coverage: 79.677% (+0.01%) from 79.665% — **jeganathan-shyam:feature/issue-2862-shyam-equity-total-return-swap** into **lballabio:master**
- lballabio: Instead of defining a new enumeration, you could pass the frequency of the equity payments.  `Once` or `0` would give you the current payment at maturity, while passing a different frequency would also allow you to create equity cash flows independently of the frequency of the funding leg.
- lballabio: I would probably add the new argument at the end of the existing constructors, instead of defining new ones.  They might multiply quickly if we keep adding flags for optional resets, dividends and whatnot.

#### Changed functions (from changes.py)
- QuantLib::(anonymous)::createEquityLeg(const Schedule &, const ext::shared_ptr<EquityIndex> &, Real, Frequency, const Calendar &, BusinessDayConvention, Natural) (private); reached from the public API through: QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<IborIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency), QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<OvernightIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency)
- QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(ext::shared_ptr<EquityIndex>, ext::shared_ptr<InterestRateIndex>, Type, Real, Schedule, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency) (private); reached from the public API through: QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<IborIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency), QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<OvernightIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency)
- QuantLib::EquityTotalReturnSwap::equityPaymentFrequency_ (private); reached from the public API through: QuantLib::EquityTotalReturnSwap::equityPaymentFrequency()
- QuantLib::(anonymous)::createEquityCashFlow(const Schedule &, const ext::shared_ptr<EquityIndex> &, Real, const Calendar &, BusinessDayConvention, Natural) (private); reached from the public API through: QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<IborIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural), QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<OvernightIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural)
- QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(ext::shared_ptr<EquityIndex>, ext::shared_ptr<InterestRateIndex>, Type, Real, Schedule, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural) (private); reached from the public API through: QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<IborIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural), QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<OvernightIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural)
- QuantLib::EquityTotalReturnSwap::paymentDelay_ (private); reached from the public API through: QuantLib::EquityTotalReturnSwap::paymentDelay()
- QuantLib::EquityTotalReturnSwap (public)
- QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<IborIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency) (public)
- QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<OvernightIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural, Frequency) (public)
- QuantLib::EquityTotalReturnSwap::equityPaymentFrequency() (public)
- QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<IborIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural) (public)
- QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(Type, Real, Schedule, ext::shared_ptr<EquityIndex>, const ext::shared_ptr<OvernightIndex> &, DayCounter, Rate, Real, Calendar, BusinessDayConvention, Natural) (public)
- QuantLib::EquityTotalReturnSwap::type() (public)

#### Diff of the library source (before -> after)
```diff
(library diff unavailable: no clone in repos/; see the PR link above)
```

## Clusters of PR #2986 to label

### 2986-C1: PR #2986, Add optional equity-coupon frequency to equity total return swaps

- Changed library files: ql/instruments/equitytotalreturnswap.cpp, ql/instruments/equitytotalreturnswap.hpp
- Cluster: compile_diff (fails to compile on both), 17 program(s): gen_26.cpp, gen_27.cpp, gen_28.cpp, gen_29.cpp, gen_30.cpp, gen_31.cpp
- Old version: compile error: no matching function for call to ‘QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(QuantLib::Swap::Type, double, QuantLib::Schedule&, 
- New version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/1b089f4c08dfcb74b69488197440191f6031bff1/./ql/errors.hpp:29,

Representative program `gen_26.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/time/date.hpp>
#include <ql/time/period.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/businessdayconvention.hpp>
#include <ql/time/schedule.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/currencies/america.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/indexes/ibor/usdlibor.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/instruments/equitytotalreturnswap.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2023);
        Date startDate(15, January, 2023);
        Date endDate(15, January, 2024);
        Schedule schedule(startDate, endDate, Period(1, Years), NullCalendar(), Unadjusted, Unadjusted, DateGeneration::Backward, false);
        
        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> divTermStructure = ext::make_shared<FlatForward>(startDate, 0.01, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> intTermStructure = ext::make_shared<FlatForward>(startDate, 0.03, Actual365Fixed());
        ext::shared_ptr<EquityIndex> eqIndex = ext::make_shared<EquityIndex>("GenericEquity", NullCalendar(), USDCurrency(), Handle<Quote>(spot), Handle<YieldTermStructure>(divTermStructure), Handle<YieldTermStructure>(intTermStructure));
        ext::shared_ptr<IborIndex> libor = ext::make_shared<USDLibor>(Period(3, Months), Handle<YieldTermStructure>(intTermStructure));
        
        EquityTotalReturnSwap trsOnce(Swap::Payer, 10000.0, schedule, eqIndex, libor, Actual365Fixed(), 0.001, 1.0, NullCalendar(), Unadjusted, 0, Once);
        EquityTotalReturnSwap trsSemi(Swap::Payer, 10000.0, schedule, eqIndex, libor, Actual365Fixed(), 0.001, 1.0, NullCalendar(), Unadjusted, 0, Semiannual);
        EquityTotalReturnSwap trsQuarterly(Swap::Payer, 10000.0, schedule, eqIndex, libor, Actual365Fixed(), 0.001, 1.0, NullCalendar(), Unadjusted, 0, Quarterly);
        
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Once frequency: " << static_cast<int>(trsOnce.equityPaymentFrequency()) << std::endl;
        std::cout << "Semiannual frequency: " << static_cast<int>(trsSemi.e
[... truncated, 275 more characters]
```

### 2986-C2: PR #2986, Add optional equity-coupon frequency to equity total return swaps

- Changed library files: ql/instruments/equitytotalreturnswap.cpp, ql/instruments/equitytotalreturnswap.hpp
- Cluster: compile_diff (fails to compile on old), 4 program(s): gen_46.cpp, gen_48.cpp, gen_49.cpp, gen_50.cpp
- Old version: compile error: no matching function for call to ‘QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(QuantLib::Swap::Type, double, QuantLib::Schedule&, 
- New version: output: Supported: true | Nominal: 1000000.0000 | Payment Delay: 2 | Equity Payment Frequency: 2 | Equity Leg Size: 2

Representative program `gen_46.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/schedule.hpp>
#include <ql/time/calendars/target.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/indexes/ibor/euribor.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/currencies/europe.hpp>
#include <ql/instruments/equitytotalreturnswap.hpp>
#include <iostream>
#include <iomanip>
#include <type_traits>

using namespace QuantLib;

template <typename... Args>
using detect_new_trs = decltype(EquityTotalReturnSwap(
    std::declval<Swap::Type>(),
    std::declval<Real>(),
    std::declval<Schedule&>(),
    std::declval<ext::shared_ptr<EquityIndex>>(),
    std::declval<ext::shared_ptr<IborIndex>>(),
    std::declval<DayCounter>(),
    std::declval<Rate>(),
    std::declval<Real>(),
    std::declval<Calendar>(),
    std::declval<BusinessDayConvention>(),
    std::declval<Natural>(),
    std::declval<Frequency>()
));

template <typename, typename = std::void_t<>>
struct has_new_trs : std::false_type {};

template <typename T>
struct has_new_trs<T, std::void_t<detect_new_trs<T>>> : std::true_type {};

template <typename T, typename = std::void_t<>>
struct has_freq_method : std::false_type {};

template <typename T>
struct has_freq_method<T, std::void_t<decltype(std::declval<T>().equityPaymentFrequency())>> : std::true_type {};

template <typename SwapType>
void run_test(SwapType& swap) {
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "Nominal: " << swap.nominal() << "\n";
    std::cout << "Payment Delay: " << swap.paymentDelay() << "\n";
    if constexpr (has_freq_method<SwapType>::value) {
        std::cout << "Equity Payment Frequency: " << static_cast<int>(swap.equityPaymentFrequency()) << "\n";
    } else {
        std::cout << "Equity Payment Frequency: N/A\n";
    }
    std::cout << "Equity Leg Size: " << swap.equityLeg().size() << "\n";
}

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2023);
        Date startDate(15, January, 2023);
        Date endDate(15, January, 2024);
        Schedule schedule(startDate, endDate, Period(6, Months), TARGET(),
                          ModifiedFollowing, ModifiedFollowing,
                          DateGeneration::Backward, false);
        ext::shared_ptr<EquityIndex> eqIndex = ext::make_shared<EquityIndex>("GenericEquity", TARGET(), EURCurrency());
        ext::shared_ptr<IborIndex> iborIndex = ext::make_shared<Euribor6M>();
   
[... truncated, 794 more characters]
```

### 2986-C3: PR #2986, Add optional equity-coupon frequency to equity total return swaps

- Changed library files: ql/instruments/equitytotalreturnswap.cpp, ql/instruments/equitytotalreturnswap.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_32.cpp
- Old version: compile error: no matching function for call to ‘QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(QuantLib::Swap::Type, double, QuantLib::Schedule&, 
- New version: compile error: call of overloaded ‘EquityTotalReturnSwap(QuantLib::Swap::Type, double, QuantLib::Schedule&, boost::shared_ptr<QuantLib::EquityIndex>&, boos

Representative program `gen_32.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/time/date.hpp>
#include <ql/time/period.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/businessdayconvention.hpp>
#include <ql/time/schedule.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/currencies/america.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/indexes/ibor/sofr.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/instruments/equitytotalreturnswap.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2023);
        Date startDate(15, January, 2023);
        Date endDate(15, January, 2024);
        Schedule schedule(startDate, endDate, Period(1, Years), NullCalendar(), Unadjusted, Unadjusted, DateGeneration::Backward, false);
        
        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> divTermStructure = ext::make_shared<FlatForward>(startDate, 0.01, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> intTermStructure = ext::make_shared<FlatForward>(startDate, 0.03, Actual365Fixed());
        ext::shared_ptr<EquityIndex> eqIndex = ext::make_shared<EquityIndex>("GenericEquity", NullCalendar(), USDCurrency(), Handle<Quote>(spot), Handle<YieldTermStructure>(divTermStructure), Handle<YieldTermStructure>(intTermStructure));
        ext::shared_ptr<Sofr> sofr = ext::make_shared<Sofr>(Handle<YieldTermStructure>(intTermStructure));
        
        EquityTotalReturnSwap trs(Swap::Payer, 50000.0, schedule, eqIndex, sofr, Actual365Fixed(), 0.002, 1.0, NullCalendar(), Unadjusted, 0, Monthly);
        
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Overnight TRS equity frequency: " << static_cast<int>(trs.equityPaymentFrequency()) << std::endl;
        std::cout << "Equity leg size: " << trs.equityLeg().size() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

### 2986-C4: PR #2986, Add optional equity-coupon frequency to equity total return swaps

- Changed library files: ql/instruments/equitytotalreturnswap.cpp, ql/instruments/equitytotalreturnswap.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_33.cpp
- Old version: compile error: ‘class QuantLib::EquityTotalReturnSwap’ has no member named ‘equityPaymentFrequency’
- New version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/1b089f4c08dfcb74b69488197440191f6031bff1/./ql/errors.hpp:29,

Representative program `gen_33.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/time/date.hpp>
#include <ql/time/period.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/businessdayconvention.hpp>
#include <ql/time/schedule.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/currencies/america.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/indexes/ibor/usdlibor.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/instruments/equitytotalreturnswap.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2023);
        Date startDate(15, January, 2023);
        Date endDate(15, January, 2024);
        Schedule schedule(startDate, endDate, Period(1, Years), NullCalendar(), Unadjusted, Unadjusted, DateGeneration::Backward, false);
        
        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> divTermStructure = ext::make_shared<FlatForward>(startDate, 0.01, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> intTermStructure = ext::make_shared<FlatForward>(startDate, 0.03, Actual365Fixed());
        ext::shared_ptr<EquityIndex> eqIndex = ext::make_shared<EquityIndex>("GenericEquity", NullCalendar(), USDCurrency(), Handle<Quote>(spot), Handle<YieldTermStructure>(divTermStructure), Handle<YieldTermStructure>(intTermStructure));
        ext::shared_ptr<IborIndex> libor = ext::make_shared<USDLibor>(Period(3, Months), Handle<YieldTermStructure>(intTermStructure));
        
        EquityTotalReturnSwap trs(Swap::Payer, 10000.0, schedule, eqIndex, libor, Actual365Fixed(), 0.0, 1.0, NullCalendar(), Unadjusted, 0);
        
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Default equity frequency: " << static_cast<int>(trs.equityPaymentFrequency()) << std::endl;
        std::cout << "Equity leg size: " << trs.equityLeg().size() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

### 2986-C5: PR #2986, Add optional equity-coupon frequency to equity total return swaps

- Changed library files: ql/instruments/equitytotalreturnswap.cpp, ql/instruments/equitytotalreturnswap.hpp
- Cluster: compile_diff (fails to compile on both), 1 program(s): gen_39.cpp
- Old version: compile error: no matching function for call to ‘QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(QuantLib::Swap::Type, QuantLib::Real&, QuantLib::Sc
- New version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/1b089f4c08dfcb74b69488197440191f6031bff1/./ql/errors.hpp:29,

Representative program `gen_39.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/time/date.hpp>
#include <ql/time/period.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/businessdayconvention.hpp>
#include <ql/time/schedule.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/currencies/america.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/indexes/ibor/usdlibor.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/instruments/equitytotalreturnswap.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2023);
        Date startDate(15, January, 2023);
        Date endDate(15, January, 2024);
        Schedule schedule(startDate, endDate, Period(6, Months), NullCalendar(), Unadjusted, Unadjusted, DateGeneration::Backward, false);
        
        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> divTermStructure = ext::make_shared<FlatForward>(startDate, 0.01, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> intTermStructure = ext::make_shared<FlatForward>(startDate, 0.03, Actual365Fixed());
        ext::shared_ptr<EquityIndex> eqIndex = ext::make_shared<EquityIndex>("GenericEquity", NullCalendar(), USDCurrency(), Handle<Quote>(spot), Handle<YieldTermStructure>(divTermStructure), Handle<YieldTermStructure>(intTermStructure));
        ext::shared_ptr<IborIndex> libor = ext::make_shared<USDLibor>(Period(3, Months), Handle<YieldTermStructure>(intTermStructure));
        
        Real nominal = 25000.0;
        Real gearing = 1.5;
        EquityTotalReturnSwap trs(Swap::Payer, nominal, schedule, eqIndex, libor, Actual365Fixed(), 0.005, gearing, NullCalendar(), Unadjusted, 0, Semiannual);
        
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Nominal: " << trs.nominal() << std::endl;
        std::cout << "Gearing: " << trs.gearing() << std::endl;
        std::cout << "Margin: " << trs.margin() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Error: " << e.what() << std::endl;
    }
    return 0;
}
```

### 2986-C6: PR #2986, Add optional equity-coupon frequency to equity total return swaps

- Changed library files: ql/instruments/equitytotalreturnswap.cpp, ql/instruments/equitytotalreturnswap.hpp
- Cluster: compile_diff (fails to compile on old), 1 program(s): gen_47.cpp
- Old version: compile error: no matching function for call to ‘QuantLib::EquityTotalReturnSwap::EquityTotalReturnSwap(QuantLib::Swap::Type, double, QuantLib::Schedule&, 
- New version: output: Supported: true | Nominal: 5000000.0000 | Payment Delay: 1 | Equity Payment Frequency: 4 | Equity Leg Size: 4

Representative program `gen_47.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/schedule.hpp>
#include <ql/time/calendars/unitedstates.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/indexes/ibor/sofr.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/currencies/america.hpp>
#include <ql/instruments/equitytotalreturnswap.hpp>
#include <iostream>
#include <iomanip>
#include <type_traits>

using namespace QuantLib;

template <typename... Args>
using detect_new_trs = decltype(EquityTotalReturnSwap(
    std::declval<Swap::Type>(),
    std::declval<Real>(),
    std::declval<Schedule&>(),
    std::declval<ext::shared_ptr<EquityIndex>>(),
    std::declval<ext::shared_ptr<OvernightIndex>>(),
    std::declval<DayCounter>(),
    std::declval<Rate>(),
    std::declval<Real>(),
    std::declval<Calendar>(),
    std::declval<BusinessDayConvention>(),
    std::declval<Natural>(),
    std::declval<Frequency>()
));

template <typename, typename = std::void_t<>>
struct has_new_trs : std::false_type {};

template <typename T>
struct has_new_trs<T, std::void_t<detect_new_trs<T>>> : std::true_type {};

template <typename, typename = std::void_t<>>
struct has_freq_method : std::false_type {};

template <typename T>
struct has_freq_method<T, std::void_t<decltype(std::declval<T>().equityPaymentFrequency())>> : std::true_type {};

template <typename SwapType>
void run_test(SwapType& swap) {
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "Nominal: " << swap.nominal() << "\n";
    std::cout << "Payment Delay: " << swap.paymentDelay() << "\n";
    if constexpr (has_freq_method<SwapType>::value) {
        std::cout << "Equity Payment Frequency: " << static_cast<int>(swap.equityPaymentFrequency()) << "\n";
    } else {
        std::cout << "Equity Payment Frequency: N/A\n";
    }
    std::cout << "Equity Leg Size: " << swap.equityLeg().size() << "\n";
}

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2023);
        Date startDate(15, January, 2023);
        Date endDate(15, January, 2024);
        Schedule schedule(startDate, endDate, Period(3, Months), UnitedStates(UnitedStates::GovernmentBond),
                          Following, Following,
                          DateGeneration::Backward, false);
        ext::shared_ptr<EquityIndex> eqIndex = ext::make_shared<EquityIndex>("USEquity", UnitedStates(UnitedStates::GovernmentBond), USDCurrency());
        ext::shared_ptr<Ove
[... truncated, 916 more characters]
```

---

- PR: https://github.com/lballabio/QuantLib/pull/3023

### Pull request #3023: Add return type to `EquityIndex`

#### Description
Related to https://github.com/lballabio/QuantLib/issues/2862

Add EquityIndex::ReturnType (Price, TotalReturn, ExcessReturn) as the
last constructor argument, defaulting to Price. The forward is
projected as:

- Price: spot * P_D(T) / P_R(T) (unchanged)
- TotalReturn: spot / P_R(T)
- ExcessReturn: spot

Past fixings are unaffected and clone() preserves the return type.
EquityQuantoCashFlowPricer now rejects non-price return indexes.

#### Commit message


#### Discussion before merge
- CLAassistant: [![CLA assistant check](https://cla-assistant.io/pull/badge/signed)](https://cla-assistant.io/lballabio/QuantLib?pullRequest=3023) <br/>All committers have signed the CLA.
- lballabio: Thanks!  Please check the CLAassistant comment.
- coveralls: [![Coverage Status](https://coveralls.io/builds/83066209/badge)](https://coveralls.io/builds/83066209)

coverage: 80.094% (+0.001%) from 80.093% — **ThiagoRodriguess:feature/issue-2862-equity-index-return-type** into **lballabio:master**
- lballabio: Is it the index itself that quotes with the funding already deduced (or that reinvests the dividends), or is it the calculation of the cash flow that deducts the funding from the return of the index?

(Trying to figure out if this enum belongs here or in `EquityCashFlow`.)
- ThiagoRodriguess: It's the index itself. The return type describes how the provider builds the published level (e.g. S&P 500 vs S&P 500 Total Return, or Bloomberg Commodity ER vs TR), so it determines both the past fixings and the projected forward, regardless of the instrument referencing the index.

`EquityCashFlow` only computes N·(I(T)/I(0) − 1), and in `EquityTotalReturnSwap` any funding paid on top of the index return is already modelled by the interest-rate leg, so deducting it in the cash flow would count it twice. That's why I kept the enum in `EquityIndex`.

I've amended the original commit (the branch was force-pushed) to make this explicit in the docs: the return type is now documented as a property of the published index, with funding left to the instrument. I also documented that the excess-return forward assumes the index deducts funding at the rate of the interest curve; if the deducted rate differs (a spread over the overnight rate or a fixed decrement), a price index whose dividend curve carries that rate can be used instead.

I'll also sign the CLA.

#### Changed functions (from changes.py)
- QuantLib::EquityIndex::returnType_ (private); reached from the public API through: QuantLib::EquityIndex::returnType()
- QuantLib::EquityIndex::spot_ (private); reached from the public API through: QuantLib::EquityIndex::spot()
- QuantLib::EquityIndex::forecastFixing(const Date &) (public)
- QuantLib::EquityIndex (public)
- QuantLib::EquityQuantoCashFlowPricer::initialize(const EquityCashFlow &) (public)
- QuantLib::EquityIndex::clone(const Handle<YieldTermStructure> &, const Handle<YieldTermStructure> &, const Handle<Quote> &) (public)
- QuantLib::EquityIndex::EquityIndex(std::string, Calendar, Currency, Handle<YieldTermStructure>, Handle<YieldTermStructure>, Handle<Quote>, ReturnType) (public)
- QuantLib::EquityIndex::ReturnType (public)
- QuantLib::EquityIndex::ReturnType::ExcessReturn (public)
- QuantLib::EquityIndex::ReturnType::Price (public)
- QuantLib::EquityIndex::ReturnType::TotalReturn (public)
- QuantLib::EquityIndex::returnType() (public)
- QuantLib::EquityIndex::EquityIndex(std::string, Calendar, Currency, Handle<YieldTermStructure>, Handle<YieldTermStructure>, Handle<Quote>) (public)
- QuantLib::EquityIndex::spot() (public)

#### Diff of the library source (before -> after)
```diff
(library diff unavailable: no clone in repos/; see the PR link above)
```

## Clusters of PR #3023 to label

### 3023-C1: PR #3023, Add return type to `EquityIndex`

- Changed library files: ql/cashflows/equitycashflow.cpp, ql/indexes/equityindex.cpp, ql/indexes/equityindex.hpp
- Cluster: compile_diff (fails to compile on both), 15 program(s): gen_02.cpp, gen_03.cpp, gen_04.cpp, gen_05.cpp, gen_06.cpp, gen_07.cpp
- Old version: compile error: ‘TotalReturn’ is not a member of ‘QuantLib::EquityIndex’
- New version: compile error: no matching function for call to ‘QuantLib::EquityIndex::EquityIndex(const char [8], QuantLib::TARGET, QuantLib::EURCurrency, <brace-enclose

Representative program `gen_02.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/currencies/europe.hpp>
#include <ql/time/calendars/target.hpp>
#include <ql/quotes/simplequote.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        auto spot = ext::make_shared<SimpleQuote>(150.0);
        EquityIndex index("TRIndex", TARGET(), EURCurrency(), {}, {}, spot, EquityIndex::TotalReturn);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "ReturnType: " << static_cast<int>(index.returnType()) << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 3023-C2: PR #3023, Add return type to `EquityIndex`

- Changed library files: ql/cashflows/equitycashflow.cpp, ql/indexes/equityindex.cpp, ql/indexes/equityindex.hpp
- Cluster: output_diff, 5 program(s): gen_28.cpp, gen_29.cpp, gen_30.cpp, gen_31.cpp, gen_32.cpp
- First difference (old -> new): `supported: 0` -> `supported: 1`
- Old version: output: supported: 0 | Price forecast: 100.170007
- New version: output: supported: 1 | Price forecast: 100.170007 | TR forecast: 100.255119 | ER forecast: 100.000000

Representative program `gen_28.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/calendar.hpp>
#include <ql/time/calendars/target.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/currencies/europe.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/handle.hpp>
#include <ql/termstructures/yieldtermstructure.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/indexes/equityindex.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

template <class T, class = void> struct can_use_return_type : std::false_type {};
template <class T>
struct can_use_return_type<T, std::void_t<typename T::ReturnType>> : std::true_type {};

template <class T>
void probeAndRun(Date fixingDate, Calendar cal, Currency curr, Handle<YieldTermStructure> interest, Handle<YieldTermStructure> dividend, Handle<Quote> spotHandle) {
    std::cout << "supported: " << can_use_return_type<T>::value << "\n";
    if constexpr (can_use_return_type<T>::value) {
        T idxPrice("PriceIdx", cal, curr, interest, dividend, spotHandle, T::Price);
        T idxTR("TRIdx", cal, curr, interest, dividend, spotHandle, T::TotalReturn);
        T idxER("ERIdx", cal, curr, interest, dividend, spotHandle, T::ExcessReturn);
        std::cout << "Price forecast: " << idxPrice.forecastFixing(fixingDate) << "\n";
        std::cout << "TR forecast: " << idxTR.forecastFixing(fixingDate) << "\n";
        std::cout << "ER forecast: " << idxER.forecastFixing(fixingDate) << "\n";
    } else {
        T idx("Idx", cal, curr, interest, dividend, spotHandle);
        std::cout << "Price forecast: " << idx.forecastFixing(fixingDate) << "\n";
    }
}

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date fixingDate(15, February, 2026);
        Calendar cal = TARGET();
        ext::shared_ptr<Quote> spotQuote = ext::make_shared<SimpleQuote>(100.0);
        Handle<Quote> spotHandle(spotQuote);
        Handle<YieldTermStructure> interest(ext::make_shared<FlatForward>(Date(15, January, 2026), 0.03, Actual365Fixed()));
        Handle<YieldTermStructure> dividend(ext::make_shared<FlatForward>(Date(15, January, 2026), 0.01, Actual365Fixed()));

        std::cout << std::fixed << std::setprecision(6);
        probeAndRun<EquityIndex>(fixingDate, cal, EURCurrency(), interest, dividend, spotHandle);
    } catch (std::exception& e) {
        std::cout << "Exception: " << e.what() <<
[... truncated, 28 more characters]
```

### 3023-C3: PR #3023, Add return type to `EquityIndex`

- Changed library files: ql/cashflows/equitycashflow.cpp, ql/indexes/equityindex.cpp, ql/indexes/equityindex.hpp
- Cluster: compile_diff (fails to compile on both), 3 program(s): gen_08.cpp, gen_09.cpp, gen_10.cpp
- Old version: compile error: ‘Price’ is not a member of ‘QuantLib::EquityIndex’
- New version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/c98e9059fd1370a3005bda84e06d21853b414138/./ql/errors.hpp:29,

Representative program `gen_08.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/cashflows/equitycashflow.hpp>
#include <ql/indexes/equityindex.hpp>
#include <ql/currencies/europe.hpp>
#include <ql/currencies/america.hpp>
#include <ql/time/calendars/target.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date date(15, July, 2026);
        auto spot = ext::make_shared<SimpleQuote>(100.0);
        auto index = ext::make_shared<EquityIndex>("PriceIndex", TARGET(), USDCurrency(), Handle<YieldTermStructure>(), Handle<YieldTermStructure>(), spot, EquityIndex::Price);
        EquityCashFlow cf(1000.0, index, Date(15, January, 2026), date, date, true);
        auto quantoTS = Handle<YieldTermStructure>(ext::make_shared<FlatForward>(Date(15, January, 2026), 0.02, Actual365Fixed()));
        auto eqVol = Handle<BlackVolTermStructure>(ext::make_shared<BlackConstantVol>(Date(15, January, 2026), TARGET(), 0.20, Actual365Fixed()));
        auto fxVol = Handle<BlackVolTermStructure>(ext::make_shared<BlackConstantVol>(Date(15, January, 2026), TARGET(), 0.10, Actual365Fixed()));
        auto corr = Handle<Quote>(ext::make_shared<SimpleQuote>(0.5));
        EquityQuantoCashFlowPricer pricer(quantoTS, eqVol, fxVol, corr);
        pricer.initialize(cf);
        std::cout << std::fixed << std::setprecision(10);
        std::cout << "Quanto pricer initialized successfully for Price index." << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

---

- PR: https://github.com/lballabio/QuantLib/pull/3028

### Pull request #3028: Add rebates to the analytic double-barrier engine

#### Description
`AnalyticDoubleBarrierEngine` never reads `arguments_.rebate`, so a non-zero rebate is silently ignored. For a 100-strike call with barriers 80/130, rebate 3, 25% volatility and 180 days, it returns 3.544 for the knock-out and 4.139 for the knock-in, while `BinomialDoubleBarrierEngine` gives 4.567 and 6.051.

This PR adds the rebate using the same convention as the lattice and Monte Carlo engines:

* for knock-outs it is paid at the first hit of either barrier, which is the sum of the KIKO and KOKI binaries priced by `AnalyticDoubleBarrierBinaryEngine`;
* for knock-ins it is paid at expiry if no barrier is hit, which is the knock-out (double no-touch) binary.

The binaries use the option strike, so that they pick the same volatility as the option when there's a smile.

With the fix the engine returns 4.562 and 6.056. The rebate value agrees with the lattice engine to about 0.4%, and the remaining difference has the sign expected from the lattice's discrete barrier monitoring (it misses some hits, so it slightly underprices the knock-out rebate and overprices the knock-in one). The code only runs for a non-zero rebate, so existing results are unchanged.

The quanto engine, which passes the rebate through to this engine, now includes it as well. `VannaVolgaDoubleBarrierEngine` now rejects a non-zero rebate, since its smile adjustment and in-out parity don't account for it yet; proper support can follow in a separate PR.

**Tests:** `testAnalyticRebate` checks both rebate values against `BinomialDoubleBarrierEngine`, checks that with zero rates the knock-out and knock-in rebates add up to the rebate itself, and checks that with a volatility smile the price matches a flat volatility equal to the smile at the option strike. `testVannaVolgaRejectsRebate` checks that the vanna-volga engine throws for a non-zero rebate and still prices without one. Both fail on master and pass with this change.

#### Commit message


#### Discussion before merge
- lballabio: I've let an AI reviewer loose on your PR.  Here's the oracle:

---

The description says the vanna-volga and quanto engines "now include [the rebate] as well". That holds for knock-outs. For knock-ins in VannaVolgaDoubleBarrierEngine the result is now wrong.

**Cause**. vannavolgadoublebarrierengine.hpp always prices a knock-out with the Black-Scholes engine, passing arguments_.rebate (lines ~187-189). It smile-adjusts that price and caps it to [0, vanilla]. For a knock-in it then uses parity (line ~392):

inPrice = vanillaOption - outPrice;

Before this PR the BS engine ignored the rebate, so outPrice was rebate-free and parity was consistent. Now outPrice includes the at-hit knock-out rebate.

**Effect**. Let KO₀ and KI₀ be the prices without a rebate, so vanilla = KO₀ + KI₀. Let A be the value of the at-hit rebate (KIKO + KOKI) and N the value of the expiry rebate (double no-touch).

- Correct knock-in with rebate: KI₀ + N.
- Vanna-volga now: vanilla − (KO₀ + A) = KI₀ − A.

The knock-in subtracts a rebate it never pays and omits the one it does pay. The error is −(A + N), roughly the full rebate times the discount factor. So adding a rebate now makes the vanna-volga knock-in che
[... truncated, 582 more characters]
- csarushan1729: Ha, the oracle has spoken, and it’s right on both counts! I’ve pushed the fixes: the rebate now uses the option strike, and the vanna-volga engine rejects non-zero rebates with a QL_REQUIRE, with tests for both. I’ve also corrected the description, which overstated what the vanna-volga engine does. Happy to look into proper rebate support for vanna-volga as a follow-up PR once this one is in.
- coveralls: [![Coverage Status](https://coveralls.io/builds/83123682/badge)](https://coveralls.io/builds/83123682)

coverage: 80.128% (+0.4%) from 79.729% — **csarushan1729:fix-double-barrier-rebate** into **lballabio:master**
- lballabio: We should use the actual option strike here, so that we pick the correct volatility in case there's a smile.
- csarushan1729: Done! With a strike-dependent surface the old version actually threw, since strike 0 was outside the surface’s range, so good catch. The test now checks that the price with a smile matches a flat vol equal to the smile at the option strike.

#### Changed functions (from changes.py)
- QuantLib::(anonymous)::rebateValue(const ext::shared_ptr<GeneralizedBlackScholesProcess> &, const DoubleBarrierOption::arguments &) (private); reached from the public API through: QuantLib::AnalyticDoubleBarrierEngine::calculate()
- QuantLib::VannaVolgaDoubleBarrierEngine::calculate() (public)
- QuantLib::AnalyticDoubleBarrierEngine::calculate() (public)

#### Diff of the library source (before -> after)
```diff
(library diff unavailable: no clone in repos/; see the PR link above)
```

## Clusters of PR #3028 to label

### 3028-C1: PR #3028, Add rebates to the analytic double-barrier engine

- Changed library files: ql/experimental/barrieroption/vannavolgadoublebarrierengine.hpp, ql/pricingengines/barrier/analyticdoublebarrierengine.cpp
- Cluster: compile_diff (fails to compile on both), 17 program(s): gen_01.cpp, gen_02.cpp, gen_03.cpp, gen_06.cpp, gen_07.cpp, gen_09.cpp
- Old version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/908964c2085f75f03dce3e297c32c1e98a62ba44/./ql/errors.hpp:29,
- New version: compile error: from /home/parvic/PR-regression/cache/worktrees/quantlib/4cb81c9aa8e32baf8967de1fabefec0d26fbaeaa/./ql/errors.hpp:29,

Representative program `gen_01.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/period.hpp>
#include <ql/time/calendar.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/instruments/doublebarrieroption.hpp>
#include <ql/pricingengines/barrier/analyticdoublebarrierengine.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/handle.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date expiry = Date(15, July, 2026);
        
        auto spot = ext::make_shared<SimpleQuote>(100.0);
        auto qTS = ext::make_shared<FlatForward>(0.0, Actual365Fixed());
        auto rTS = ext::make_shared<FlatForward>(0.05, Actual365Fixed());
        auto volTS = ext::make_shared<BlackConstantVol>(Date(15, January, 2026), NullCalendar(), 0.25, Actual365Fixed());
        
        auto process = ext::make_shared<GeneralizedBlackScholesProcess>(
            Handle<Quote>(spot), Handle<YieldTermStructure>(qTS),
            Handle<YieldTermStructure>(rTS), Handle<BlackVolTermStructure>(volTS));
            
        auto payoff = ext::make_shared<PlainVanillaPayoff>(Option::Call, 100.0);
        auto exercise = ext::make_shared<EuropeanExercise>(expiry);
        
        DoubleBarrierOption option(DoubleBarrier::KnockOut, 80.0, 130.0, 3.0, payoff, exercise);
        option.setPricingEngine(ext::make_shared<AnalyticDoubleBarrierEngine>(process));
        
        std::cout << std::fixed << std::setprecision(10) << option.NPV() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 3028-C2: PR #3028, Add rebates to the analytic double-barrier engine

- Changed library files: ql/experimental/barrieroption/vannavolgadoublebarrierengine.hpp, ql/pricingengines/barrier/analyticdoublebarrierengine.cpp
- Cluster: output_diff, 1 program(s): gen_27.cpp
- First difference (old -> new): `2.22122` -> `2.53493`
- Old version: output: 2.22122
- New version: output: 2.53493

Representative program `gen_27.cpp`:

```cpp
#include <ql/qldefines.hpp>
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/weekday.hpp>
#include <ql/time/frequency.hpp>
#include <ql/time/period.hpp>
#include <ql/time/calendar.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/instruments/doublebarrieroption.hpp>
#include <ql/pricingengines/barrier/analyticdoublebarrierengine.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/handle.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <iostream>
#include <iomanip>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date expiry = Date(15, July, 2026);
        
        auto spot = ext::make_shared<SimpleQuote>(100.0);
        auto qTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.0, Actual365Fixed());
        auto rTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.05, Actual365Fixed());
        auto volTS = ext::make_shared<BlackConstantVol>(Date(15, January, 2026), NullCalendar(), 0.20, Actual365Fixed());
        
        auto process = ext::make_shared<GeneralizedBlackScholesProcess>(
            Handle<Quote>(spot), Handle<YieldTermStructure>(qTS),
            Handle<YieldTermStructure>(rTS), Handle<BlackVolTermStructure>(volTS));
            
        auto payoff = ext::make_shared<PlainVanillaPayoff>(Option::Call, 100.0);
        auto exercise = ext::make_shared<EuropeanExercise>(expiry);
        
        DoubleBarrierOption option(DoubleBarrier::KnockOut, 80.0, 120.0, 1.0, payoff, exercise);
        option.setPricingEngine(ext::make_shared<AnalyticDoubleBarrierEngine>(process));
        
        std::cout << option.NPV() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "Caught expected exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 3028-C3: PR #3028, Add rebates to the analytic double-barrier engine

- Changed library files: ql/experimental/barrieroption/vannavolgadoublebarrierengine.hpp, ql/pricingengines/barrier/analyticdoublebarrierengine.cpp
- Cluster: output_diff, 1 program(s): gen_29.cpp
- First difference (old -> new): `4.1915690291` -> `4.7129238703`
- Old version: output: 4.1915690291
- New version: output: 4.7129238703

Representative program `gen_29.cpp`:

```cpp
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/doublebarrieroption.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <ql/pricingengines/barrier/analyticdoublebarrierengine.hpp>
#include <iostream>
#include <iomanip>
#include <exception>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date expiry(15, July, 2026);

        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> rTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.03, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> qTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.01, Actual365Fixed());
        ext::shared_ptr<BlackVolTermStructure> volTS = ext::make_shared<BlackConstantVol>(Date(15, January, 2026), NullCalendar(), 0.20, Actual365Fixed());

        auto process = ext::make_shared<BlackScholesMertonProcess>(Handle<Quote>(spot), Handle<YieldTermStructure>(qTS), Handle<YieldTermStructure>(rTS), Handle<BlackVolTermStructure>(volTS));

        ext::shared_ptr<StrikedTypePayoff> payoff = ext::make_shared<PlainVanillaPayoff>(Option::Call, 100.0);
        ext::shared_ptr<Exercise> exercise = ext::make_shared<EuropeanExercise>(expiry);

        DoubleBarrierOption option(DoubleBarrier::KnockOut, 80.0, 130.0, 3.0, payoff, exercise);
        option.setPricingEngine(ext::make_shared<AnalyticDoubleBarrierEngine>(process));

        std::cout << std::fixed << std::setprecision(10) << option.NPV() << std::endl;
    } catch (std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 3028-C4: PR #3028, Add rebates to the analytic double-barrier engine

- Changed library files: ql/experimental/barrieroption/vannavolgadoublebarrierengine.hpp, ql/pricingengines/barrier/analyticdoublebarrierengine.cpp
- Cluster: output_diff, 1 program(s): gen_30.cpp
- First difference (old -> new): `1.8718700517` -> `4.3085909916`
- Old version: output: 1.8718700517
- New version: output: 4.3085909916

Representative program `gen_30.cpp`:

```cpp
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/doublebarrieroption.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <ql/pricingengines/barrier/analyticdoublebarrierengine.hpp>
#include <iostream>
#include <iomanip>
#include <exception>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date expiry(15, July, 2026);

        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> rTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.03, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> qTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.01, Actual365Fixed());
        ext::shared_ptr<BlackVolTermStructure> volTS = ext::make_shared<BlackConstantVol>(Date(15, January, 2026), NullCalendar(), 0.20, Actual365Fixed());

        auto process = ext::make_shared<BlackScholesMertonProcess>(Handle<Quote>(spot), Handle<YieldTermStructure>(qTS), Handle<YieldTermStructure>(rTS), Handle<BlackVolTermStructure>(volTS));

        ext::shared_ptr<StrikedTypePayoff> payoff = ext::make_shared<PlainVanillaPayoff>(Option::Call, 100.0);
        ext::shared_ptr<Exercise> exercise = ext::make_shared<EuropeanExercise>(expiry);

        DoubleBarrierOption option(DoubleBarrier::KnockIn, 80.0, 130.0, 3.0, payoff, exercise);
        option.setPricingEngine(ext::make_shared<AnalyticDoubleBarrierEngine>(process));

        std::cout << std::fixed << std::setprecision(10) << option.NPV() << std::endl;
    } catch (std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

### 3028-C5: PR #3028, Add rebates to the analytic double-barrier engine

- Changed library files: ql/experimental/barrieroption/vannavolgadoublebarrierengine.hpp, ql/pricingengines/barrier/analyticdoublebarrierengine.cpp
- Cluster: output_diff, 1 program(s): gen_31.cpp
- First difference (old -> new): `4.0740032424` -> `4.6844294408`
- Old version: output: 4.0740032424
- New version: output: 4.6844294408

Representative program `gen_31.cpp`:

```cpp
#include <ql/settings.hpp>
#include <ql/time/date.hpp>
#include <ql/time/calendars/nullcalendar.hpp>
#include <ql/time/daycounters/actual365fixed.hpp>
#include <ql/instruments/doublebarrieroption.hpp>
#include <ql/instruments/payoffs.hpp>
#include <ql/exercise.hpp>
#include <ql/handle.hpp>
#include <ql/quote.hpp>
#include <ql/quotes/simplequote.hpp>
#include <ql/termstructures/yield/flatforward.hpp>
#include <ql/termstructures/volatility/equityfx/blackconstantvol.hpp>
#include <ql/processes/blackscholesprocess.hpp>
#include <ql/pricingengines/barrier/analyticdoublebarrierengine.hpp>
#include <iostream>
#include <iomanip>
#include <exception>

using namespace QuantLib;

int main() {
    try {
        Settings::instance().evaluationDate() = Date(15, January, 2026);
        Date expiry(15, July, 2026);

        ext::shared_ptr<SimpleQuote> spot = ext::make_shared<SimpleQuote>(100.0);
        ext::shared_ptr<YieldTermStructure> rTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.03, Actual365Fixed());
        ext::shared_ptr<YieldTermStructure> qTS = ext::make_shared<FlatForward>(Date(15, January, 2026), 0.01, Actual365Fixed());
        ext::shared_ptr<BlackVolTermStructure> volTS = ext::make_shared<BlackConstantVol>(Date(15, January, 2026), NullCalendar(), 0.20, Actual365Fixed());

        auto process = ext::make_shared<BlackScholesMertonProcess>(Handle<Quote>(spot), Handle<YieldTermStructure>(qTS), Handle<YieldTermStructure>(rTS), Handle<BlackVolTermStructure>(volTS));

        ext::shared_ptr<StrikedTypePayoff> payoff = ext::make_shared<PlainVanillaPayoff>(Option::Put, 100.0);
        ext::shared_ptr<Exercise> exercise = ext::make_shared<EuropeanExercise>(expiry);

        DoubleBarrierOption option(DoubleBarrier::KnockOut, 75.0, 125.0, 4.0, payoff, exercise);
        option.setPricingEngine(ext::make_shared<AnalyticDoubleBarrierEngine>(process));

        std::cout << std::fixed << std::setprecision(10) << option.NPV() << std::endl;
    } catch (std::exception& e) {
        std::cout << "Exception: " << e.what() << std::endl;
    }
    return 0;
}
```

---

- PR: https://github.com/lballabio/QuantLib/pull/3033

### Pull request #3033: Fixes for Japan calendar

#### Description
Fix the number_of_leap_years calculation for the equinox holidays and improve historical rules for the Golden Week holidays.

#### Commit message


#### Discussion before merge
- coveralls: [![Coverage Status](https://coveralls.io/builds/82911580/badge)](https://coveralls.io/builds/82911580)

coverage: 79.73% (+0.001%) from 79.729% — **eltoder:feature/jpy-equinox** into **lballabio:master**

#### Changed functions (from changes.py)
- QuantLib::Japan::Impl::isBusinessDay(const Date &) (private); reached from the public API through: QuantLib::Calendar::isBusinessDay(const Date &), QuantLib::Japan::Japan(), QuantLib::operator!=(const Calendar &, const Calendar &), QuantLib::operator<<(std::ostream &, const Calendar &), QuantLib::operator==(const Calendar &, const Calendar &), QuantLib::sinkingSchedule(const Date &, const Period &, const Frequency &, const Calendar &), QuantLib::historicalForwardRatesAnalysis(SequenceStatistics &, std::vector<Date> &, std::vector<std::string> &, std::vector<Date> &, std::vector<std::string> &, std::vector<Period> &, const Date &, const Date &, const Period &, const ext::shared_ptr<InterestRateIndex> &, const Period &, const Period &, const std::vector<ext::shared_ptr<IborIndex>> &, const std::vector<ext::shared_ptr<SwapIndex>> &, const DayCounter &, Real, const Interpolator &), QuantLib::FloatingDigitalLeg(const Schedule &, const std::vector<Real> &, const ext::shared_ptr<InterestRateIndexType> &, const DayCounter &, BusinessDayConvention, const std::vector<Natural> &, const std::vector<Real> &, const std::vector<Spread> &, bool, const std::vector<Rate> &, Position::Type, bool, const std::vector<Rate> &, const std::vector<Rate> &, Position::Type, bool, const std::vector<Rate> &, const ext::shared_ptr<DigitalReplication> &, bool), QuantLib::FloatingLeg(const Schedule &, const std::vector<Real> &, const ext::shared_ptr<InterestRateIndexType> &, const DayCounter &, BusinessDayConvention, const std::vector<Natural> &, const std::vector<Real> &, const std::vector<Spread> &, const std::vector<Rate> &, const std::vector<Rate> &, bool, bool, Integer, Calendar, Period, Calendar, BusinessDayConvention, bool, BusinessDayConvention), QuantLib::AbcdAtmVolCurve::AbcdAtmVolCurve(Natural, const Calendar &, const std::vector<Period> &, const std::vector<Handle<Quote>> &, std::vector<bool>, BusinessDayConvention, const DayCounter &)

#### Diff of the library source (before -> after)
```diff
(library diff unavailable: no clone in repos/; see the PR link above)
```

## Clusters of PR #3033 to label

### 3033-C1: PR #3033, Fixes for Japan calendar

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

### 3033-C2: PR #3033, Fixes for Japan calendar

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

### 3033-C3: PR #3033, Fixes for Japan calendar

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

### 3033-C4: PR #3033, Fixes for Japan calendar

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

### 3033-C5: PR #3033, Fixes for Japan calendar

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

---

- PR: https://github.com/lballabio/QuantLib/pull/3080

### Pull request #3080: Fix theta and vanna in BachelierCalculator

#### Description
`BachelierCalculator::theta()` used `gamma(spot)` in the diffusion term. The normal volatility in the calculator is the volatility of the forward, so the term needs the forward gamma; with the spot gamma it is off by a factor (F/S)² whenever the forward and the spot differ, that is, whenever r ≠ q. With the change, theta is the derivative of the price with respect to time to maturity, as `BlackCalculator::theta()` already is (it matches the same finite difference).

`vanna()` left out the discount factor that `vega()` includes, so it wasn't the derivative of `vega()`. It is now written in terms of `vega()`, as `BlackCalculator::vanna()` is. The header describes it as the sensitivity of vega to spot, but it takes no spot and the existing finite-difference test checks it against the forward, so I kept the forward.

Call with S = 98, K = 105, r = 4%, q = 1%, σ = 20, T = 1.5 (forward 102.51, discount 0.9418):

| | before | after | finite difference |
|---|---|---|---|
| theta | -4.34703 | -4.05962 | -4.05962 (price with T ± h) |
| vanna | 0.0020167 | 0.0018992 | 0.0018992 (vega with F ± h) |

For the put, theta goes from -1.35703 to -1.06962. The old vanna is the right one divided by the discount.

The theta and vanna references in `testBachelierCalculatorGreeks` matched the previous formulas (spot 98 vs forward 100, discount 0.95), so I updated them. The new test checks both against finite differences with non-zero carry, for a call and a put; it fails before the change and passes after.

#### Commit message


#### Discussion before merge
- boring-cyborg[bot]: Thanks for opening this pull request!  It might take a while before we look at it, so don't worry if there seems to be no feedback.  We'll get to it.
- CLAassistant: [![CLA assistant check](https://cla-assistant.io/pull/badge/signed)](https://cla-assistant.io/lballabio/QuantLib?pullRequest=3080) <br/>All committers have signed the CLA.
- coveralls: [![Coverage Status](https://coveralls.io/builds/83082436/badge)](https://coveralls.io/builds/83082436)

coverage: 80.093%. remained the same — **nishant9144:nishant9144-patch-1** into **lballabio:master**

#### Changed functions (from changes.py)
- QuantLib::BachelierCalculator::theta(Real, Time) (public)
- QuantLib::BachelierCalculator::vanna(Time) (public)

#### Diff of the library source (before -> after)
```diff
(library diff unavailable: no clone in repos/; see the PR link above)
```

## Clusters of PR #3080 to label

### 3080-C1: PR #3080, Fix theta and vanna in BachelierCalculator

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

