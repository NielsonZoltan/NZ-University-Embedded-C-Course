---
tags: [reference, function, ll, module-dma]
status: stub
gen: b3e84c0e847e
---
# LL_DMA_SetDataTransferDirection

**Set Data transfer direction (read from peripheral or from memory).**

```c
void LL_DMA_SetDataTransferDirection(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t Direction);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `Direction`: This parameter can be one of the following values: LL_DMA_DIRECTION_PERIPH_TO_MEMORY LL_DMA_DIRECTION_MEMORY_TO_PERIPH LL_DMA_DIRECTION_MEMORY_TO_MEMORY

## Returns
None

## Registers it touches
- `CCR` `MEM2MEM`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
