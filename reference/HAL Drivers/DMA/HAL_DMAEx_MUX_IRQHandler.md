---
tags: [reference, function, hal, module-dma]
status: stub
gen: 3cc8780c08de
---
# HAL_DMAEx_MUX_IRQHandler

**Handles DMAMUX interrupt request.**

```c
void HAL_DMAEx_MUX_IRQHandler(DMA_HandleTypeDef *hdma);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA channel.

## Returns
None

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma_ex.c`
