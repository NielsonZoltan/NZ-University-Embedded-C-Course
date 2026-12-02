---
tags: [reference, function, ll, module-lptim]
status: stub
gen: b89276a710c3
---
# LL_LPTIM_ClearFlag_EXTTRIG

**Clear the external trigger valid edge flag(EXTTRIGCF).**

```c
void LL_LPTIM_ClearFlag_EXTTRIG(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_ICR.EXTTRIGCF]] (`ICR` `EXTTRIGCF`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
