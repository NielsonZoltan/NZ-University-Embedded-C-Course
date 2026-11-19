---
tags: [reference, function, hal, module-uart]
status: stub
gen: 0601b5347cbe
---
# HAL_MultiProcessor_EnterMuteMode

**Enter UART mute mode (means UART actually enters mute mode).**

```c
void HAL_MultiProcessor_EnterMuteMode(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
None

## Notes from ST
- To exit from mute mode, HAL_MultiProcessor_DisableMuteMode() API must be called.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
