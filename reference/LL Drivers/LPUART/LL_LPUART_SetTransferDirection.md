---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 82030c3913c8
---
# LL_LPUART_SetTransferDirection

**Configure simultaneously enabled/disabled states of Transmitter and Receiver**

```c
void LL_LPUART_SetTransferDirection(USART_TypeDef *LPUARTx, uint32_t TransferDirection);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `TransferDirection`: This parameter can be one of the following values: LL_LPUART_DIRECTION_NONE LL_LPUART_DIRECTION_RX LL_LPUART_DIRECTION_TX LL_LPUART_DIRECTION_TX_RX

## Returns
None

## Registers it touches
- [[LPUART1_CR1.TE]] (`CR1` `TE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
