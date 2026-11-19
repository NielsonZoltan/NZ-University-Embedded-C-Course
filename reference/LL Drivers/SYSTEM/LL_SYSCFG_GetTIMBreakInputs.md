---
tags: [reference, function, ll, module-system]
status: stub
gen: 755935611d35
---
# LL_SYSCFG_GetTIMBreakInputs

**Get connections to TIM1/8/15/16/17 Break inputs**

```c
uint32_t LL_SYSCFG_GetTIMBreakInputs(void);
```

## Returns
Returned value can be can be a combination of the following values:

## Registers it touches
- `SYSCFG_CFGR2` `ECCL`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
