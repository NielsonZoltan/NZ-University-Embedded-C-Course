---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 6dc859cc005c
---
# LL_LPTIM_GetClockSource

**Get actual LPTIM instance clock source.**

```c
uint32_t LL_LPTIM_GetClockSource(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPTIM1_CFGR.CKSEL]] (`CFGR` `CKSEL`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
