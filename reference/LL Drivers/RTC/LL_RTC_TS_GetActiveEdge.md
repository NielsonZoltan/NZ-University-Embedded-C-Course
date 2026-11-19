---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 863ed761927b
---
# LL_RTC_TS_GetActiveEdge

**Get Time-stamp event active edge**

```c
uint32_t LL_RTC_TS_GetActiveEdge(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `ITSEDGE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
