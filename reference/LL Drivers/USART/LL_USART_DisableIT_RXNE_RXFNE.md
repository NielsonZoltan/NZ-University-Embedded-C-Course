---
tags: [reference, function, ll, module-usart]
status: stub
gen: 55333a0c677c
---
# LL_USART_DisableIT_RXNE_RXFNE

**Disable RX Not Empty and RX FIFO Not Empty Interrupt**

```c
void LL_USART_DisableIT_RXNE_RXFNE(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1]] (`CR1` `RXNEIE_RXFNEIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
