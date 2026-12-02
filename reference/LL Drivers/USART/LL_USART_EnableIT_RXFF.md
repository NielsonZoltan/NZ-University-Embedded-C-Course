---
tags: [reference, function, ll, module-usart]
status: stub
gen: 4b3ed2bb835c
---
# LL_USART_EnableIT_RXFF

**Enable RX FIFO Full Interrupt**

```c
void LL_USART_EnableIT_RXFF(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1]] (`CR1` `RXFFIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
