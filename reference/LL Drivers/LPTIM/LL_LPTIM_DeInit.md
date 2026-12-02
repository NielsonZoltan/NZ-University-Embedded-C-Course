---
tags: [reference, function, ll, module-lptim]
status: stub
gen: a857eab8be22
---
# LL_LPTIM_DeInit

**Set LPTIMx registers to their reset values.**

```c
ErrorStatus LL_LPTIM_DeInit(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: LP Timer instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: LPTIMx registers are de-initialized - ERROR: invalid LPTIMx instance

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.c`
