---
tags: [reference, function, ll, module-lptim]
status: stub
gen: bc84740acb6e
---
# LL_LPTIM_GetUpdateMode

**Get the LPTIM registers update mode**

```c
uint32_t LL_LPTIM_GetUpdateMode(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPTIM1_CFGR.PRELOAD]] (`CFGR` `PRELOAD`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
