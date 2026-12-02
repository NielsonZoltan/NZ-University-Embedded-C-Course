---
tags: [reference, function, ll, module-usart]
status: stub
gen: 87f84b4ffa95
---
# LL_USART_IsActiveFlag_RXFF

**Check if the USART RX FIFO Full Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_RXFF(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ISR]] (`ISR` `RXFF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
