---
tags: [reference, function, hal, module-rtc]
status: stub
gen: b3d7b7ce78f2
---
# HAL_RTCEx_DeactivateCalibrationOutPut

**Deactivate the Calibration Pinout (RTC_CALIB) Selection (1Hz or 512Hz).**

```c
HAL_StatusTypeDef HAL_RTCEx_DeactivateCalibrationOutPut(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
