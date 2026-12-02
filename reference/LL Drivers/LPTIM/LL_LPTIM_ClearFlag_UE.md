---
tags: [reference, function, ll, module-lptim]
status: stub
gen: b92dbfa266b2
---
# LL_LPTIM_ClearFlag_UE

**Clear the update event flag (UECF).**

```c
void LL_LPTIM_ClearFlag_UE(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_ICR.UECF]] (`ICR` `UECF`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
