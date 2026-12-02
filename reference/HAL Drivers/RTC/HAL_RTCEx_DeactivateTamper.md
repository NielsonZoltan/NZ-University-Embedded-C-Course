---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 2bf93be28829
---
# HAL_RTCEx_DeactivateTamper

**Deactivate Tamper.**

```c
HAL_StatusTypeDef HAL_RTCEx_DeactivateTamper(RTC_HandleTypeDef *hrtc, uint32_t Tamper);
```

## Parameters
- `hrtc`: RTC handle
- `Tamper`: Selected tamper pin. This parameter can be a combination of the following values: RTC_TAMPER_1 RTC_TAMPER_2

## Returns
HAL status

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
