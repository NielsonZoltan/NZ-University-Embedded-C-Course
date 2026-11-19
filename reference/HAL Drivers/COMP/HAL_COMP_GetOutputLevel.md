---
tags: [reference, function, hal, module-comp]
status: stub
gen: 7ede77a98cbf
---
# HAL_COMP_GetOutputLevel

**Return the output level (high or low) of the selected comparator. The output level depends on the selected polarity. If the polarity is not inverted: - Comparator output is low when the input plus is at a lower voltage than the input minus - Comparator output is high when the input plus is at a higher voltage than the input minus If the polarity is inverted: - Comparator output is high when the input plus is at a lower voltage than the input minus - Comparator output is low when the input plus is at a higher voltage than the input minus**

```c
uint32_t HAL_COMP_GetOutputLevel(const COMP_HandleTypeDef *hcomp);
```

## Parameters
- `hcomp`: COMP handle

## Returns
Returns the selected comparator output level:

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
