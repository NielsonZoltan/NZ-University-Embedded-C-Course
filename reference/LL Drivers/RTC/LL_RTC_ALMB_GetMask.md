---
tags: [reference, function, ll, module-rtc]
status: stub
gen: cd06bade5a7e
---
# LL_RTC_ALMB_GetMask

**Get the Alarm B masks.**

```c
uint32_t LL_RTC_ALMB_GetMask(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be can be a combination of the following values:

## Registers it touches
- `RTC_ALRMBR` `MSK1`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
