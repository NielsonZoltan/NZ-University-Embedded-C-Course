---
tags: [reference, function, ll, module-dma]
status: stub
gen: 4ca99cb71498
---
# LL_DMA_ClearFlag_HT7

**Clear Channel 7 half transfer flag.**

```c
void LL_DMA_ClearFlag_HT7(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CHTIF7]] (`IFCR` `CHTIF7`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
