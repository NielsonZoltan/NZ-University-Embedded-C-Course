---
tags: [reference, function, ll, module-usart]
status: stub
gen: 559b959dece8
---
# LL_USART_ConfigHalfDuplexMode

**Perform basic configuration of USART for enabling use in Half Duplex Mode**

```c
void LL_USART_ConfigHalfDuplexMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- In Half Duplex mode, the following bits must be kept cleared: - LINEN bit in the USART_CR2 register, - CLKEN bit in the USART_CR2 register, - SCEN bit in the USART_CR3 register, - IREN bit in the USART_CR3 register, This function also sets the UART/USART in Half Duplex mode.
- Macro IS_UART_HALFDUPLEX_INSTANCE(USARTx) can be used to check whether or not Half-Duplex mode is supported by the USARTx instance.
- Call of this function is equivalent to following function call sequence : - Clear LINEN in CR2 using @ref LL_USART_DisableLIN() function - Clear CLKEN in CR2 using @ref LL_USART_DisableSCLKOutput() function - Clear SCEN in CR3 using @ref LL_USART_DisableSmartcard() function - Clear IREN in CR3 using @ref LL_USART_DisableIrda() function - Set HDSEL in CR3 using @ref LL_USART_EnableHalfDuplex() function
- Other remaining configurations items related to Half Duplex Mode (as Baud Rate, Word length, Parity, ...) should be set using dedicated functions

## Registers it touches
- [[USART1_CR3.IREN]] (`CR3` `IREN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
