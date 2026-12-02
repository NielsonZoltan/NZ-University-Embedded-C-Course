---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ec5841a647d5
---
# LL_RTC_ALMB_SetWeekDay

**Set ALARM B Weekday**

```c
void LL_RTC_ALMB_SetWeekDay(RTC_TypeDef *RTCx, uint32_t WeekDay);
```

## Parameters
- `RTCx`: RTC Instance
- `WeekDay`: This parameter can be one of the following values: LL_RTC_WEEKDAY_MONDAY LL_RTC_WEEKDAY_TUESDAY LL_RTC_WEEKDAY_WEDNESDAY LL_RTC_WEEKDAY_THURSDAY LL_RTC_WEEKDAY_FRIDAY LL_RTC_WEEKDAY_SATURDAY LL_RTC_WEEKDAY_SUNDAY

## Returns
None

## Registers it touches
- `RTC_ALRMBR` `DU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
