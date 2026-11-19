---
tags: [reference, function, ll, module-dma]
status: stub
gen: 63f359f04929
---
# LL_DMA_DeInit

**De-initialize the DMA registers to their default reset values.**

```c
ErrorStatus LL_DMA_DeInit(DMA_TypeDef *DMAx, uint32_t Channel);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7 LL_DMA_CHANNEL_ALL

## Returns
An ErrorStatus enumeration value: - SUCCESS: DMA registers are de-initialized - ERROR: DMA registers are not de-initialized

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.c`
