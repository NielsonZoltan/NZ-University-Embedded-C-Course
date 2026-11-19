---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 138dade7b724
---
# HAL_RTCEx_SetTamper_IT

**Set Tamper with interrupt.**

```c
HAL_StatusTypeDef HAL_RTCEx_SetTamper_IT(RTC_HandleTypeDef *hrtc, RTC_TamperTypeDef *sTamper);
```

## Parameters
- `hrtc`: RTC handle
- `sTamper`: Pointer to Tamper Structure.

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
