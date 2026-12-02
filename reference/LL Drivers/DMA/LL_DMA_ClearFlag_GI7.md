---
tags: [reference, function, ll, module-dma]
status: stub
gen: f22c0f846267
---
# LL_DMA_ClearFlag_GI7

**Clear Channel 7 global interrupt flag.**

```c
void LL_DMA_ClearFlag_GI7(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Notes from ST
- Do not Clear Channel 7 global interrupt flag when the channel in ON. Instead clear specific flags transfer complete, half transfer & transfer error flag with LL_DMA_ClearFlag_TC7, LL_DMA_ClearFlag_HT7, LL_DMA_ClearFlag_TE7. bug id 2.4.1 in Product Errata Sheet.

## Registers it touches
- [[DMA1_IFCR.CGIF7]] (`IFCR` `CGIF7`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
