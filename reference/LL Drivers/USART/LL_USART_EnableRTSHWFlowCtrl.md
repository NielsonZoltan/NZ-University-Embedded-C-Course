---
tags: [reference, function, ll, module-usart]
status: stub
gen: d282f7f3935c
---
# LL_USART_EnableRTSHWFlowCtrl

**Enable RTS HW Flow Control**

```c
void LL_USART_EnableRTSHWFlowCtrl(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_HWFLOW_INSTANCE(USARTx) can be used to check whether or not Hardware Flow control feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.RTSE]] (`CR3` `RTSE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
