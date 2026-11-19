---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 8cc7d64b1bef
---
# LL_LPTIM_ClearFlag_UP

**Clear the counter direction change to up interrupt flag (UPCF).**

```c
void LL_LPTIM_ClearFlag_UP(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_ICR.UPCF]] (`ICR` `UPCF`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
