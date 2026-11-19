---
tags: [reference, function, ll, module-spi]
status: stub
gen: e404484d12d3
---
# LL_SPI_DisableCRC

**Disable CRC**

```c
void LL_SPI_DisableCRC(SPI_TypeDef *SPIx);
```

## Parameters
- `SPIx`: SPI Instance

## Returns
None

## Notes from ST
- This bit should be written only when SPI is disabled (SPE = 0) for correct operation.

## Registers it touches
- [[SPI1_CR1.CRCEN]] (`CR1` `CRCEN`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
