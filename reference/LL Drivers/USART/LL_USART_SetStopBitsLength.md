---
tags: [reference, function, ll, module-usart]
status: stub
gen: d5272fa5fc72
---
# LL_USART_SetStopBitsLength

**Set the length of the stop bits**

```c
void LL_USART_SetStopBitsLength(USART_TypeDef *USARTx, uint32_t StopBits);
```

## Parameters
- `USARTx`: USART Instance
- `StopBits`: This parameter can be one of the following values: LL_USART_STOPBITS_0_5 LL_USART_STOPBITS_1 LL_USART_STOPBITS_1_5 LL_USART_STOPBITS_2

## Returns
None

## Registers it touches
- [[USART1_CR2.STOP]] (`CR2` `STOP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
