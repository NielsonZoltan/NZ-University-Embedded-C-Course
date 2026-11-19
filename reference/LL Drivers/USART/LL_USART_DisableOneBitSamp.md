---
tags: [reference, function, ll, module-usart]
status: stub
gen: 949cc8291f00
---
# LL_USART_DisableOneBitSamp

**Disable One bit sampling method**

```c
void LL_USART_DisableOneBitSamp(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR3.ONEBIT]] (`CR3` `ONEBIT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
