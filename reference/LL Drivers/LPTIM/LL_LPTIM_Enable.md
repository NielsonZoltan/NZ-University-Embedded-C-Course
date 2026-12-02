---
tags: [reference, function, ll, module-lptim]
status: stub
gen: cd7f1782176b
---
# LL_LPTIM_Enable

**Enable the LPTIM instance**

```c
void LL_LPTIM_Enable(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- After setting the ENABLE bit, a delay of two counter clock is needed before the LPTIM instance is actually enabled.

## Registers it touches
- [[LPTIM1_CR.ENABLE]] (`CR` `ENABLE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
