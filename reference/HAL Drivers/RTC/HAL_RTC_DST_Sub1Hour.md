---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 59a15188f6f8
---
# HAL_RTC_DST_Sub1Hour

**Daylight Saving Time, Subtract one hour from the calendar in one single operation without going through the initialization procedure.**

```c
void HAL_RTC_DST_Sub1Hour(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
None

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
