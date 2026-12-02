---
tags: [reference, function, ll, module-dma]
status: stub
gen: 8361b82c950d
---
# LL_DMA_SetPeriphSize

**Set Peripheral size.**

```c
void LL_DMA_SetPeriphSize(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t PeriphOrM2MSrcDataSize);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `PeriphOrM2MSrcDataSize`: This parameter can be one of the following values: LL_DMA_PDATAALIGN_BYTE LL_DMA_PDATAALIGN_HALFWORD LL_DMA_PDATAALIGN_WORD

## Returns
None

## Registers it touches
- `CCR` `PSIZE`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
