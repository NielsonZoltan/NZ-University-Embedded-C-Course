---
tags: [reference, function, ll, module-usart]
status: stub
gen: 59827d3ee067
---
# LL_USART_GetClockPolarity

**Return polarity of the clock output on the SCLK pin in synchronous mode**

```c
uint32_t LL_USART_GetClockPolarity(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.CPOL]] (`CR2` `CPOL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
