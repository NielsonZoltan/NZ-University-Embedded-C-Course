---
tags: [reference, function, ll, module-dma]
status: stub
gen: 1633f83eca12
---
# LL_DMA_ClearFlag_HT5

**Clear Channel 5 half transfer flag.**

```c
void LL_DMA_ClearFlag_HT5(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CHTIF5]] (`IFCR` `CHTIF5`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
