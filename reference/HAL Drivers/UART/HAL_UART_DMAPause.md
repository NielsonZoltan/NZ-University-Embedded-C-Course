---
tags: [reference, function, hal, module-uart]
status: stub
gen: a58039fb0f50
---
# HAL_UART_DMAPause

**Pause the DMA Transfer.**

```c
HAL_StatusTypeDef HAL_UART_DMAPause(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
