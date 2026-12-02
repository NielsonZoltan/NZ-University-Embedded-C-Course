---
tags: [reference, function, ll, module-lptim]
status: stub
gen: e612aff9dc66
---
# LL_LPTIM_SetClockSource

**Set the source of the clock used by the LPTIM instance.**

```c
void LL_LPTIM_SetClockSource(LPTIM_TypeDef *LPTIMx, uint32_t ClockSource);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `ClockSource`: This parameter can be one of the following values: LL_LPTIM_CLK_SOURCE_INTERNAL LL_LPTIM_CLK_SOURCE_EXTERNAL

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.

## Registers it touches
- [[LPTIM1_CFGR.CKSEL]] (`CFGR` `CKSEL`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
