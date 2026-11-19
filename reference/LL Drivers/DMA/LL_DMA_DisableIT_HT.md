---
tags: [reference, function, ll, module-dma]
status: stub
gen: b289f27885bf
---
# LL_DMA_DisableIT_HT

**Disable Half transfer interrupt.**

```c
void LL_DMA_DisableIT_HT(const DMA_TypeDef *DMAx, uint32_t Channel);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7

## Returns
None

## Registers it touches
- `CCR` `HTIE`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
