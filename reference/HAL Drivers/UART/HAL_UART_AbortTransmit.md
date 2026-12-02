---
tags: [reference, function, hal, module-uart]
status: stub
gen: 8b5eba9c8f5c
---
# HAL_UART_AbortTransmit

**Abort ongoing Transmit transfer (blocking mode).**

```c
HAL_StatusTypeDef HAL_UART_AbortTransmit(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
HAL status

## Notes from ST
- This procedure could be used for aborting any ongoing Tx transfer started in Interrupt or DMA mode. This procedure performs following operations : - Disable UART Interrupts (Tx) - Disable the DMA transfer in the peripheral register (if enabled) - Abort DMA transfer by calling HAL_DMA_Abort (in case of transfer in DMA mode) - Set handle State to READY
- This procedure is executed in blocking mode : when exiting function, Abort is considered as completed.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
