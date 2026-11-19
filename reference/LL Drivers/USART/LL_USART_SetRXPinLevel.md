---
tags: [reference, function, ll, module-usart]
status: stub
gen: 8a1772bb163e
---
# LL_USART_SetRXPinLevel

**Configure RX pin active level logic**

```c
void LL_USART_SetRXPinLevel(USART_TypeDef *USARTx, uint32_t PinInvMethod);
```

## Parameters
- `USARTx`: USART Instance
- `PinInvMethod`: This parameter can be one of the following values: LL_USART_RXPIN_LEVEL_STANDARD LL_USART_RXPIN_LEVEL_INVERTED

## Returns
None

## Registers it touches
- [[USART1_CR2.RXINV]] (`CR2` `RXINV`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
