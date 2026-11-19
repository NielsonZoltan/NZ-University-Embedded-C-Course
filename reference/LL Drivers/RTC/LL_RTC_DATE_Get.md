---
tags: [reference, function, ll, module-rtc]
status: stub
gen: af6ff8c6de95
---
# LL_RTC_DATE_Get

**Get date (WeekDay, Day, Month and Year) in BCD format**

```c
uint32_t LL_RTC_DATE_Get(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Combination of WeekDay, Day, Month and Year (Format: 0xWWDDMMYY).

## Notes from ST
- if RTC shadow registers are not bypassed (BYPSHAD=0), need to check if RSF flag is set before reading this bit
- helper macros __LL_RTC_GET_WEEKDAY, __LL_RTC_GET_YEAR, __LL_RTC_GET_MONTH, and __LL_RTC_GET_DAY are available to get independently each parameter.

## Registers it touches
- `RTC_DR` `YU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
