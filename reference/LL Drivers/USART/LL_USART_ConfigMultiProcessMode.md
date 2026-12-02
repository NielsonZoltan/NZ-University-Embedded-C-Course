---
tags: [reference, function, ll, module-usart]
status: stub
gen: 79af5087734b
---
# LL_USART_ConfigMultiProcessMode

**Perform basic configuration of USART for enabling use in Multi processor Mode (several USARTs connected in a network, one of the USARTs can be the master, its TX output connected to the RX inputs of the other slaves USARTs).**

```c
void LL_USART_ConfigMultiProcessMode(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- In MultiProcessor mode, the following bits must be kept cleared: - LINEN bit in the USART_CR2 register, - CLKEN bit in the USART_CR2 register, - SCEN bit in the USART_CR3 register, - IREN bit in the USART_CR3 register, - HDSEL bit in the USART_CR3 register.
- Call of this function is equivalent to following function call sequence : - Clear LINEN in CR2 using @ref LL_USART_DisableLIN() function - Clear CLKEN in CR2 using @ref LL_USART_DisableSCLKOutput() function - Clear SCEN in CR3 using @ref LL_USART_DisableSmartcard() function - Clear IREN in CR3 using @ref LL_USART_DisableIrda() function - Clear HDSEL in CR3 using @ref LL_USART_DisableHalfDuplex() function
- Other remaining configurations items related to Multi processor Mode (as Baud Rate, Wake Up Method, Node address, ...) should be set using dedicated functions

## Registers it touches
- [[USART1_CR3.IREN]] (`CR3` `IREN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
