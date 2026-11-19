---
tags: [reference, function, ll, module-spi]
status: stub
gen: e2bb86781819
---
# LL_SPI_SetDMAParity_RX

**Set parity of Last DMA reception**

```c
void LL_SPI_SetDMAParity_RX(SPI_TypeDef *SPIx, uint32_t Parity);
```

## Parameters
- `SPIx`: SPI Instance
- `Parity`: This parameter can be one of the following values: LL_SPI_DMA_PARITY_ODD LL_SPI_DMA_PARITY_EVEN

## Returns
None

## Registers it touches
- [[SPI1_CR2]] (`CR2` `LDMARX`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
