---
tags: [reference, function, ll, module-spi]
status: stub
gen: 7e0eef4bf72b
---
# LL_SPI_Init

**Initialize the SPI registers according to the specified parameters in SPI_InitStruct.**

```c
ErrorStatus LL_SPI_Init(SPI_TypeDef *SPIx, LL_SPI_InitTypeDef *SPI_InitStruct);
```

## Parameters
- `SPIx`: SPI Instance
- `SPI_InitStruct`: pointer to a @ref LL_SPI_InitTypeDef structure

## Returns
An ErrorStatus enumeration value. (Return always SUCCESS)

## Notes from ST
- As some bits in SPI configuration registers can only be written when the SPI is disabled (SPI_CR1_SPE bit = 0), SPI peripheral should be in disabled state prior calling this function. Otherwise, ERROR result will be returned.

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.c`
