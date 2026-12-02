---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0759302cc148
---
# LL_USART_ConfigLINMode

**Perform basic configuration of USART for enabling use in LIN Mode**

```c
void LL_USART_ConfigLINMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- In LIN mode, the following bits must be kept cleared: - STOP and CLKEN bits in the USART_CR2 register, - SCEN bit in the USART_CR3 register, - IREN bit in the USART_CR3 register, - HDSEL bit in the USART_CR3 register. This function also set the UART/USART in LIN mode.
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.
- Call of this function is equivalent to following function call sequence : - Clear CLKEN in CR2 using @ref LL_USART_DisableSCLKOutput() function - Clear STOP in CR2 using @ref LL_USART_SetStopBitsLength() function - Clear SCEN in CR3 using @ref LL_USART_DisableSmartcard() function - Clear IREN in CR3 using @ref LL_USART_DisableIrda() function - Clear HDSEL in CR3 using @ref LL_USART_DisableHalfDuplex() function - Set LINEN in CR2 using @ref LL_USART_EnableLIN() function
- Other remaining configurations items related to LIN Mode (as Baud Rate, Word length, LIN Break Detection Length, ...) should be set using dedicated functions

## Registers it touches
- [[USART1_CR3.HDSEL]] (`CR3` `HDSEL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
