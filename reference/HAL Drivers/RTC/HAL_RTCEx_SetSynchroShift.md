---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 784b714b952b
---
# HAL_RTCEx_SetSynchroShift

**Configure the Synchronization Shift Control Settings.**

```c
HAL_StatusTypeDef HAL_RTCEx_SetSynchroShift(RTC_HandleTypeDef *hrtc, uint32_t ShiftAdd1S, uint32_t ShiftSubFS);
```

## Parameters
- `hrtc`: RTC handle
- `ShiftAdd1S`: Select to add or not 1 second to the time calendar. This parameter can be one of the following values: RTC_SHIFTADD1S_SET: Add one second to the clock calendar. RTC_SHIFTADD1S_RESET: No effect.
- `ShiftSubFS`: Select the number of Second Fractions to substitute. This parameter can be one any value from 0 to 0x7FFF.

## Returns
HAL status

## Notes from ST
- When REFCKON is set, firmware must not write to Shift control register.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
