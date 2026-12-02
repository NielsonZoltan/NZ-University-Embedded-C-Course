---
tags: [reference, function, hal, module-rtc]
status: stub
gen: ea57db2d9ae7
---
# HAL_RTCEx_DisableBypassShadow

**Disable the Bypass Shadow feature.**

```c
HAL_StatusTypeDef HAL_RTCEx_DisableBypassShadow(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
HAL status

## Notes from ST
- When the Bypass Shadow is enabled the calendar value are taken directly from the Calendar counter.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
