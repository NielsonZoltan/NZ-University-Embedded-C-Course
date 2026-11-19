---
tags: [reference, function, ll, module-lptim]
status: stub
gen: f4660c7eabeb
---
# LL_LPTIM_Disable

**Disable the LPTIM instance**

```c
void LL_LPTIM_Disable(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- The following sequence is required to solve LPTIM disable HW limitation. Please check Errata Sheet ES0335 for more details under "MCU may remain stuck in LPTIM interrupt when entering Stop mode" section.

## Registers it touches
- [[LPTIM1_CR.ENABLE]] (`CR` `ENABLE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.c`
