---
tags: [reference, function, ll, module-rtc]
status: stub
gen: c417fc132a3f
---
# LL_RTC_ExitInitMode

**Exit the RTC Initialization mode.**

```c
ErrorStatus LL_RTC_ExitInitMode(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: RTC exited from in Init mode - ERROR: Not applicable

## Notes from ST
- When the initialization sequence is complete, the calendar restarts counting after 4 RTCCLK cycles.
- The RTC Initialization mode is write protected, use the

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.c`
