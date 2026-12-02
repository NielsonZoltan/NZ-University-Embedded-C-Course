---
tags: [reference, function, hal, module-usart]
status: stub
gen: 437f9a8a19f9
---
# HAL_USARTEx_SetTxFifoThreshold

**Set the TXFIFO threshold.**

```c
HAL_StatusTypeDef HAL_USARTEx_SetTxFifoThreshold(USART_HandleTypeDef *husart, uint32_t Threshold);
```

## Parameters
- `husart`: USART handle.
- `Threshold`: TX FIFO threshold value This parameter can be one of the following values: USART_TXFIFO_THRESHOLD_1_8 USART_TXFIFO_THRESHOLD_1_4 USART_TXFIFO_THRESHOLD_1_2 USART_TXFIFO_THRESHOLD_3_4 USART_TXFIFO_THRESHOLD_7_8 USART_TXFIFO_THRESHOLD_8_8

## Returns
HAL status

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart_ex.c`
