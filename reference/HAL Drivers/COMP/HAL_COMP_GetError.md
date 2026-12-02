---
tags: [reference, function, hal, module-comp]
status: stub
gen: 7655d5c16baf
---
# HAL_COMP_GetError

**Return the COMP error code.**

```c
uint32_t HAL_COMP_GetError(const COMP_HandleTypeDef *hcomp);
```

## Parameters
- `hcomp`: COMP handle

## Returns
COMP error code

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
