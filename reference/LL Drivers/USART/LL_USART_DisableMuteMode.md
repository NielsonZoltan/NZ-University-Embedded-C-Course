---
tags: [reference, function, ll, module-usart]
status: stub
gen: 3e55a7c573dd
---
# LL_USART_DisableMuteMode

**Prevent Mute Mode use. Set Receiver in active mode permanently.**

```c
void LL_USART_DisableMuteMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1.MME]] (`CR1` `MME`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
