---
tags: [reference, function, hal, module-dma]
status: stub
gen: 997f03034633
---
# HAL_DMA_PollForTransfer

**Polling for transfer complete.**

```c
HAL_StatusTypeDef HAL_DMA_PollForTransfer(DMA_HandleTypeDef *hdma, HAL_DMA_LevelCompleteTypeDef CompleteLevel, uint32_t Timeout);
```

## Parameters
- `hdma`: Pointer to a DMA_HandleTypeDef structure that contains the configuration information for the specified DMA Channel.
- `CompleteLevel`: Specifies the DMA level complete.
- `Timeout`: Timeout duration.

## Returns
HAL status

## Related
- [[HAL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_dma.c`
