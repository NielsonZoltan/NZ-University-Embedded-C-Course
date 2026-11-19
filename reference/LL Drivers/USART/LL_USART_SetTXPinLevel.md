---
tags: [reference, function, ll, module-usart]
status: stub
gen: 5efb92b6505e
---
# LL_USART_SetTXPinLevel

**Configure TX pin active level logic**

```c
void LL_USART_SetTXPinLevel(USART_TypeDef *USARTx, uint32_t PinInvMethod);
```

## Parameters
- `USARTx`: USART Instance
- `PinInvMethod`: This parameter can be one of the following values: LL_USART_TXPIN_LEVEL_STANDARD LL_USART_TXPIN_LEVEL_INVERTED

## Returns
None

## Registers it touches
- [[USART1_CR2.TXINV]] (`CR2` `TXINV`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
