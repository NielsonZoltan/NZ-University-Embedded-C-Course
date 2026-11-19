---
tags: [reference, index, hal, module-dma]
status: stub
gen: 348bfcffc480
---
# HAL DMA Driver

ST's high-level **HAL** driver for DMA. Source files: `stm32l4xx_hal_dma*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_DMAEx_ConfigMuxRequestGenerator]] | Configure the DMAMUX request generator block used by the given DMA channel (instance). |
| [[HAL_DMAEx_ConfigMuxSync]] | Configure the DMAMUX synchronization parameters for a given DMA channel (instance). |
| [[HAL_DMAEx_DisableMuxRequestGenerator]] | Disable the DMAMUX request generator block used by the given DMA channel (instance). |
| [[HAL_DMAEx_EnableMuxRequestGenerator]] | Enable the DMAMUX request generator block used by the given DMA channel (instance). |
| [[HAL_DMAEx_MUX_IRQHandler]] | Handles DMAMUX interrupt request. |
| [[HAL_DMA_Abort]] | Abort the DMA Transfer. |
| [[HAL_DMA_Abort_IT]] | Aborts the DMA Transfer in Interrupt mode. |
| [[HAL_DMA_DeInit]] | DeInitialize the DMA peripheral. |
| [[HAL_DMA_GetError]] | Return the DMA error code. |
| [[HAL_DMA_GetState]] | Return the DMA handle state. |
| [[HAL_DMA_IRQHandler]] | Handle DMA interrupt request. |
| [[HAL_DMA_Init]] | Initialize the DMA according to the specified parameters in the DMA_InitTypeDef and initialize the associated handle. |
| [[HAL_DMA_PollForTransfer]] | Polling for transfer complete. |
| [[HAL_DMA_RegisterCallback]] | Register callbacks |
| [[HAL_DMA_Start]] | Start the DMA Transfer. |
| [[HAL_DMA_Start_IT]] | Start the DMA Transfer with interrupt enabled. |
| [[HAL_DMA_UnRegisterCallback]] | UnRegister callbacks |

## Related
- [[DMA]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
