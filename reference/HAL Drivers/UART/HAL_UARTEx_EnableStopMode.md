---
tags: [reference, function, hal, module-uart]
status: stub
gen: 9566a55eca7c
---
# HAL_UARTEx_EnableStopMode

**Enable UART Stop Mode.**

```c
HAL_StatusTypeDef HAL_UARTEx_EnableStopMode(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
HAL status

## Notes from ST
- The UART is able to wake up the MCU from Stop 1 mode as long as UART clock is HSI or LSE.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
