---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 1b32932d0eca
---
# LL_RTC_ALMA_GetMask

**Get the Alarm A masks.**

```c
uint32_t LL_RTC_ALMA_GetMask(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be can be a combination of the following values:

## Registers it touches
- `RTC_ALRMAR` `MSK1`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
