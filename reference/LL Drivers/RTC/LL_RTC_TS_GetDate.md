---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 80b7c5d4593c
---
# LL_RTC_TS_GetDate

**Get Timestamp date (WeekDay, Day and Month) in BCD format**

```c
uint32_t LL_RTC_TS_GetDate(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Combination of Weekday, Day and Month

## Notes from ST
- helper macros __LL_RTC_GET_WEEKDAY, __LL_RTC_GET_MONTH, and __LL_RTC_GET_DAY are available to get independently each parameter.

## Registers it touches
- `RTC_TSDR` `DU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
