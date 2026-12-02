---
tags: [reference, function, hal, module-dma]
status: stub
gen: e123f5b566dd
---
# HAL_DMAEx_ConfigMuxSync

**Configure the DMAMUX synchronization parameters for a given DMA channel (instance).**

```c
HAL_StatusTypeDef HAL_DMAEx_ConfigMuxSync(DMA_HandleTypeDef *hdma, HAL_DMA_MuxSyncConfigTypeDef *pSyncConfig);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA channel.
- `pSyncConfig`: Pointer to HAL_DMA_MuxSyncConfigTypeDef contains the DMAMUX synchronization parameters

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma_ex.c`
