---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 442c51a169af
---
# LL_RTC_TAMPER_DisablePullUp

**Disable RTC_TAMPx pull-up disable (Disable precharge of RTC_TAMPx pins)**

```c
void LL_RTC_TAMPER_DisablePullUp(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_FLTCR` `TAMPPUDIS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
