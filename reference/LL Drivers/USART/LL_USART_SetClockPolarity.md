---
tags: [reference, function, ll, module-usart]
status: stub
gen: df481a843112
---
# LL_USART_SetClockPolarity

**Select the polarity of the clock output on the SCLK pin in synchronous mode**

```c
void LL_USART_SetClockPolarity(USART_TypeDef *USARTx, uint32_t ClockPolarity);
```

## Parameters
- `USARTx`: USART Instance
- `ClockPolarity`: This parameter can be one of the following values: LL_USART_POLARITY_LOW LL_USART_POLARITY_HIGH

## Returns
None

## Notes from ST
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.CPOL]] (`CR2` `CPOL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
