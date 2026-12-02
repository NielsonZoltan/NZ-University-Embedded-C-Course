---
tags: [reference, function, ll, module-comp]
status: stub
gen: 2a749e0b6b79
---
# LL_COMP_SetPowerMode

**Set comparator instance operating mode to adjust power and speed.**

```c
void LL_COMP_SetPowerMode(COMP_TypeDef *COMPx, uint32_t PowerMode);
```

## Parameters
- `COMPx`: Comparator instance
- `PowerMode`: This parameter can be one of the following values: LL_COMP_POWERMODE_HIGHSPEED LL_COMP_POWERMODE_MEDIUMSPEED LL_COMP_POWERMODE_ULTRALOWPOWER

## Returns
None

## Registers it touches
- `CSR` `PWRMODE`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
