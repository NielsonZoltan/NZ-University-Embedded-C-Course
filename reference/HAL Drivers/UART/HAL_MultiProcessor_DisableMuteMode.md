---
tags: [reference, function, hal, module-uart]
status: stub
gen: 61957bd60cab
---
# HAL_MultiProcessor_DisableMuteMode

**Disable UART mute mode (does not mean the UART actually exits mute mode as it may not have been in mute mode at this very moment).**

```c
HAL_StatusTypeDef HAL_MultiProcessor_DisableMuteMode(UART_HandleTypeDef *huart);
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
