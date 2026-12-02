---
tags: [reference, function, hal, module-usart]
status: stub
gen: 92d0917e9d56
---
# HAL_USART_TransmitReceive_DMA

**Full-Duplex Transmit Receive an amount of data in non-blocking mode.**

```c
HAL_StatusTypeDef HAL_USART_TransmitReceive_DMA(USART_HandleTypeDef *husart, const uint8_t *pTxData, uint8_t *pRxData, uint16_t Size);
```

## Parameters
- `husart`: USART handle.
- `pTxData`: pointer to TX data buffer (u8 or u16 data elements).
- `pRxData`: pointer to RX data buffer (u8 or u16 data elements).
- `Size`: amount of data elements (u8 or u16) to be received/sent.

## Returns
HAL status

## Notes from ST
- When the USART parity is enabled (PCE = 1) the data received contain the parity bit.
- When USART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the sent data and the received data are handled as sets of u16. In this case, Size must indicate the number of u16 available through pTxData and through pRxData.

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
