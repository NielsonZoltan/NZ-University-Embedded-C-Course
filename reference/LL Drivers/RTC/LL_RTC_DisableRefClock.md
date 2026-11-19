---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 06dba5a39104
---
# LL_RTC_DisableRefClock

**Disable RTC_REFIN reference clock detection (50 or 60 Hz)**

```c
void LL_RTC_DisableRefClock(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- It can be written in initialization mode only (@ref LL_RTC_EnableInitMode function)

## Registers it touches
- `RTC_CR` `REFCKON`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
