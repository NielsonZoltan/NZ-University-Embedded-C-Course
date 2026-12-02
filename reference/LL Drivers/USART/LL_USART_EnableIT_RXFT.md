---
tags: [reference, function, ll, module-usart]
status: stub
gen: 7e97b6f82b17
---
# LL_USART_EnableIT_RXFT

**Enable RX FIFO Threshold Interrupt**

```c
void LL_USART_EnableIT_RXFT(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3]] (`CR3` `RXFTIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
