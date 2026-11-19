---
tags: [reference, function, hal, module-comp]
status: stub
gen: 98eb631d2d5a
---
# HAL_COMP_Init

**Initialize the COMP according to the specified parameters in the COMP_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_COMP_Init(COMP_HandleTypeDef *hcomp);
```

## Parameters
- `hcomp`: COMP handle

## Returns
HAL status

## Notes from ST
- If the selected comparator is locked, initialization can't be performed. To unlock the configuration, perform a system reset.

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
