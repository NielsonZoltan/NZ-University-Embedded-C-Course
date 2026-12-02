---
tags: [reference, function, ll, module-lptim]
status: stub
gen: a62115bca4c8
---
# LL_LPTIM_EnableIT_ARROK

**Enable autoreload register write completed interrupt (ARROKIE).**

```c
void LL_LPTIM_EnableIT_ARROK(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.ARROKIE]] (`IER` `ARROKIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
