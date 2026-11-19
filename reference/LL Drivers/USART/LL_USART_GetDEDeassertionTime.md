---
tags: [reference, function, ll, module-usart]
status: stub
gen: fa2f744c3c87
---
# LL_USART_GetDEDeassertionTime

**Return DEDT (Driver Enable De-Assertion Time)**

```c
uint32_t LL_USART_GetDEDeassertionTime(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Time value expressed on 5 bits ([4:0] bits) : Value between Min_Data=0 and Max_Data=31

## Notes from ST
- Macro IS_UART_DRIVER_ENABLE_INSTANCE(USARTx) can be used to check whether or not Driver Enable feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1]] (`CR1` `DEDT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
