---
tags: [reference, function, hal, module-usart]
status: stub
gen: 03b8ed789b0d
---
# HAL_USART_Receive_DMA

**Receive an amount of data in DMA mode.**

```c
HAL_StatusTypeDef HAL_USART_Receive_DMA(USART_HandleTypeDef *husart, uint8_t *pRxData, uint16_t Size);
```

## Parameters
- `husart`: USART handle.
- `pRxData`: pointer to data buffer (u8 or u16 data elements).
- `Size`: amount of data elements (u8 or u16) to be received.

## Returns
HAL status

## Notes from ST
- When the USART parity is enabled (PCE = 1), the received data contain the parity bit (MSB position).
- The USART DMA transmit channel must be configured in order to generate the clock for the slave.
- When USART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of u16. In this case, Size must indicate the number of u16 available through pRxData.

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
