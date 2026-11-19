---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 058edc2f14d0
---
# HAL_PCD_GetState

**Return the PCD handle state.**

```c
PCD_StateTypeDef HAL_PCD_GetState(PCD_HandleTypeDef const *hpcd);
```

## Parameters
- `hpcd`: PCD handle

## Returns
HAL state

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
