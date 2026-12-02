---
tags: [reference, function, hal, module-uart]
status: stub
gen: 48fb246e0d12
---
# HAL_UART_EnableReceiverTimeout

**Enable the UART receiver timeout feature.**

```c
HAL_StatusTypeDef HAL_UART_EnableReceiverTimeout(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: Pointer to a UART_HandleTypeDef structure that contains the configuration information for the specified UART module.

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
