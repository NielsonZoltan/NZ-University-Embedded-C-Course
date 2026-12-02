---
tags: [reference, function, hal, module-spi]
status: stub
gen: 8693abc54940
---
# HAL_SPI_Transmit

**Transmit an amount of data in blocking mode.**

```c
HAL_StatusTypeDef HAL_SPI_Transmit(SPI_HandleTypeDef *hspi, const uint8_t *pData, uint16_t Size, uint32_t Timeout);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.
- `pData`: pointer to data buffer (u8 or u16 data elements)
- `Size`: amount of data elements (u8 or u16) to be sent
- `Timeout`: Timeout duration in ms

## Returns
HAL status

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
