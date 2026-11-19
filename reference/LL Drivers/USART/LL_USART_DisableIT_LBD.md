---
tags: [reference, function, ll, module-usart]
status: stub
gen: ea72c95c225a
---
# LL_USART_DisableIT_LBD

**Disable LIN Break Detection Interrupt**

```c
void LL_USART_DisableIT_LBD(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LBDIE]] (`CR2` `LBDIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
