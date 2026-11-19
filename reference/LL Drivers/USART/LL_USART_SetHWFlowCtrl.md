---
tags: [reference, function, ll, module-usart]
status: stub
gen: c73965680ce4
---
# LL_USART_SetHWFlowCtrl

**Configure HW Flow Control mode (both CTS and RTS)**

```c
void LL_USART_SetHWFlowCtrl(USART_TypeDef *USARTx, uint32_t HardwareFlowControl);
```

## Parameters
- `USARTx`: USART Instance
- `HardwareFlowControl`: This parameter can be one of the following values: LL_USART_HWCONTROL_NONE LL_USART_HWCONTROL_RTS LL_USART_HWCONTROL_CTS LL_USART_HWCONTROL_RTS_CTS

## Returns
None

## Notes from ST
- Macro IS_UART_HWFLOW_INSTANCE(USARTx) can be used to check whether or not Hardware Flow control feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.CTSE]] (`CR3` `CTSE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
