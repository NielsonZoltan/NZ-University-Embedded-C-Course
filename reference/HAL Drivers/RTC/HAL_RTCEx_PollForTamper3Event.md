---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 42880e913f68
---
# HAL_RTCEx_PollForTamper3Event

**Handle Tamper 3 Polling.**

```c
HAL_StatusTypeDef HAL_RTCEx_PollForTamper3Event(RTC_HandleTypeDef *hrtc, uint32_t Timeout);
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
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
