---
tags: [reference, function, ll, module-dma]
status: stub
gen: 59e467f61d7d
---
# LL_DMA_IsActiveFlag_TE6

**Get Channel 6 transfer error flag.**

```c
uint32_t LL_DMA_IsActiveFlag_TE6(const DMA_TypeDef *DMAx);
```

## Parameters
- `DMAx`: DMAx Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[DMA1_ISR.TEIF6]] (`ISR` `TEIF6`)

## Related
- [[LL DMA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_dma.h`
