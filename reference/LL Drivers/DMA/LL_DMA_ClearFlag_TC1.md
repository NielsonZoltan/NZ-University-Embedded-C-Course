---
tags: [reference, function, ll, module-dma]
status: stub
gen: 28ec3096e109
---
# LL_DMA_ClearFlag_TC1

**Clear Channel 1 transfer complete flag.**

```c
void LL_DMA_ClearFlag_TC1(DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
None

## Registers it touches
- [[DMA1_IFCR.CTCIF1]] (`IFCR` `CTCIF1`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
