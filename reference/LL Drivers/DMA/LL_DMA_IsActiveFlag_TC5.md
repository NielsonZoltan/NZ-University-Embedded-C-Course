---
tags: [reference, function, ll, module-dma]
status: stub
gen: ed9e78e3558f
---
# LL_DMA_IsActiveFlag_TC5

**Get Channel 5 transfer complete flag.**

```c
uint32_t LL_DMA_IsActiveFlag_TC5(const DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[DMA1_ISR.TCIF5]] (`ISR` `TCIF5`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
