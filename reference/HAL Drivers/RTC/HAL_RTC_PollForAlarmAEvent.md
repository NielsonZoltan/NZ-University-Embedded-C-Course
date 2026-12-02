---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 62bbb3e2974e
---
# HAL_RTC_PollForAlarmAEvent

**Handle AlarmA Polling request.**

```c
HAL_StatusTypeDef HAL_RTC_PollForAlarmAEvent(RTC_HandleTypeDef *hrtc, uint32_t Timeout);
```

## Parameters
- `hrtc`: RTC handle
- `Timeout`: Timeout duration

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
