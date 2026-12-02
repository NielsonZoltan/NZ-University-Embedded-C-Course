---
tags: [reference, function, hal, module-rtc]
status: stub
gen: fbea6be14304
---
# HAL_RTCEx_SetInternalTimeStamp

**Set Internal TimeStamp.**

```c
HAL_StatusTypeDef HAL_RTCEx_SetInternalTimeStamp(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
HAL status

## Notes from ST
- This API must be called before enabling the internal TimeStamp feature.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
