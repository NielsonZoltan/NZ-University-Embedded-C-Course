---
tags: [reference, function, ll, module-usart]
status: stub
gen: 43b2ee3a5ae5
---
# LL_USART_EnableIT_RXNE

**Enable RX Not Empty Interrupt**

```c
void LL_USART_EnableIT_RXNE(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1.RXNEIE]] (`CR1` `RXNEIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
