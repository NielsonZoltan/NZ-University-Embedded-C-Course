---
tags: [reference, function, ll, module-spi]
status: stub
gen: ad7f12287edd
---
# LL_SPI_GetBaudRatePrescaler

**Get baud rate prescaler**

```c
uint32_t LL_SPI_GetBaudRatePrescaler(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[SPI1_CR1.BR]] (`CR1` `BR`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
