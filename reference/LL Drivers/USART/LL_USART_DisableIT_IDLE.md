---
tags: [reference, function, ll, module-usart]
status: stub
gen: 49413fa63975
---
# LL_USART_DisableIT_IDLE

**Disable IDLE Interrupt**

```c
void LL_USART_DisableIT_IDLE(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR1.IDLEIE]] (`CR1` `IDLEIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
