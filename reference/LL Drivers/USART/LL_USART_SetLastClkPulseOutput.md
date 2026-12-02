---
tags: [reference, function, ll, module-usart]
status: stub
gen: 6239631bd20b
---
# LL_USART_SetLastClkPulseOutput

**Configure if Clock pulse of the last data bit is output to the SCLK pin or not**

```c
void LL_USART_SetLastClkPulseOutput(USART_TypeDef *USARTx, uint32_t LastBitClockPulse);
```

## Parameters
- `USARTx`: USART Instance
- `LastBitClockPulse`: This parameter can be one of the following values: LL_USART_LASTCLKPULSE_NO_OUTPUT LL_USART_LASTCLKPULSE_OUTPUT

## Returns
None

## Notes from ST
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LBCL]] (`CR2` `LBCL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
