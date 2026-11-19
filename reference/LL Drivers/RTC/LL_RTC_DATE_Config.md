---
tags: [reference, function, ll, module-rtc]
status: stub
gen: cd7d5974fa07
---
# LL_RTC_DATE_Config

**Set date (WeekDay, Day, Month and Year) in BCD format**

```c
void LL_RTC_DATE_Config(RTC_TypeDef *RTCx, uint32_t WeekDay, uint32_t Day, uint32_t Month, uint32_t Year);
```

## Parameters
- `RTCx`: RTC Instance
- `WeekDay`: This parameter can be one of the following values: LL_RTC_WEEKDAY_MONDAY LL_RTC_WEEKDAY_TUESDAY LL_RTC_WEEKDAY_WEDNESDAY LL_RTC_WEEKDAY_THURSDAY LL_RTC_WEEKDAY_FRIDAY LL_RTC_WEEKDAY_SATURDAY LL_RTC_WEEKDAY_SUNDAY
- `Day`: Value between Min_Data=0x01 and Max_Data=0x31
- `Month`: This parameter can be one of the following values: LL_RTC_MONTH_JANUARY LL_RTC_MONTH_FEBRUARY LL_RTC_MONTH_MARCH LL_RTC_MONTH_APRIL LL_RTC_MONTH_MAY LL_RTC_MONTH_JUNE LL_RTC_MONTH_JULY LL_RTC_MONTH_AUGUST LL_RTC_MONTH_SEPTEMBER LL_RTC_MONTH_OCTOBER LL_RTC_MONTH_NOVEMBER LL_RTC_MONTH_DECEMBER
- `Year`: Value between Min_Data=0x00 and Max_Data=0x99

## Returns
None

## Registers it touches
- `RTC_DR` `YU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
