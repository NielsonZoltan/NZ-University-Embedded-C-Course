---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: edee2a5216cf
---
# LL_LPUART_RequestRxDataFlush

**Request a Receive Data and FIFO flush Request a Receive Data flush**

```c
void LL_LPUART_RequestRxDataFlush(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Notes from ST
- Allows to discard the received data without reading them, and avoid an overrun condition.

## Registers it touches
- [[LPUART1_RQR.RXFRQ]] (`RQR` `RXFRQ`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
