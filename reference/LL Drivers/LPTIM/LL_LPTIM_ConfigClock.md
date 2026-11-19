---
tags: [reference, function, ll, module-lptim]
status: stub
gen: d474ebc6c254
---
# LL_LPTIM_ConfigClock

**Configure the active edge or edges used by the counter when the LPTIM is clocked by an external clock source.**

```c
void LL_LPTIM_ConfigClock(LPTIM_TypeDef *LPTIMx, uint32_t ClockFilter, uint32_t ClockPolarity);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `ClockFilter`: This parameter can be one of the following values: LL_LPTIM_CLK_FILTER_NONE LL_LPTIM_CLK_FILTER_2 LL_LPTIM_CLK_FILTER_4 LL_LPTIM_CLK_FILTER_8
- `ClockPolarity`: This parameter can be one of the following values: LL_LPTIM_CLK_POLARITY_RISING LL_LPTIM_CLK_POLARITY_FALLING LL_LPTIM_CLK_POLARITY_RISING_FALLING

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- When both external clock signal edges are considered active ones, the LPTIM must also be clocked by an internal clock source with a frequency equal to at least four times the external clock frequency.
- An internal clock source must be present when a digital filter is required for external clock.

## Registers it touches
- [[LPTIM1_CFGR.CKPOL]] (`CFGR` `CKPOL`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
