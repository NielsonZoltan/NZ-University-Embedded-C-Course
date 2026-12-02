---
tags: [reference, function, hal, module-usart]
status: stub
gen: 5018d2d7c104
---
# HAL_USART_Transmit_IT

**Send an amount of data in interrupt mode.**

```c
HAL_StatusTypeDef HAL_USART_Transmit_IT(USART_HandleTypeDef *husart, const uint8_t *pTxData, uint16_t Size);
```

## Parameters
- `husart`: USART handle.
- `pTxData`: pointer to data buffer (u8 or u16 data elements).
- `Size`: amount of data elements (u8 or u16) to be sent.

## Returns
HAL status

## Notes from ST
- When USART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the sent data is handled as a set of u16. In this case, Size must indicate the number of u16 provided through pTxData.

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
