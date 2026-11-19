---
tags: [reference, function, ll, module-usart]
status: stub
gen: ea5348e2c5bd
---
# LL_USART_IsEnabled

**Indicate if USART is enabled**

```c
uint32_t LL_USART_IsEnabled(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR1.UE]] (`CR1` `UE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
