---
tags: [reference, function, ll, module-dma]
status: stub
gen: 2243aa02d3a8
---
# LL_DMA_ClearFlag_TE3

**Clear Channel 3 transfer error flag.**

```c
void LL_DMA_ClearFlag_TE3(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CTEIF3]] (`IFCR` `CTEIF3`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
