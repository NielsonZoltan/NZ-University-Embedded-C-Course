---
tags: [reference, function, ll, module-usart]
status: stub
gen: 4c92bf772004
---
# LL_USART_IsEnabledHalfDuplex

**Indicate if Single Wire Half-Duplex mode is enabled**

```c
uint32_t LL_USART_IsEnabledHalfDuplex(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_HALFDUPLEX_INSTANCE(USARTx) can be used to check whether or not Half-Duplex mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.HDSEL]] (`CR3` `HDSEL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
