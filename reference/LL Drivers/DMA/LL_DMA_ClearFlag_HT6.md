---
tags: [reference, function, ll, module-dma]
status: stub
gen: 132c8e446e89
---
# LL_DMA_ClearFlag_HT6

**Clear Channel 6 half transfer flag.**

```c
void LL_DMA_ClearFlag_HT6(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CHTIF6]] (`IFCR` `CHTIF6`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
