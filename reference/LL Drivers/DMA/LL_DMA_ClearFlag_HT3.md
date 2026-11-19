---
tags: [reference, function, ll, module-dma]
status: stub
gen: d8d339e3d05a
---
# LL_DMA_ClearFlag_HT3

**Clear Channel 3 half transfer flag.**

```c
void LL_DMA_ClearFlag_HT3(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CHTIF3]] (`IFCR` `CHTIF3`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
