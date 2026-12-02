---
tags: [reference, function, ll, module-usart]
status: stub
gen: 1888dac0ecf0
---
# LL_USART_GetDEAssertionTime

**Return DEAT (Driver Enable Assertion Time)**

```c
uint32_t LL_USART_GetDEAssertionTime(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Time value expressed on 5 bits ([4:0] bits) : Value between Min_Data=0 and Max_Data=31

## Notes from ST
- Macro IS_UART_DRIVER_ENABLE_INSTANCE(USARTx) can be used to check whether or not Driver Enable feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1]] (`CR1` `DEAT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
