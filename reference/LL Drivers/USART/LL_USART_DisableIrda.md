---
tags: [reference, function, ll, module-usart]
status: stub
gen: ac69587940dd
---
# LL_USART_DisableIrda

**Disable IrDA mode**

```c
void LL_USART_DisableIrda(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.IREN]] (`CR3` `IREN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
