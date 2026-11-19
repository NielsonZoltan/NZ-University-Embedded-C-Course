---
tags: [reference, function, hal, module-dma]
status: stub
gen: 5910d64c30ad
---
# HAL_DMA_Init

**Initialize the DMA according to the specified parameters in the DMA_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_DMA_Init(DMA_HandleTypeDef *hdma);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA Channel.

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma.c`
