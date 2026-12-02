---
tags: [reference, function, ll, module-dma]
status: stub
gen: d64e8b373276
---
# LL_DMA_SetMode

**Set DMA mode circular or normal.**

```c
void LL_DMA_SetMode(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t Mode);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `Mode`: This parameter can be one of the following values: LL_DMA_MODE_NORMAL LL_DMA_MODE_CIRCULAR

## Returns
None

## Notes from ST
- The circular buffer mode cannot be used if the memory-to-memory data transfer is configured on the selected Channel.

## Registers it touches
- `CCR` `CIRC`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
