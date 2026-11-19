---
tags: [reference, function, ll, module-dma]
status: stub
gen: 669be44be091
---
# LL_DMA_GetDataLength

**Get Number of data to transfer.**

```c
uint32_t LL_DMA_GetDataLength(const DMA_TypeDef *DMAx, uint32_t Channel);
```

## Parameters
- `DMAx`: DMAx Instance
- `Channel`: This parameter can be one of the following values: LL_DMA_CHANNEL_1 LL_DMA_CHANNEL_2 LL_DMA_CHANNEL_3 LL_DMA_CHANNEL_4 LL_DMA_CHANNEL_5 LL_DMA_CHANNEL_6 LL_DMA_CHANNEL_7

## Returns
Between Min_Data = 0 and Max_Data = 0xFFFFFFFF

## Notes from ST
- Once the channel is enabled, the return value indicate the remaining bytes to be transmitted.

## Registers it touches
- `CNDTR` `NDT`

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
