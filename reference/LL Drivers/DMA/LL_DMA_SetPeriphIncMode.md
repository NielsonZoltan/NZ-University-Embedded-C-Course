---
tags: [reference, function, ll, module-dma]
status: stub
gen: 36151ccf5a83
---
# LL_DMA_SetPeriphIncMode

**Set Peripheral increment mode.**

```c
void LL_DMA_SetPeriphIncMode(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t PeriphOrM2MSrcIncMode);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `PeriphOrM2MSrcIncMode`: This parameter can be one of the following values: LL_DMA_PERIPH_INCREMENT LL_DMA_PERIPH_NOINCREMENT

## Returns
None

## Registers it touches
- `CCR` `PINC`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
