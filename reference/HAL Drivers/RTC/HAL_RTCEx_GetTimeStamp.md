---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 75b0bc408910
---
# HAL_RTCEx_GetTimeStamp

**Get the RTC TimeStamp value.**

```c
HAL_StatusTypeDef HAL_RTCEx_GetTimeStamp(RTC_HandleTypeDef *hrtc, RTC_TimeTypeDef *sTimeStamp, RTC_DateTypeDef *sTimeStampDate, uint32_t Format);
```

## Parameters
- `hrtc`: RTC handle
- `sTimeStamp`: Pointer to Time structure if BinMode = RTC_BINARY_ONLY, sTimeStamp->SubSeconds only is used
- `sTimeStampDate`: Pointer to Date structure if BinMode = RTC_BINARY_ONLY, this parameter is not used.
- `Format`: specifies the format of the entered parameters. if BinMode = RTC_BINARY_ONLY, this parameter is not used else this parameter can be one of the following values RTC_FORMAT_BIN: Binary data format RTC_FORMAT_BCD: BCD data format

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
