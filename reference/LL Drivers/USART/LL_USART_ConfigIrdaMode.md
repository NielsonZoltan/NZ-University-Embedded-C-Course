---
tags: [reference, function, ll, module-usart]
status: stub
gen: 88025f956cca
---
# LL_USART_ConfigIrdaMode

**Perform basic configuration of USART for enabling use in Irda Mode**

```c
void LL_USART_ConfigIrdaMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- In IRDA mode, the following bits must be kept cleared: - LINEN bit in the USART_CR2 register, - STOP and CLKEN bits in the USART_CR2 register, - SCEN bit in the USART_CR3 register, - HDSEL bit in the USART_CR3 register. This function also sets the UART/USART in IRDA mode (IREN bit).
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.
- Call of this function is equivalent to following function call sequence : - Clear LINEN in CR2 using @ref LL_USART_DisableLIN() function - Clear CLKEN in CR2 using @ref LL_USART_DisableSCLKOutput() function - Clear SCEN in CR3 using @ref LL_USART_DisableSmartcard() function - Clear HDSEL in CR3 using @ref LL_USART_DisableHalfDuplex() function - Configure STOP in CR2 using @ref LL_USART_SetStopBitsLength() function - Set IREN in CR3 using @ref LL_USART_EnableIrda() function
- Other remaining configurations items related to Irda Mode (as Baud Rate, Word length, Power mode, ...) should be set using dedicated functions

## Registers it touches
- [[USART1_CR3.IREN]] (`CR3` `IREN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
