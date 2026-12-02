---
tags: [reference, function, ll, module-usart]
status: stub
gen: f6a5d6f7fe59
---
# LL_USART_DisableLIN

**Disable LIN mode**

```c
void LL_USART_DisableLIN(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LINEN]] (`CR2` `LINEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
