---
tags: [reference, function, ll, module-lptim]
status: stub
gen: bf5c3ba8e6ad
---
# LL_LPTIM_DisableResetAfterRead

**Disable reset after read.**

```c
void LL_LPTIM_DisableResetAfterRead(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_CR.RSTARE]] (`CR` `RSTARE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
