---
tags: [reference, function, hal, module-uart]
status: stub
gen: 4f875e80b10c
---
# HAL_UART_GetError

**Return the UART handle error code.**

```c
uint32_t HAL_UART_GetError(const UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: Pointer to a UART_HandleTypeDef structure that contains the configuration information for the specified UART.

## Returns
UART Error Code

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
