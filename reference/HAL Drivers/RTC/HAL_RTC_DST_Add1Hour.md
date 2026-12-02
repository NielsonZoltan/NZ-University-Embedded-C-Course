---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 2b33880f255e
---
# HAL_RTC_DST_Add1Hour

**Daylight Saving Time, Add one hour to the calendar in one single operation without going through the initialization procedure.**

```c
void HAL_RTC_DST_Add1Hour(RTC_HandleTypeDef *hrtc);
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
