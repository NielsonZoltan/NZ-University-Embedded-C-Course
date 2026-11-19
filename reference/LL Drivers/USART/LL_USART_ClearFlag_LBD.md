---
tags: [reference, function, ll, module-usart]
status: stub
gen: fd0012bfb733
---
# LL_USART_ClearFlag_LBD

**Clear LIN Break Detection Flag**

```c
void LL_USART_ClearFlag_LBD(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ICR.LBDCF]] (`ICR` `LBDCF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
