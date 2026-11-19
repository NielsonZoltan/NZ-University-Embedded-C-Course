---
tags: [reference, function, ll, module-spi]
status: stub
gen: 417f086e3b38
---
# LL_SPI_Enable

**Enable SPI peripheral**

```c
void LL_SPI_Enable(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Registers it touches
- [[SPI1_CR1.SPE]] (`CR1` `SPE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
