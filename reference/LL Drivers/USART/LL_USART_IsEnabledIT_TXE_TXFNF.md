---
tags: [reference, function, ll, module-usart]
status: stub
gen: ee805c16fc0a
---
# LL_USART_IsEnabledIT_TXE_TXFNF

**Check if the USART TX Empty and USART TX FIFO Not Full Interrupt is enabled or disabled**

```c
uint32_t LL_USART_IsEnabledIT_TXE_TXFNF(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1]] (`CR1` `TXEIE_TXFNFIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
