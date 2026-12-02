---
tags: [reference, function, ll, module-spi]
status: stub
gen: 8546b4e1e2bd
---
# LL_SPI_GetDMAParity_RX

**Get parity configuration for Last DMA reception**

```c
uint32_t LL_SPI_GetDMAParity_RX(const SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[SPI1_CR2]] (`CR2` `LDMARX`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
