---
tags: [reference, function, hal, module-uart]
status: stub
gen: 4370df542c9b
---
# HAL_UART_RegisterRxEventCallback

**Register a User UART Rx Event Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_UART_RegisterRxEventCallback(UART_HandleTypeDef *huart, pUART_RxEventCallbackTypeDef pCallback);
```

## Parameters
- `huart`: Uart handle
- `pCallback`: Pointer to the Rx Event Callback function

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
