---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 3f9d47c57f5b
---
# LL_LPTIM_DisableIT_DOWN

**Disable direction change to down interrupt (DOWNIE).**

```c
void LL_LPTIM_DisableIT_DOWN(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.DOWNIE]] (`IER` `DOWNIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
