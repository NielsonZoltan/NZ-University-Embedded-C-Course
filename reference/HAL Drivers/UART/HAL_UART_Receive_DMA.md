---
tags: [reference, function, hal, module-uart]
status: stub
gen: 6ac9339c509f
---
# HAL_UART_Receive_DMA

**Receive an amount of data in DMA mode.**

```c
HAL_StatusTypeDef HAL_UART_Receive_DMA(UART_HandleTypeDef *huart, uint8_t *pData, uint16_t Size);
```

## Parameters
- `huart`: UART handle.
- `pData`: Pointer to data buffer (u8 or u16 data elements).
- `Size`: Amount of data elements (u8 or u16) to be received.

## Returns
HAL status

## Notes from ST
- When the UART parity is enabled (PCE = 1), the received data contain the parity bit (MSB position).
- When UART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of u16. In this case, Size must indicate the number of u16 available through pData.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
