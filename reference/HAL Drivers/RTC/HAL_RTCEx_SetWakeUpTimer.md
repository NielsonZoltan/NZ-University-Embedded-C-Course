---
tags: [reference, function, hal, module-rtc]
status: stub
gen: a335f6dc3abe
---
# HAL_RTCEx_SetWakeUpTimer

**Set wake up timer.**

```c
HAL_StatusTypeDef HAL_RTCEx_SetWakeUpTimer(RTC_HandleTypeDef *hrtc, uint32_t WakeUpCounter, uint32_t WakeUpClock);
```

## Parameters
- `hrtc`: RTC handle
- `WakeUpCounter`: Wake up counter
- `WakeUpClock`: Wake up clock

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
