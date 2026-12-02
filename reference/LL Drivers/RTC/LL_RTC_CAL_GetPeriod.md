---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 684e1a384fa5
---
# LL_RTC_CAL_GetPeriod

**Get the calibration cycle period**

```c
uint32_t LL_RTC_CAL_GetPeriod(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `RTC_CALR` `CALW16`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
