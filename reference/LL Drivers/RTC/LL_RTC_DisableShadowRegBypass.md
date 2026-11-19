---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 6535af28e326
---
# LL_RTC_DisableShadowRegBypass

**Disable Bypass the shadow registers**

```c
void LL_RTC_DisableShadowRegBypass(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_CR` `BYPSHAD`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
