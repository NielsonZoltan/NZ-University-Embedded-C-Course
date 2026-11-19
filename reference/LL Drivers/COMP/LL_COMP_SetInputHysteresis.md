---
tags: [reference, function, ll, module-comp]
status: stub
gen: 87481055eecd
---
# LL_COMP_SetInputHysteresis

**Set comparator instance hysteresis mode of the input minus (inverting input).**

```c
void LL_COMP_SetInputHysteresis(COMP_TypeDef *COMPx, uint32_t InputHysteresis);
```

## Parameters
- `COMPx`: Comparator instance
- `InputHysteresis`: This parameter can be one of the following values: LL_COMP_HYSTERESIS_NONE LL_COMP_HYSTERESIS_LOW LL_COMP_HYSTERESIS_MEDIUM LL_COMP_HYSTERESIS_HIGH

## Returns
None

## Registers it touches
- `CSR` `HYST`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
