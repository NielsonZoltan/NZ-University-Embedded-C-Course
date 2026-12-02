---
tags: [reference, function, ll, module-dma]
status: stub
gen: b604a11c334b
---
# LL_DMA_ClearFlag_TC7

**Clear Channel 7 transfer complete flag.**

```c
void LL_DMA_ClearFlag_TC7(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CTCIF7]] (`IFCR` `CTCIF7`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
