---
tags: [reference, function, ll, module-spi]
status: stub
gen: 1800d3feea4b
---
# LL_SPI_DMA_GetRegAddr

**Get the data register address used for DMA transfer**

```c
uint32_t LL_SPI_DMA_GetRegAddr(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Address of data register

## Registers it touches
- [[SPI1_DR.DR]] (`DR` `DR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
