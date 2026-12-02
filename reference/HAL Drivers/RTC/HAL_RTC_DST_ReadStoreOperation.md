---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 1eff9bb09aea
---
# HAL_RTC_DST_ReadStoreOperation

**Daylight Saving Time, Read the store operation bit.**

```c
uint32_t HAL_RTC_DST_ReadStoreOperation(RTC_HandleTypeDef *hrtc);
```

## Parameters
- `hrtc`: RTC handle

## Returns
operation see RTC_StoreOperation_Definitions

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc.c`
