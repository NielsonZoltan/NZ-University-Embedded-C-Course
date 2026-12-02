---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 9be8b662aa9f
---
# LL_RTC_EnableIT_SSRU

**Enable SSR Underflow interrupt**

```c
void LL_RTC_EnableIT_SSRU(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `SSRUIE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
