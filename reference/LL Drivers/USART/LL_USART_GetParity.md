---
tags: [reference, function, ll, module-usart]
status: stub
gen: dc6dec9a9d8b
---
# LL_USART_GetParity

**Return Parity configuration (enabled/disabled and parity mode if enabled)**

```c
uint32_t LL_USART_GetParity(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[USART1_CR1.PCE]] (`CR1` `PCE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
