---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ed5f2b338d72
---
# LL_RTC_DisableInitMode

**Disable initialization mode (Free running mode)**

```c
void LL_RTC_DisableInitMode(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_ICSR` `INIT`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
