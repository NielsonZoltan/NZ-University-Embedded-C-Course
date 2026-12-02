---
tags: [reference, function, ll, module-usart]
status: stub
gen: 1a62090b311f
---
# LL_USART_DisableHalfDuplex

**Disable Single Wire Half-Duplex mode**

```c
void LL_USART_DisableHalfDuplex(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_HALFDUPLEX_INSTANCE(USARTx) can be used to check whether or not Half-Duplex mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.HDSEL]] (`CR3` `HDSEL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
