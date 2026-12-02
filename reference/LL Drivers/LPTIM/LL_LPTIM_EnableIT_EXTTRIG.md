---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 0d00ed1fe6c2
---
# LL_LPTIM_EnableIT_EXTTRIG

**Enable external trigger valid edge interrupt (EXTTRIGIE).**

```c
void LL_LPTIM_EnableIT_EXTTRIG(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.EXTTRIGIE]] (`IER` `EXTTRIGIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
