---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: d6195836f2a6
---
# LL_LPUART_RequestTxDataFlush

**Request a Transmit data FIFO flush**

```c
void LL_LPUART_RequestTxDataFlush(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Notes from ST
- TXFRQ bit is set to flush the whole FIFO when FIFO mode is enabled. This also sets the flag TXFE (TXFIFO empty bit in the LPUART_ISR register).
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[LPUART1_RQR]] (`RQR` `TXFRQ`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
