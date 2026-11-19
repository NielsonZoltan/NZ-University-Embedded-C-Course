---
tags: [reference, function, ll, module-usart]
status: stub
gen: ad1e651e9b4e
---
# LL_USART_DisableIT_TXE_TXFNF

**Disable TX Empty and TX FIFO Not Full Interrupt**

```c
void LL_USART_DisableIT_TXE_TXFNF(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1]] (`CR1` `TXEIE_TXFNFIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
