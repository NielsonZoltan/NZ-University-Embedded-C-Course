---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 6d1520df66bd
---
# LL_LPTIM_TrigSw

**Start the LPTIM counter**

```c
void LL_LPTIM_TrigSw(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.

## Registers it touches
- [[LPTIM1_CFGR.TRIGEN]] (`CFGR` `TRIGEN`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
