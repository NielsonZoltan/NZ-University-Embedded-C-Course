---
tags: [reference, function, hal, module-dma]
status: stub
gen: 960cd37532ca
---
# HAL_DMAEx_DisableMuxRequestGenerator

**Disable the DMAMUX request generator block used by the given DMA channel (instance).**

```c
HAL_StatusTypeDef HAL_DMAEx_DisableMuxRequestGenerator(DMA_HandleTypeDef *hdma);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA channel.

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma_ex.c`
