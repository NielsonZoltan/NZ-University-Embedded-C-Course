---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 067444340ea1
---
# HAL_RTC_WaitForSynchro

**Wait until the RTC Time and Date registers (RTC_TR and RTC_DR) are synchronized with RTC APB clock.**

```c
HAL_StatusTypeDef HAL_RTC_WaitForSynchro(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
HAL status

## Notes from ST
- The RTC Resynchronization mode is write protected, use the __HAL_RTC_WRITEPROTECTION_DISABLE() before calling this function.
- To read the calendar through the shadow registers after Calendar initialization, calendar update or after wakeup from low power modes the software must first clear the RSF flag. The software must then wait until it is set again before reading the calendar, which means that the calendar registers have been correctly copied into the RTC_TR and RTC_DR shadow registers.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
