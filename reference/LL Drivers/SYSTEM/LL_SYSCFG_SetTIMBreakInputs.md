---
tags: [reference, function, ll, module-system]
status: stub
gen: e77f0ac143be
---
# LL_SYSCFG_SetTIMBreakInputs

**Set connections to TIM1/8/15/16/17 Break inputs**

```c
void LL_SYSCFG_SetTIMBreakInputs(uint32_t Break);
```

## Parameters
- `Break`: This parameter can be a combination of the following values: LL_SYSCFG_TIMBREAK_ECC LL_SYSCFG_TIMBREAK_PVD LL_SYSCFG_TIMBREAK_SRAM2_PARITY LL_SYSCFG_TIMBREAK_LOCKUP

## Returns
None

## Registers it touches
- `SYSCFG_CFGR2` `ECCL`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
