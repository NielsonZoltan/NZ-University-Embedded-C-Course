---
tags: [reference, function, ll, module-usart]
status: stub
gen: ba7b9d0fe417
---
# LL_USART_RequestRxDataFlush

**Request a Receive Data and FIFO flush Request a Receive Data flush**

```c
void LL_USART_RequestRxDataFlush(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.
- Allows to discard the received data without reading them, and avoid an overrun condition.

## Registers it touches
- [[USART1_RQR.RXFRQ]] (`RQR` `RXFRQ`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
