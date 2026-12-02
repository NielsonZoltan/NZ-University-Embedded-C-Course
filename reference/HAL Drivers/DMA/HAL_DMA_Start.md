---
tags: [reference, function, hal, module-dma]
status: stub
gen: f4fb541acf8f
---
# HAL_DMA_Start

**Start the DMA Transfer.**

```c
HAL_StatusTypeDef HAL_DMA_Start(DMA_HandleTypeDef *hdma, uint32_t SrcAddress, uint32_t DstAddress, uint32_t DataLength);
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
