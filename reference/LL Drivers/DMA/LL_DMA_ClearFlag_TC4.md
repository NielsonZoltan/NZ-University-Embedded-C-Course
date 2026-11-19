---
tags: [reference, function, ll, module-dma]
status: stub
gen: 777d7f1bb422
---
# LL_DMA_ClearFlag_TC4

**Clear Channel 4 transfer complete flag.**

```c
void LL_DMA_ClearFlag_TC4(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CTCIF4]] (`IFCR` `CTCIF4`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
