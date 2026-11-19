---
tags: [reference, function, ll, module-dma]
status: stub
gen: 405a05b237d5
---
# LL_DMA_SetDataLength

**Set Number of data to transfer.**

```c
void LL_DMA_SetDataLength(const DMA_TypeDef *DMAx, uint32_t Channel, uint32_t NbData);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7
- `NbData`: Between Min_Data = 0 and Max_Data = 0x0000FFFF

## Returns
None

## Notes from ST
- This action has no effect if channel is enabled.

## Registers it touches
- `CNDTR` `NDT`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
