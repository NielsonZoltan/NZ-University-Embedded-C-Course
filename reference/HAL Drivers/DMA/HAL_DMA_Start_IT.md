---
tags: [reference, function, hal, module-dma]
status: stub
gen: 88aef4a15aa1
---
# HAL_DMA_Start_IT

**Start the DMA Transfer with interrupt enabled.**

```c
HAL_StatusTypeDef HAL_DMA_Start_IT(DMA_HandleTypeDef *hdma, uint32_t SrcAddress, uint32_t DstAddress, uint32_t DataLength);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA Channel.
- `SrcAddress`: The source memory Buffer address
- `DstAddress`: The destination memory Buffer address
- `DataLength`: The length of data to be transferred from source to destination

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma.c`
