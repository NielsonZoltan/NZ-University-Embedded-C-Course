---
tags: [reference, function, ll, module-usart]
status: stub
gen: 10faca8fb744
---
# LL_USART_SetWKUPType

**Select event type for Wake UP Interrupt Flag (WUS[1:0] bits)**

```c
void LL_USART_SetWKUPType(USART_TypeDef *USARTx, uint32_t Type);
```

## Parameters
- `USARTx`: USART Instance
- `Type`: This parameter can be one of the following values: LL_USART_WAKEUP_ON_ADDRESS LL_USART_WAKEUP_ON_STARTBIT LL_USART_WAKEUP_ON_RXNE

## Returns
None

## Notes from ST
- Macro IS_UART_WAKEUP_FROMSTOP_INSTANCE(USARTx) can be used to check whether or not Wake-up from Stop mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.WUS]] (`CR3` `WUS`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
