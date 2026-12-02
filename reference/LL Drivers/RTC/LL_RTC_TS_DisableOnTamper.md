---
tags: [reference, function, ll, module-rtc]
status: stub
gen: e34c17061bda
---
# LL_RTC_TS_DisableOnTamper

**Disable timestamp on tamper detection event**

```c
void LL_RTC_TS_DisableOnTamper(RTC_TypeDef *RTCx);
```

## Parameters
- `RTCx`: RTC Instance

## Returns
None

## Registers it touches
- `RTC_CR` `TAMPTS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
