---
tags: [reference, function, ll, module-usart]
status: stub
gen: 63663d00d69f
---
# LL_USART_GetHWFlowCtrl

**Return HW Flow Control configuration (both CTS and RTS)**

```c
uint32_t LL_USART_GetHWFlowCtrl(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_UART_HWFLOW_INSTANCE(USARTx) can be used to check whether or not Hardware Flow control feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.CTSE]] (`CR3` `CTSE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
