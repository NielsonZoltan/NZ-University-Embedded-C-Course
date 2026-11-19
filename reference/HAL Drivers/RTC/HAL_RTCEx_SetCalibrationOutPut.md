---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 4199fb98e6d0
---
# HAL_RTCEx_SetCalibrationOutPut

**Configure the Calibration Pinout (RTC_CALIB) Selection (1Hz or 512Hz).**

```c
HAL_StatusTypeDef HAL_RTCEx_SetCalibrationOutPut(RTC_HandleTypeDef *hrtc, uint32_t CalibOutput);
```

## Parameters
- `hrtc`: RTC handle
- `CalibOutput`: Select the Calibration output Selection . This parameter can be one of the following values: RTC_CALIBOUTPUT_512HZ: A signal has a regular waveform at 512Hz. RTC_CALIBOUTPUT_1HZ: A signal has a regular waveform at 1Hz.

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
