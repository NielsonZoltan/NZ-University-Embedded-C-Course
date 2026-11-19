---
tags: [reference, function, ll, module-dma]
status: stub
gen: bf5626fcbfc9
---
# LL_DMA_ClearFlag_GI5

**Clear Channel 5 global interrupt flag.**

```c
void LL_DMA_ClearFlag_GI5(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Notes from ST
- Do not Clear Channel 5 global interrupt flag when the channel in ON. Instead clear specific flags transfer complete, half transfer & transfer error flag with LL_DMA_ClearFlag_TC5, LL_DMA_ClearFlag_HT5, LL_DMA_ClearFlag_TE5. bug id 2.4.1 in Product Errata Sheet.

## Registers it touches
- [[DMA1_IFCR.CGIF5]] (`IFCR` `CGIF5`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
