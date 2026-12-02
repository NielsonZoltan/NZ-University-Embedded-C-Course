---
tags: [reference, function, ll, module-usart]
status: stub
gen: 397a270ddfbd
---
# LL_USART_GetDESignalPolarity

**Return Driver Enable Polarity**

```c
uint32_t LL_USART_GetDESignalPolarity(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_UART_DRIVER_ENABLE_INSTANCE(USARTx) can be used to check whether or not Driver Enable feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.DEP]] (`CR3` `DEP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
