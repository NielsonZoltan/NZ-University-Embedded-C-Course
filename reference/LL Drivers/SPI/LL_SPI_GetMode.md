---
tags: [reference, function, ll, module-spi]
status: stub
gen: e99f1ca2969d
---
# LL_SPI_GetMode

**Get SPI operation mode (Master or Slave)**

```c
uint32_t LL_SPI_GetMode(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[SPI1_CR1.SSI]] (`CR1` `SSI`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
