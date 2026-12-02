---
tags: [reference, function, ll, module-usart]
status: stub
gen: 571bd006e7a0
---
# LL_USART_IsEnabledIrda

**Indicate if IrDA mode is enabled**

```c
uint32_t LL_USART_IsEnabledIrda(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.IREN]] (`CR3` `IREN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
