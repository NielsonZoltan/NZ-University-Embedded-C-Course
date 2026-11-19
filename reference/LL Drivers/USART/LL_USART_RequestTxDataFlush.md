---
tags: [reference, function, ll, module-usart]
status: stub
gen: 8598dbe2cdbd
---
# LL_USART_RequestTxDataFlush

**Request a Transmit data and FIFO flush Request a Transmit data flush**

```c
void LL_USART_RequestTxDataFlush(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_RQR.TXFRQ]] (`RQR` `TXFRQ`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
