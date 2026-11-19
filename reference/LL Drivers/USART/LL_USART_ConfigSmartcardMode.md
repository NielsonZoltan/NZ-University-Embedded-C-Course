---
tags: [reference, function, ll, module-usart]
status: stub
gen: c2744e59fbea
---
# LL_USART_ConfigSmartcardMode

**Perform basic configuration of USART for enabling use in Smartcard Mode**

```c
void LL_USART_ConfigSmartcardMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- In Smartcard mode, the following bits must be kept cleared: - LINEN bit in the USART_CR2 register, - IREN bit in the USART_CR3 register, - HDSEL bit in the USART_CR3 register. This function also configures Stop bits to 1.5 bits and sets the USART in Smartcard mode (SCEN bit). Clock Output is also enabled (CLKEN).
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.
- Call of this function is equivalent to following function call sequence : - Clear LINEN in CR2 using @ref LL_USART_DisableLIN() function - Clear IREN in CR3 using @ref LL_USART_DisableIrda() function - Clear HDSEL in CR3 using @ref LL_USART_DisableHalfDuplex() function - Configure STOP in CR2 using @ref LL_USART_SetStopBitsLength() function - Set CLKEN in CR2 using @ref LL_USART_EnableSCLKOutput() function - Set SCEN in CR3 using @ref LL_USART_EnableSmartcard() function
- Other remaining configurations items related to Smartcard Mode (as Baud Rate, Word length, Parity, ...) should be set using dedicated functions

## Registers it touches
- [[USART1_CR3.SCEN]] (`CR3` `SCEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
