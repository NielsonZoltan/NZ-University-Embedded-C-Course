---
tags: [reference, function, ll, module-usart]
status: stub
gen: 65d15c6d9c5e
---
# LL_USART_IsEnabledIT_PE

**Check if the USART Parity Error Interrupt is enabled or disabled.**

```c
uint32_t LL_USART_IsEnabledIT_PE(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR1.PEIE]] (`CR1` `PEIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
