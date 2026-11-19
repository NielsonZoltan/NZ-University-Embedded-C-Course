---
tags: [reference, function, ll, module-dma]
status: stub
gen: f1f13f1055bf
---
# LL_DMA_ClearFlag_HT1

**Clear Channel 1 half transfer flag.**

```c
void LL_DMA_ClearFlag_HT1(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CHTIF1]] (`IFCR` `CHTIF1`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
