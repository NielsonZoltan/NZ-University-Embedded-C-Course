---
tags: [reference, function, ll, module-dma]
status: stub
gen: 7017f53cb029
---
# LL_DMA_SetM2MSrcAddress

**Set the Memory to Memory Source address.**

```c
void LL_DMA_SetM2MSrcAddress(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t MemoryAddress);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `MemoryAddress`: Between Min_Data = 0 and Max_Data = 0xFFFFFFFF

## Returns
None

## Notes from ST
- Interface used for direction LL_DMA_DIRECTION_MEMORY_TO_MEMORY only.
- This API must not be called when the DMA channel is enabled.

## Registers it touches
- `CPAR` `PA`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
