---
tags: [reference, function, ll, module-usart]
status: stub
gen: 8c065f2950bc
---
# LL_USART_ClearFlag_WKUP

**Clear Wake Up from stop mode Flag**

```c
void LL_USART_ClearFlag_WKUP(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_WAKEUP_FROMSTOP_INSTANCE(USARTx) can be used to check whether or not Wake-up from Stop mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ICR.WUCF]] (`ICR` `WUCF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
