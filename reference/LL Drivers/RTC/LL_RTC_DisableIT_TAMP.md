---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d01930deb91a
---
# LL_RTC_DisableIT_TAMP

**Disable all Tamper Interrupt**

```c
void LL_RTC_DisableIT_TAMP(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `TAMPCR` `TAMPIE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
