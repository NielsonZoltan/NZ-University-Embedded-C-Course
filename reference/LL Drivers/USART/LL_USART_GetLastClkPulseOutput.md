---
tags: [reference, function, ll, module-usart]
status: stub
gen: d3aebd5ed1c2
---
# LL_USART_GetLastClkPulseOutput

**Retrieve Clock pulse of the last data bit output configuration (Last bit Clock pulse output to the SCLK pin or not)**

```c
uint32_t LL_USART_GetLastClkPulseOutput(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LBCL]] (`CR2` `LBCL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
