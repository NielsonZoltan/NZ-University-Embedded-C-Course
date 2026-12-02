---
tags: [reference, function, hal, module-comp]
status: stub
gen: 0a58e38e9d04
---
# HAL_COMP_Lock

**Lock the selected comparator configuration.**

```c
HAL_StatusTypeDef HAL_COMP_Lock(COMP_HandleTypeDef *hcomp);
```

## Parameters
- `hcomp`: COMP handle

## Returns
HAL status

## Notes from ST
- A system reset is required to unlock the comparator configuration.
- Locking the comparator from reset state is possible if __HAL_RCC_SYSCFG_CLK_ENABLE() is being called before.

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
