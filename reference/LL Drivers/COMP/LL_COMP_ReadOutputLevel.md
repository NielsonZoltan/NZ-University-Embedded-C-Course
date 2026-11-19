---
tags: [reference, function, ll, module-comp]
status: stub
gen: 7b1ebcf907b1
---
# LL_COMP_ReadOutputLevel

**Read comparator instance output level.**

```c
uint32_t LL_COMP_ReadOutputLevel(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- The comparator output level depends on the selected polarity (Refer to function @ref LL_COMP_SetOutputPolarity()). If the comparator polarity is not inverted: - Comparator output is low when the input plus is at a lower voltage than the input minus - Comparator output is high when the input plus is at a higher voltage than the input minus If the comparator polarity is inverted: - Comparator output is high when the input plus is at a lower voltage than the input minus - Comparator output is low when the input plus is at a higher voltage than the input minus

## Registers it touches
- `CSR` `VALUE`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
