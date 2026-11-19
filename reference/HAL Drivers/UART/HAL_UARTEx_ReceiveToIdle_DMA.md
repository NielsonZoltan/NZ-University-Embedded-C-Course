---
tags: [reference, function, hal, module-uart]
status: stub
gen: 23090598191b
---
# HAL_UARTEx_ReceiveToIdle_DMA

**Receive an amount of data in DMA mode till either the expected number of data is received or an IDLE event occurs.**

```c
HAL_StatusTypeDef HAL_UARTEx_ReceiveToIdle_DMA(UART_HandleTypeDef *huart, uint8_t *pData, uint16_t Size);
```

## Parameters
- `huart`: UART handle.
- `pData`: Pointer to data buffer (uint8_t or uint16_t data elements).
- `Size`: Amount of data elements (uint8_t or uint16_t) to be received.

## Returns
HAL status

## Notes from ST
- Reception is initiated by this function call. Further progress of reception is achieved thanks to DMA services, transferring automatically received data elements in user reception buffer and calling registered callbacks at half/end of reception. UART IDLE events are also used to consider reception phase as ended. In all cases, callback execution will indicate number of received data elements.
- When the UART parity is enabled (PCE = 1), the received data contain the parity bit (MSB position).
- When UART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of uint16_t. In this case, Size must indicate the number of uint16_t available through pData.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
