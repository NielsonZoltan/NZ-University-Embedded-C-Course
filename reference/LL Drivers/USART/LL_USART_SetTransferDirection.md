---
tags: [reference, function, ll, module-usart]
status: stub
gen: f2ffc79675c8
---
# LL_USART_SetTransferDirection

**Configure simultaneously enabled/disabled states of Transmitter and Receiver**

```c
void LL_USART_SetTransferDirection(USART_TypeDef *USARTx, uint32_t TransferDirection);
```

## Parameters
- `USARTx`: USART Instance
- `TransferDirection`: This parameter can be one of the following values: LL_USART_DIRECTION_NONE LL_USART_DIRECTION_RX LL_USART_DIRECTION_TX LL_USART_DIRECTION_TX_RX

## Returns
None

## Registers it touches
- [[USART1_CR1.TE]] (`CR1` `TE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
