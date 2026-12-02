---
tags: [reference, function, ll, module-usart]
status: stub
gen: 2e15c656d465
---
# LL_USART_ConfigSyncMode

**Perform basic configuration of USART for enabling use in Synchronous Mode**

```c
void LL_USART_ConfigSyncMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- In Synchronous mode, the following bits must be kept cleared: - LINEN bit in the USART_CR2 register, - SCEN bit in the USART_CR3 register, - IREN bit in the USART_CR3 register, - HDSEL bit in the USART_CR3 register. This function also sets the USART in Synchronous mode.
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.
- Call of this function is equivalent to following function call sequence : - Clear LINEN in CR2 using @ref LL_USART_DisableLIN() function - Clear IREN in CR3 using @ref LL_USART_DisableIrda() function - Clear SCEN in CR3 using @ref LL_USART_DisableSmartcard() function - Clear HDSEL in CR3 using @ref LL_USART_DisableHalfDuplex() function - Set CLKEN in CR2 using @ref LL_USART_EnableSCLKOutput() function
- Other remaining configurations items related to Synchronous Mode (as Baud Rate, Word length, Parity, Clock Polarity, ...) should be set using dedicated functions

## Registers it touches
- [[USART1_CR3.HDSEL]] (`CR3` `HDSEL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
