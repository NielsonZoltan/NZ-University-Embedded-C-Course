---
tags: [reference, function, hal, module-uart]
status: stub
gen: 0d50060fd737
---
# HAL_UARTEx_RxEventCallback

**Reception Event Callback (Rx event notification called after use of advanced reception service).**

```c
void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t Size);
```

## Parameters
- `huart`: UART handle
- `Size`: Number of data available in application reception buffer (indicates a position in reception buffer until which, data are available)

## Returns
None

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
