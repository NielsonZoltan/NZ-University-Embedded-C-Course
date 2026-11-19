---
tags: [reference, function, ll, module-dma]
status: stub
gen: b9e32a4d2b03
---
# LL_DMA_ConfigAddresses

**Configure the Source and Destination addresses.**

```c
void LL_DMA_ConfigAddresses(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t SrcAddress, uint32_t DstAddress, uint32_t Direction);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `SrcAddress`: Between Min_Data = 0 and Max_Data = 0xFFFFFFFF
- `DstAddress`: Between Min_Data = 0 and Max_Data = 0xFFFFFFFF
- `Direction`: This parameter can be one of the following values: LL_DMA_DIRECTION_PERIPH_TO_MEMORY LL_DMA_DIRECTION_MEMORY_TO_PERIPH LL_DMA_DIRECTION_MEMORY_TO_MEMORY

## Returns
None

## Notes from ST
- This API must not be called when the DMA channel is enabled.
- Each peripheral using DMA provides an API to get directly the register address (LL_PPP_DMA_GetRegAddr).

## Registers it touches
- `CMAR` `MA`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
