---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 94ed91d31e9e
---
# LL_LPTIM_SetCounterMode

**Set the counter mode (selection of the LPTIM counter clock source).**

```c
void LL_LPTIM_SetCounterMode(LPTIM_TypeDef *LPTIMx, uint32_t CounterMode);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `CounterMode`: This parameter can be one of the following values: LL_LPTIM_COUNTER_MODE_INTERNAL LL_LPTIM_COUNTER_MODE_EXTERNAL

## Returns
None

## Notes from ST
- The counter mode can be set only when the LPTIM instance is disabled.

## Registers it touches
- [[LPTIM1_CFGR.COUNTMODE]] (`CFGR` `COUNTMODE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
