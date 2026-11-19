---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 259e8b009f8a
---
# HAL_RTC_SetDate

**Set RTC current date.**

```c
HAL_StatusTypeDef HAL_RTC_SetDate(RTC_HandleTypeDef *hrtc, RTC_DateTypeDef *sDate, uint32_t Format);
```

## Parameters
- `hrtc`: RTC handle
- `sDate`: Pointer to date structure
- `Format`: Format of sDate->Year, sDate->Month and sDate->Weekday. This parameter can be one of the following values: RTC_FORMAT_BIN: Binary format RTC_FORMAT_BCD: BCD format

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
