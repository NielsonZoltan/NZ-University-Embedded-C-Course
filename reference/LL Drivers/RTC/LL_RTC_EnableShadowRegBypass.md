---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 16fed6b9ad26
---
# LL_RTC_EnableShadowRegBypass

**Enable Bypass the shadow registers**

```c
void LL_RTC_EnableShadowRegBypass(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `BYPSHAD`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
