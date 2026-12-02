---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 248326935078
---
# HAL_RTC_DeInit

**DeInitialize the RTC peripheral.**

```c
HAL_StatusTypeDef HAL_RTC_DeInit(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
HAL status

## Notes from ST
- This function does not reset the RTC Backup Data registers.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
