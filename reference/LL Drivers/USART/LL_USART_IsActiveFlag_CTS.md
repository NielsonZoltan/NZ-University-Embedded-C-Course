---
tags: [reference, function, ll, module-usart]
status: stub
gen: c8bb64b0fdae
---
# LL_USART_IsActiveFlag_CTS

**Check if the USART CTS Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_CTS(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_UART_HWFLOW_INSTANCE(USARTx) can be used to check whether or not Hardware Flow control feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ISR.CTS]] (`ISR` `CTS`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
