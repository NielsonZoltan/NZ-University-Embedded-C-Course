---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 4c76528319c7
---
# HAL_RTC_GetDate

**Get RTC current date.**

```c
HAL_StatusTypeDef HAL_RTC_GetDate(RTC_HandleTypeDef *hrtc, RTC_DateTypeDef *sDate, uint32_t Format);
```

## Parameters
- `hrtc`: RTC handle
- `sDate`: Pointer to Date structure
- `Format`: Format of sDate->Year, sDate->Month and sDate->Weekday. This parameter can be one of the following values: RTC_FORMAT_BIN: Binary format RTC_FORMAT_BCD: BCD format

## Returns
HAL status

## Notes from ST
- You must call HAL_RTC_GetDate() after HAL_RTC_GetTime() to unlock the values in the higher-order calendar shadow registers to ensure consistency between the time and date values. Reading RTC current time locks the values in calendar shadow registers until Current date is read.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
