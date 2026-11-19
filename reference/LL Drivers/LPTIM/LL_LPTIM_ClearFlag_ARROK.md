---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 050545495e6a
---
# LL_LPTIM_ClearFlag_ARROK

**Clear the autoreload register update interrupt flag (ARROKCF).**

```c
void LL_LPTIM_ClearFlag_ARROK(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_ICR.ARROKCF]] (`ICR` `ARROKCF`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
