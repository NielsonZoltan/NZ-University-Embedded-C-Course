---
tags: [reference, function, ll, module-usart]
status: stub
gen: fe9ff07ffef9
---
# LL_USART_EnableIT_WKUP

**Enable Wake Up from Stop Mode Interrupt**

```c
void LL_USART_EnableIT_WKUP(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_WAKEUP_FROMSTOP_INSTANCE(USARTx) can be used to check whether or not Wake-up from Stop mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.WUFIE]] (`CR3` `WUFIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
