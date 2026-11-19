---
tags: [reference, function, hal, module-cortex]
status: stub
gen: 17ee1c7eb64a
---
# HAL_MPU_ConfigRegion

**Initialize and configure the Region and the memory to be protected.**

```c
void HAL_MPU_ConfigRegion(MPU_Region_InitTypeDef *MPU_Init);
```

## Parameters
- `MPU_Init`: : Pointer to a MPU_Region_InitTypeDef structure that contains the initialization and configuration information.

## Returns
None

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
