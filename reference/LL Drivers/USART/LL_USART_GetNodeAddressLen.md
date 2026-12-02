---
tags: [reference, function, ll, module-usart]
status: stub
gen: dfb18d0ca4b2
---
# LL_USART_GetNodeAddressLen

**Return Length of Node Address used in Address Detection mode (7-bit or 4-bit)**

```c
uint32_t LL_USART_GetNodeAddressLen(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[USART1_CR2.ADDM7]] (`CR2` `ADDM7`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
