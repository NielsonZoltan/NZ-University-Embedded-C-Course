---
tags: [reference, function, ll, module-dma]
status: stub
gen: abf8dca5f89e
---
# LL_DMA_ClearFlag_GI1

**Clear Channel 1 global interrupt flag.**

```c
void LL_DMA_ClearFlag_GI1(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Notes from ST
- Do not Clear Channel 1 global interrupt flag when the channel in ON. Instead clear specific flags transfer complete, half transfer & transfer error flag with LL_DMA_ClearFlag_TC1, LL_DMA_ClearFlag_HT1, LL_DMA_ClearFlag_TE1. bug id 2.4.1 in Product Errata Sheet.

## Registers it touches
- [[DMA1_IFCR.CGIF1]] (`IFCR` `CGIF1`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
