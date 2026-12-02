---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5ef681704b2e
---
# LL_RTC_TIME_Init

**Set the RTC current time.**

```c
ErrorStatus LL_RTC_TIME_Init(RTC_TypeDef *RTCx, uint32_t RTC_Format, LL_RTC_TimeTypeDef *RTC_TimeStruct);
```

## Parameters
- `RTCx`: RTC Instance
- `RTC_Format`: This parameter can be one of the following values: LL_RTC_FORMAT_BIN LL_RTC_FORMAT_BCD
- `RTC_TimeStruct`: pointer to a RTC_TimeTypeDef structure that contains the time configuration information for the RTC.

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC Time register is configured - ERROR: RTC Time register is not configured

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
