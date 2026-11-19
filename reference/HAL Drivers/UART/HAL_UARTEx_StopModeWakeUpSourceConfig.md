---
tags: [reference, function, hal, module-uart]
status: stub
gen: c4cb404cd0b6
---
# HAL_UARTEx_StopModeWakeUpSourceConfig

**Set Wakeup from Stop mode interrupt flag selection.**

```c
HAL_StatusTypeDef HAL_UARTEx_StopModeWakeUpSourceConfig(UART_HandleTypeDef *huart, UART_WakeUpTypeDef WakeUpSelection);
```

## Parameters
- `huart`: UART handle.
- `WakeUpSelection`: Address match, Start Bit detection or RXNE/RXFNE bit status. This parameter can be one of the following values: UART_WAKEUP_ON_ADDRESS UART_WAKEUP_ON_STARTBIT UART_WAKEUP_ON_READDATA_NONEMPTY

## Returns
HAL status

## Notes from ST
- It is the application responsibility to enable the interrupt used as usart_wkup interrupt source before entering low-power mode.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
