---
tags: [reference, function, ll, module-lptim]
status: stub
gen: c1a1541b2ecc
---
# LL_LPTIM_ClearFlag_DOWN

**Clear the counter direction change to down interrupt flag (DOWNCF).**

```c
void LL_LPTIM_ClearFlag_DOWN(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_ICR.DOWNCF]] (`ICR` `DOWNCF`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
