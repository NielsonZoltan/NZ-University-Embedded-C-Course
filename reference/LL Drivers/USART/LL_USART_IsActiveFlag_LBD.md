---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0b4d2d6f7323
---
# LL_USART_IsActiveFlag_LBD

**Check if the USART LIN Break Detection Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_LBD(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ISR.LBDF]] (`ISR` `LBDF`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
