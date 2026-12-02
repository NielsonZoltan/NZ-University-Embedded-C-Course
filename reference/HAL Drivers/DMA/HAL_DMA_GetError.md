---
tags: [reference, function, hal, module-dma]
status: stub
gen: cb43709ad3fe
---
# HAL_DMA_GetError

**Return the DMA error code.**

```c
uint32_t HAL_DMA_GetError(DMA_HandleTypeDef *hdma);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA Channel.

## Returns
DMA Error Code

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma.c`
