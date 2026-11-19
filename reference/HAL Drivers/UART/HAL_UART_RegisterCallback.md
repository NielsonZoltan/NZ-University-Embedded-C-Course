---
tags: [reference, function, hal, module-uart]
status: stub
gen: 624ebe0e125a
---
# HAL_UART_RegisterCallback

**Register a User UART Callback To be used to override the weak predefined callback**

```c
HAL_StatusTypeDef HAL_UART_RegisterCallback(UART_HandleTypeDef *huart, HAL_UART_CallbackIDTypeDef CallbackID, pUART_CallbackTypeDef pCallback);
```

## Parameters
- `huart`: uart handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_UART_TX_HALFCOMPLETE_CB_ID Tx Half Complete Callback ID HAL_UART_TX_COMPLETE_CB_ID Tx Complete Callback ID HAL_UART_RX_HALFCOMPLETE_CB_ID Rx Half Complete Callback ID HAL_UART_RX_COMPLETE_CB_ID Rx Complete Callback ID HAL_UART_ERROR_CB_ID Error Callback ID HAL_UART_ABORT_COMPLETE_CB_ID Abort Complete Callback ID HAL_UART_ABORT_TRANSMIT_COMPLETE_CB_ID Abort Transmit Complete Callback ID HAL_UART_ABORT_RECEIVE_COMPLETE_CB_ID Abort Receive Complete Callback ID HAL_UART_WAKEUP_CB_ID Wakeup Callback ID #if defined(USART_CR1_FIFOEN) HAL_UART_RX_FIFO_FULL_CB_ID Rx Fifo Full Callback ID HAL_UART_TX_FIFO_EMPTY_CB_ID Tx Fifo Empty Callback ID #endif HAL_UART_MSPINIT_CB_ID MspInit Callback ID HAL_UART_MSPDEINIT_CB_ID MspDeInit Callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Notes from ST
- The HAL_UART_RegisterCallback() may be called before HAL_UART_Init(), HAL_HalfDuplex_Init(), HAL_LIN_Init(), HAL_MultiProcessor_Init() or HAL_RS485Ex_Init() in HAL_UART_STATE_RESET to register callbacks for HAL_UART_MSPINIT_CB_ID and HAL_UART_MSPDEINIT_CB_ID

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
