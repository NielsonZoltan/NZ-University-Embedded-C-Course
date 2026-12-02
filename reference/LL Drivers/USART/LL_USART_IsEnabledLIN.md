---
tags: [reference, function, ll, module-usart]
status: stub
gen: 11facb7d178d
---
# LL_USART_IsEnabledLIN

**Indicate if LIN mode is enabled**

```c
uint32_t LL_USART_IsEnabledLIN(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LINEN]] (`CR2` `LINEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
