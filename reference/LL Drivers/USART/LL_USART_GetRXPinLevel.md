---
tags: [reference, function, ll, module-usart]
status: stub
gen: 338e43954943
---
# LL_USART_GetRXPinLevel

**Retrieve RX pin active level logic configuration**

```c
uint32_t LL_USART_GetRXPinLevel(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[USART1_CR2.RXINV]] (`CR2` `RXINV`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
