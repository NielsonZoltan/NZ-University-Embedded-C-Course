---
tags: [reference, function, ll, module-dma]
status: stub
gen: 2c38f052cd74
---
# LL_DMA_GetM2MSrcAddress

**Get the Memory to Memory Source address.**

```c
uint32_t LL_DMA_GetM2MSrcAddress(const DMA_TypeDef *DMAx, uint32_t Channel);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7

## Returns
Between Min_Data = 0 and Max_Data = 0xFFFFFFFF

## Notes from ST
- Interface used for direction LL_DMA_DIRECTION_MEMORY_TO_MEMORY only.

## Registers it touches
- `CPAR` `PA`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
