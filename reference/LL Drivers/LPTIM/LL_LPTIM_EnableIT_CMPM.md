---
tags: [reference, function, ll, module-lptim]
status: stub
gen: a2773d609b61
---
# LL_LPTIM_EnableIT_CMPM

**Enable compare match interrupt (CMPMIE).**

```c
void LL_LPTIM_EnableIT_CMPM(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.CMPMIE]] (`IER` `CMPMIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
