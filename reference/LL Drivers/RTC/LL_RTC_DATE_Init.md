---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 17dc0b885584
---
# LL_RTC_DATE_Init

**Set the RTC current date.**

```c
ErrorStatus LL_RTC_DATE_Init(RTC_TypeDef *RTCx, uint32_t RTC_Format, LL_RTC_DateTypeDef *RTC_DateStruct);
```

## Parameters
- `RTCx`: RTC Instance
- `RTC_Format`: This parameter can be one of the following values: LL_RTC_FORMAT_BIN LL_RTC_FORMAT_BCD
- `RTC_DateStruct`: pointer to a RTC_DateTypeDef structure that contains the date configuration information for the RTC.

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC Day register is configured - ERROR: RTC Day register is not configured

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
