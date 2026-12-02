---
tags: [reference, function, ll, module-usart]
status: stub
gen: 3f2f604ec541
---
# LL_USART_ConfigClock

**Configure Clock signal format (Phase Polarity and choice about output of last bit clock pulse)**

```c
void LL_USART_ConfigClock(USART_TypeDef *USARTx, uint32_t Phase, uint32_t Polarity, uint32_t LBCPOutput);
```

## Parameters
- `USARTx`: USART Instance
- `Phase`: This parameter can be one of the following values: LL_USART_PHASE_1EDGE LL_USART_PHASE_2EDGE
- `Polarity`: This parameter can be one of the following values: LL_USART_POLARITY_LOW LL_USART_POLARITY_HIGH
- `LBCPOutput`: This parameter can be one of the following values: LL_USART_LASTCLKPULSE_NO_OUTPUT LL_USART_LASTCLKPULSE_OUTPUT

## Returns
None

## Notes from ST
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.
- Call of this function is equivalent to following function call sequence : - Clock Phase configuration using @ref LL_USART_SetClockPhase() function - Clock Polarity configuration using @ref LL_USART_SetClockPolarity() function - Output of Last bit Clock pulse configuration using @ref LL_USART_SetLastClkPulseOutput() function

## Registers it touches
- [[USART1_CR2.LBCL]] (`CR2` `LBCL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
