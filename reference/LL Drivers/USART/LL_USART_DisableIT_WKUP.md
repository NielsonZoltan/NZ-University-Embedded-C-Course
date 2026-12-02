---
tags: [reference, function, ll, module-usart]
status: stub
gen: 58d1a2246037
---
# LL_USART_DisableIT_WKUP

**Disable Wake Up from Stop Mode Interrupt**

```c
void LL_USART_DisableIT_WKUP(USART_TypeDef *USARTx);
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
