---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 261c07601695
---
# HAL_RTC_DST_SetStoreOperation

**Daylight Saving Time, Set the store operation bit.**

```c
void HAL_RTC_DST_SetStoreOperation(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
None

## Notes from ST
- It can be used by the software in order to memorize the DST status.

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
