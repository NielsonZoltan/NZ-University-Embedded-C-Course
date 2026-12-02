---
tags: [reference, function, hal, module-comp]
status: stub
gen: 31d822242f84
---
# HAL_COMP_DeInit

**DeInitialize the COMP peripheral.**

```c
HAL_StatusTypeDef HAL_COMP_DeInit(COMP_HandleTypeDef *hcomp);
```

## Parameters
- `hcomp`: COMP handle

## Returns
HAL status

## Notes from ST
- Deinitialization cannot be performed if the COMP configuration is locked. To unlock the configuration, perform a system reset.

## Related
- [[HAL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_comp.c`
