---
tags: [reference, function, hal, module-spi]
status: stub
gen: 5e5f3e20dc18
---
# HAL_SPI_Receive

**Receive an amount of data in blocking mode.**

```c
HAL_StatusTypeDef HAL_SPI_Receive(SPI_HandleTypeDef *hspi, uint8_t *pData, uint16_t Size, uint32_t Timeout);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.
- `pData`: pointer to data buffer (u8 or u16 data elements)
- `Size`: amount of data elements (u8 or u16) to be received
- `Timeout`: Timeout duration in ms

## Returns
HAL status

## Notes from ST
- In master mode, if the direction is set to SPI_DIRECTION_2LINES the receive buffer is written to data register (DR) to generate clock pulses and receive data

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
