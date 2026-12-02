---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 22fa2c11b74d
---
# HAL_RTC_GetState

**Return the RTC handle state.**

```c
HAL_RTCStateTypeDef HAL_RTC_GetState(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
HAL state

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
