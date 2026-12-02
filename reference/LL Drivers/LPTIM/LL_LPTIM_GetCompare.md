---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 0350be958286
---
# LL_LPTIM_GetCompare

**Get actual compare value**

```c
uint32_t LL_LPTIM_GetCompare(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
CompareValue Value between Min_Data=0x00 and Max_Data=0xFFFF

## Registers it touches
- [[LPTIM1_CMP.CMP]] (`CMP` `CMP`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
