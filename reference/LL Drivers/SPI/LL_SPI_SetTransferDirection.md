---
tags: [reference, function, ll, module-spi]
status: stub
gen: bdf7f69e58b2
---
# LL_SPI_SetTransferDirection

**Set transfer direction mode**

```c
void LL_SPI_SetTransferDirection(SPI_TypeDef *SPIx, uint32_t TransferDirection);
```

## Parameters
- `SPIx`: SPI Instance
- `TransferDirection`: This parameter can be one of the following values: LL_SPI_FULL_DUPLEX LL_SPI_SIMPLEX_RX LL_SPI_HALF_DUPLEX_RX LL_SPI_HALF_DUPLEX_TX

## Returns
None

## Notes from ST
- For Half-Duplex mode, Rx Direction is set by default. In master mode, the MOSI pin is used and in slave mode, the MISO pin is used for Half-Duplex.

## Registers it touches
- [[SPI1_CR1.BIDIOE]] (`CR1` `BIDIOE`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
