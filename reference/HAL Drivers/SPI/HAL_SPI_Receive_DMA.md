---
tags: [reference, function, hal, module-spi]
status: stub
gen: 15b3c3bafee5
---
# HAL_SPI_Receive_DMA

**Receive an amount of data in non-blocking mode with DMA.**

```c
HAL_StatusTypeDef HAL_SPI_Receive_DMA(SPI_HandleTypeDef *hspi, uint8_t *pData, uint16_t Size);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.
- `pData`: pointer to data buffer (u8 or u16 data elements)
- `Size`: amount of data elements (u8 or u16) to be received

## Returns
HAL status

## Notes from ST
- In case of MASTER mode and SPI_DIRECTION_2LINES direction, hdmatx shall be defined.
- When the CRC feature is enabled the pData Length must be Size + 1.

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
