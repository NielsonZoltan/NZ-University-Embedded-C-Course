---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 4f909a1db8cb
---
# HAL_RTCEx_SetLowPowerCalib

**Select the low power Calibration mode.**

```c
HAL_StatusTypeDef HAL_RTCEx_SetLowPowerCalib(RTC_HandleTypeDef *hrtc, uint32_t LowPowerCalib);
```

## Parameters
- `hrtc`: RTC handle
- `LowPowerCalib`: Low power Calibration mode. This parameter can be can be one of the following values : RTC_LPCAL_SET: Low power mode. RTC_LPCAL_RESET: High consumption mode.

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
