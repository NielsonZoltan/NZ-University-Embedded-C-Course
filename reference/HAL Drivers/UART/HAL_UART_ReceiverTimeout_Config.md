---
tags: [reference, function, hal, module-uart]
status: stub
gen: 67d1a3573f43
---
# HAL_UART_ReceiverTimeout_Config

**Update on the fly the receiver timeout value in RTOR register.**

```c
void HAL_UART_ReceiverTimeout_Config(UART_HandleTypeDef *huart, uint32_t TimeoutValue);
```

## Parameters
- `huart`: Pointer to a UART_HandleTypeDef structure that contains the configuration information for the specified UART module.
- `TimeoutValue`: receiver timeout value in number of baud blocks. The timeout value must be less or equal to 0x0FFFFFFFF.

## Returns
None

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
