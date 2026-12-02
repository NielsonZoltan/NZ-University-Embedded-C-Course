---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 0506f35b7e3c
---
# LL_LPTIM_GetAutoReload

**Get actual auto reload value**

```c
uint32_t LL_LPTIM_GetAutoReload(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
AutoReload Value between Min_Data=0x0001 and Max_Data=0xFFFF

## Registers it touches
- [[LPTIM1_ARR.ARR]] (`ARR` `ARR`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
