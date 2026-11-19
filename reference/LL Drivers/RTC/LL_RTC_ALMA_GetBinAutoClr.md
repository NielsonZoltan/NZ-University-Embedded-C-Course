---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 5a4072b52367
---
# LL_RTC_ALMA_GetBinAutoClr

**Get Alarm A Binary mode auto clear**

```c
uint32_t LL_RTC_ALMA_GetBinAutoClr(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
It can be one of the following values:

## Registers it touches
- `RTC_ALRABINR` `SSCLR`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
