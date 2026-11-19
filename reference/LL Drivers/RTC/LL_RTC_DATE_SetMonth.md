---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5fc0ed979535
---
# LL_RTC_DATE_SetMonth

**Set Month in BCD format**

```c
void LL_RTC_DATE_SetMonth(RTC_TypeDef *RTCx, uint32_t Month);
```

## Parameters
- `RTCx`: RTC Instance
- `Month`: This parameter can be one of the following values: LL_RTC_MONTH_JANUARY LL_RTC_MONTH_FEBRUARY LL_RTC_MONTH_MARCH LL_RTC_MONTH_APRIL LL_RTC_MONTH_MAY LL_RTC_MONTH_JUNE LL_RTC_MONTH_JULY LL_RTC_MONTH_AUGUST LL_RTC_MONTH_SEPTEMBER LL_RTC_MONTH_OCTOBER LL_RTC_MONTH_NOVEMBER LL_RTC_MONTH_DECEMBER

## Returns
None

## Notes from ST
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Month from binary to BCD format

## Registers it touches
- `RTC_DR` `MU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
