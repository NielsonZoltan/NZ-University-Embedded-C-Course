---
tags: [reference, function, hal, module-spi]
status: stub
gen: f5421f8dedbb
---
# HAL_SPI_TransmitReceive_IT

**Transmit and Receive an amount of data in non-blocking mode with Interrupt.**

```c
HAL_StatusTypeDef HAL_SPI_TransmitReceive_IT(SPI_HandleTypeDef *hspi, const uint8_t *pTxData, uint8_t *pRxData, uint16_t Size);
```

## Parameters
- `hspi`: pointer to a SPI_HandleTypeDef structure that contains the configuration information for SPI module.
- `pTxData`: pointer to transmission data buffer (u8 or u16 data elements)
- `pRxData`: pointer to reception data buffer (u8 or u16 data elements)
- `Size`: amount of data elements (u8 or u16) to be sent and received

## Returns
HAL status

## Related
- [[HAL SPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_spi.c`
