---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0cd5699f2460
---
# LL_USART_IsEnabledIT_LBD

**Check if the USART LIN Break Detection Interrupt is enabled or disabled.**

```c
uint32_t LL_USART_IsEnabledIT_LBD(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LBDIE]] (`CR2` `LBDIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
