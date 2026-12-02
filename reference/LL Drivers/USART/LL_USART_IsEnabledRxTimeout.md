---
tags: [reference, function, ll, module-usart]
status: stub
gen: f37e6d516130
---
# LL_USART_IsEnabledRxTimeout

**Indicate if Receiver Timeout feature is enabled**

```c
uint32_t LL_USART_IsEnabledRxTimeout(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR2.RTOEN]] (`CR2` `RTOEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
