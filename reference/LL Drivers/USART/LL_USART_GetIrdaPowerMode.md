---
tags: [reference, function, ll, module-usart]
status: stub
gen: 74bec6eec4cf
---
# LL_USART_GetIrdaPowerMode

**Retrieve IrDA Power Mode configuration (Normal or Low Power)**

```c
uint32_t LL_USART_GetIrdaPowerMode(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.IRLP]] (`CR3` `IRLP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
