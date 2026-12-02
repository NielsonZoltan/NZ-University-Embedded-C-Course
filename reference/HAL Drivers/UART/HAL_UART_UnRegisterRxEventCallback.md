---
tags: [reference, function, hal, module-uart]
status: stub
gen: 88002d6db4ba
---
# HAL_UART_UnRegisterRxEventCallback

**UnRegister the UART Rx Event Callback UART Rx Event Callback is redirected to the weak HAL_UARTEx_RxEventCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_UART_UnRegisterRxEventCallback(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: Uart handle

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
