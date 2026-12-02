---
tags: [reference, function, ll, module-lptim]
status: stub
gen: a61b47355ba5
---
# LL_LPTIM_DisableTimeout

**Disable the timeout function**

```c
void LL_LPTIM_DisableTimeout(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- A trigger event arriving when the timer is already started will be ignored.

## Registers it touches
- [[LPTIM1_CFGR.TIMOUT]] (`CFGR` `TIMOUT`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
