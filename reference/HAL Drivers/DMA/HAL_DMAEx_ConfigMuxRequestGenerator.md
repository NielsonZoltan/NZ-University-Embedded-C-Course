---
tags: [reference, function, hal, module-dma]
status: stub
gen: 6c91aade9278
---
# HAL_DMAEx_ConfigMuxRequestGenerator

**Configure the DMAMUX request generator block used by the given DMA channel (instance).**

```c
HAL_StatusTypeDef HAL_DMAEx_ConfigMuxRequestGenerator(DMA_HandleTypeDef *hdma, HAL_DMA_MuxRequestGeneratorConfigTypeDef *pRequestGeneratorConfig);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA channel.
- `pRequestGeneratorConfig`: Pointer to HAL_DMA_MuxRequestGeneratorConfigTypeDef contains the request generator parameters.

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma_ex.c`
