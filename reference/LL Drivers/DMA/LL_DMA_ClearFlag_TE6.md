---
tags: [reference, function, ll, module-dma]
status: stub
gen: 1a14ec81b3e4
---
# LL_DMA_ClearFlag_TE6

**Clear Channel 6 transfer error flag.**

```c
void LL_DMA_ClearFlag_TE6(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CTEIF6]] (`IFCR` `CTEIF6`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
