---
tags: [reference, function, ll, module-lptim]
status: stub
gen: ca9c91046194
---
# LL_LPTIM_SetUpdateMode

**Set the LPTIM registers update mode (enable/disable register preload)**

```c
void LL_LPTIM_SetUpdateMode(LPTIM_TypeDef *LPTIMx, uint32_t UpdateMode);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `UpdateMode`: This parameter can be one of the following values: LL_LPTIM_UPDATE_MODE_IMMEDIATE LL_LPTIM_UPDATE_MODE_ENDOFPERIOD

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.

## Registers it touches
- [[LPTIM1_CFGR.PRELOAD]] (`CFGR` `PRELOAD`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
