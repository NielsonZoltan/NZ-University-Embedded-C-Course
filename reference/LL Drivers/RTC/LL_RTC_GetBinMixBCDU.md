---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 2c851dd34a59
---
# LL_RTC_GetBinMixBCDU

**Get Binary Mix mode BCDU**

```c
uint32_t LL_RTC_GetBinMixBCDU(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
This parameter can be one of the following values: None

## Registers it touches
- `RTC_ICSR` `BCDU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
