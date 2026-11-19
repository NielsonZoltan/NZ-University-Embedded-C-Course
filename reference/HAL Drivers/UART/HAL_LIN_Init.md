---
tags: [reference, function, hal, module-uart]
status: stub
gen: e2928760c30d
---
# HAL_LIN_Init

**Initialize the LIN mode according to the specified parameters in the UART_InitTypeDef and creates the associated handle.**

```c
HAL_StatusTypeDef HAL_LIN_Init(UART_HandleTypeDef *huart, uint32_t BreakDetectLength);
```

## Parameters
- `huart`: UART handle.
- `BreakDetectLength`: Specifies the LIN break detection length. This parameter can be one of the following values: UART_LINBREAKDETECTLENGTH_10B 10-bit break detection UART_LINBREAKDETECTLENGTH_11B 11-bit break detection

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
