---
tags: [reference, function, hal, module-uart]
status: stub
gen: cdcc18f9dcdd
---
# HAL_UARTEx_ReceiveToIdle_IT

**Receive an amount of data in interrupt mode till either the expected number of data is received or an IDLE event occurs.**

```c
HAL_StatusTypeDef HAL_UARTEx_ReceiveToIdle_IT(UART_HandleTypeDef *huart, uint8_t *pData, uint16_t Size);
```

## Parameters
- `huart`: UART handle.
- `pData`: Pointer to data buffer (uint8_t or uint16_t data elements).
- `Size`: Amount of data elements (uint8_t or uint16_t) to be received.

## Returns
HAL status

## Notes from ST
- Reception is initiated by this function call. Further progress of reception is achieved thanks to UART interrupts raised by RXNE and IDLE events. Callback is called at end of reception indicating number of received data elements.
- When UART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of uint16_t. In this case, Size must indicate the number of uint16_t available through pData.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
