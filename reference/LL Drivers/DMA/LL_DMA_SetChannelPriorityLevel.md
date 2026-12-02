---
tags: [reference, function, ll, module-dma]
status: stub
gen: 169c8bef9b29
---
# LL_DMA_SetChannelPriorityLevel

**Set Channel priority level.**

```c
void LL_DMA_SetChannelPriorityLevel(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t Priority);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `Priority`: This parameter can be one of the following values: LL_DMA_PRIORITY_LOW LL_DMA_PRIORITY_MEDIUM LL_DMA_PRIORITY_HIGH LL_DMA_PRIORITY_VERYHIGH

## Returns
None

## Registers it touches
- `CCR` `PL`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
