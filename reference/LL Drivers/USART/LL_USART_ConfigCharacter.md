---
tags: [reference, function, ll, module-usart]
status: stub
gen: a93c3f1769c9
---
# LL_USART_ConfigCharacter

**Configure Character frame format (Datawidth, Parity control, Stop Bits)**

```c
void LL_USART_ConfigCharacter(USART_TypeDef *USARTx, uint32_t DataWidth, uint32_t Parity, uint32_t StopBits);
```

## Parameters
- `USARTx`: USART Instance
- `DataWidth`: This parameter can be one of the following values: LL_USART_DATAWIDTH_7B LL_USART_DATAWIDTH_8B LL_USART_DATAWIDTH_9B
- `Parity`: This parameter can be one of the following values: LL_USART_PARITY_NONE LL_USART_PARITY_EVEN LL_USART_PARITY_ODD
- `StopBits`: This parameter can be one of the following values: LL_USART_STOPBITS_0_5 LL_USART_STOPBITS_1 LL_USART_STOPBITS_1_5 LL_USART_STOPBITS_2

## Returns
None

## Notes from ST
- Call of this function is equivalent to following function call sequence : - Data Width configuration using @ref LL_USART_SetDataWidth() function - Parity Control and mode configuration using @ref LL_USART_SetParity() function - Stop bits configuration using @ref LL_USART_SetStopBitsLength() function

## Registers it touches
- [[USART1_CR2.STOP]] (`CR2` `STOP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
