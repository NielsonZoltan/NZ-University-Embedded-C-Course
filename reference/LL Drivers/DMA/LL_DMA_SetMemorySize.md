---
tags: [reference, function, ll, module-dma]
status: stub
gen: 64507dba67a3
---
# LL_DMA_SetMemorySize

**Set Memory size.**

```c
void LL_DMA_SetMemorySize(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t MemoryOrM2MDstDataSize);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `MemoryOrM2MDstDataSize`: This parameter can be one of the following values: LL_DMA_MDATAALIGN_BYTE LL_DMA_MDATAALIGN_HALFWORD LL_DMA_MDATAALIGN_WORD

## Returns
None

## Registers it touches
- `CCR` `MSIZE`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
