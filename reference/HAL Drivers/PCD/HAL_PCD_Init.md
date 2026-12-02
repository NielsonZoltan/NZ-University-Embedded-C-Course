---
tags: [reference, function, hal, module-pcd]
status: stub
gen: c72d32e8044a
---
# HAL_PCD_Init

**Initializes the PCD according to the specified parameters in the PCD_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_PCD_Init(PCD_HandleTypeDef *hpcd);
```

## Parameters
- `hpcd`: PCD handle

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
