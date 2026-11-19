---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 0e5f3a3773a9
---
# LL_LPTIM_DisableIT_UP

**Disable direction change to up interrupt (UPIE).**

```c
void LL_LPTIM_DisableIT_UP(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.UPIE]] (`IER` `UPIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
