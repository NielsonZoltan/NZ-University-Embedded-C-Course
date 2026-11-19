---
tags: [reference, function, hal, module-comp]
status: stub
gen: 76a569421eeb
---
# HAL_COMP_GetState

**Return the COMP handle state.**

```c
HAL_COMP_StateTypeDef HAL_COMP_GetState(const COMP_HandleTypeDef *hcomp);
```

## Parameters
- `hcomp`: COMP handle

## Returns
HAL state

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
