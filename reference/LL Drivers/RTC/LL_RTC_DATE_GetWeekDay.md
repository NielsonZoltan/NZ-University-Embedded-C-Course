---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 6d1820fa86c3
---
# LL_RTC_DATE_GetWeekDay

**Get Week day**

```c
uint32_t LL_RTC_DATE_GetWeekDay(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- if RTC shadow registers are not bypassed (BYPSHAD=0), need to check if RSF flag is set before reading this bit

## Registers it touches
- `RTC_DR` `WDU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
