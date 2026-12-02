---
tags: [reference, function, ll, module-dma]
status: stub
gen: fbe64f9f05c4
---
# LL_DMA_Init

**Initialize the DMA registers according to the specified parameters in DMA_InitStruct.**

```c
ErrorStatus LL_DMA_Init(DMA_TypeDef *DMAx, uint32_t Channel, LL_DMA_InitTypeDef *DMA_InitStruct);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `DMA_InitStruct`: pointer to a @ref LL_DMA_InitTypeDef structure.

## Returns
An ErrorStatus enumeration value: - SUCCESS: DMA registers are initialized - ERROR: Not applicable

## Notes from ST
- To convert DMAx_Channely Instance to DMAx Instance and Channely, use helper macros :

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.c`
