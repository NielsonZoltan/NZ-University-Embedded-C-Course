---
tags: [reference, function, ll, module-rtc]
status: stub
gen: dcf06ac4207a
---
# LL_RTC_ALMA_Init

**Set the RTC Alarm A.**

```c
ErrorStatus LL_RTC_ALMA_Init(RTC_TypeDef *RTCx, uint32_t RTC_Format, LL_RTC_AlarmTypeDef *RTC_AlarmStruct);
```

## Parameters
- `RTCx`: RTC Instance
- `RTC_Format`: This parameter can be one of the following values: LL_RTC_FORMAT_BIN LL_RTC_FORMAT_BCD
- `RTC_AlarmStruct`: pointer to a @ref LL_RTC_AlarmTypeDef structure that contains the alarm configuration parameters.

## Returns
An ErrorStatus enumeration value: - SUCCESS: ALARMA registers are configured - ERROR: ALARMA registers are not configured

## Notes from ST
- The Alarm register can only be written when the corresponding Alarm is disabled (Use @ref LL_RTC_ALMA_Disable function).

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
