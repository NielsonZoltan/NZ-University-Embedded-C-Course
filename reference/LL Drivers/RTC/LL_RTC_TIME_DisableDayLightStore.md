---
tags: [reference, function, ll, module-rtc]
status: stub
gen: a7204ca50fbf
---
# LL_RTC_TIME_DisableDayLightStore

**Disable memorization whether the daylight saving time change has been performed.**

```c
void LL_RTC_TIME_DisableDayLightStore(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `BKP`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
