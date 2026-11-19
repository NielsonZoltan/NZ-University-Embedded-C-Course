---
tags: [reference, function, ll, module-spi]
status: stub
gen: 1a208e67df39
---
# LL_SPI_SetTransferBitOrder

**Set transfer bit order**

```c
void LL_SPI_SetTransferBitOrder(SPI_TypeDef *SPIx, uint32_t BitOrder);
```

## Parameters
- `SPIx`: SPI Instance
- `BitOrder`: This parameter can be one of the following values: LL_SPI_LSB_FIRST LL_SPI_MSB_FIRST

## Returns
None

## Notes from ST
- This bit should not be changed when communication is ongoing. This bit is not used in SPI TI mode.

## Registers it touches
- [[SPI1_CR1.LSBFIRST]] (`CR1` `LSBFIRST`)

## Related
- [[LL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_spi.h`
