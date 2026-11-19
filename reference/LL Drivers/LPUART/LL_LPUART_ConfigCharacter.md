---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 2b6c591c2b27
---
# LL_LPUART_ConfigCharacter

**Configure Character frame format (Datawidth, Parity control, Stop Bits)**

```c
void LL_LPUART_ConfigCharacter(USART_TypeDef *LPUARTx, uint32_t DataWidth, uint32_t Parity, uint32_t StopBits);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `DataWidth`: This parameter can be one of the following values: LL_LPUART_DATAWIDTH_7B LL_LPUART_DATAWIDTH_8B LL_LPUART_DATAWIDTH_9B
- `Parity`: This parameter can be one of the following values: LL_LPUART_PARITY_NONE LL_LPUART_PARITY_EVEN LL_LPUART_PARITY_ODD
- `StopBits`: This parameter can be one of the following values: LL_LPUART_STOPBITS_1 LL_LPUART_STOPBITS_2

## Returns
None

## Notes from ST
- Call of this function is equivalent to following function call sequence : - Data Width configuration using @ref LL_LPUART_SetDataWidth() function - Parity Control and mode configuration using @ref LL_LPUART_SetParity() function - Stop bits configuration using @ref LL_LPUART_SetStopBitsLength() function

## Registers it touches
- [[LPUART1_CR2.STOP]] (`CR2` `STOP`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
