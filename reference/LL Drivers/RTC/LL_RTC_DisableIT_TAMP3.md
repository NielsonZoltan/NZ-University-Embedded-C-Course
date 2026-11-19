---
tags: [reference, function, ll, module-rtc]
status: stub
gen: ac47d1f02968
---
# LL_RTC_DisableIT_TAMP3

**Disable tamper 3 interrupt.**

```c
void LL_RTC_DisableIT_TAMP3(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_IER` `TAMP3IE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
