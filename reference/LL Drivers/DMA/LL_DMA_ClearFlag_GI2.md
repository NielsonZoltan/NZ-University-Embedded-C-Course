---
tags: [reference, function, ll, module-dma]
status: stub
gen: e75826a376fc
---
# LL_DMA_ClearFlag_GI2

**Clear Channel 2 global interrupt flag.**

```c
void LL_DMA_ClearFlag_GI2(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Notes from ST
- Do not Clear Channel 2 global interrupt flag when the channel in ON. Instead clear specific flags transfer complete, half transfer & transfer error flag with LL_DMA_ClearFlag_TC2, LL_DMA_ClearFlag_HT2, LL_DMA_ClearFlag_TE2. bug id 2.4.1 in Product Errata Sheet.

## Registers it touches
- [[DMA1_IFCR.CGIF2]] (`IFCR` `CGIF2`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
