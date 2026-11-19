---
tags: [reference, function, ll, module-usart]
status: stub
gen: 730d3f1d3f7b
---
# LL_USART_IsEnabledOneBitSamp

**Indicate if One bit sampling method is enabled**

```c
uint32_t LL_USART_IsEnabledOneBitSamp(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR3.ONEBIT]] (`CR3` `ONEBIT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
