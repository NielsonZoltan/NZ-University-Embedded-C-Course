---
tags: [reference, function, ll, module-usart]
status: stub
gen: 25c3d6092ca1
---
# LL_USART_Init

**Initialize USART registers according to the specified parameters in USART_InitStruct.**

```c
ErrorStatus LL_USART_Init(USART_TypeDef *USARTx, const LL_USART_InitTypeDef *USART_InitStruct);
```

## Parameters
- `USARTx`: USART Instance
- `USART_InitStruct`: pointer to a LL_USART_InitTypeDef structure that contains the configuration information for the specified USART peripheral.

## Returns
An ErrorStatus enumeration value: - SUCCESS: USART registers are initialized according to USART_InitStruct content - ERROR: Problem occurred during USART Registers initialization

## Notes from ST
- As some bits in USART configuration registers can only be written when the USART is disabled (USART_CR1_UE bit =0), USART Peripheral should be in disabled state prior calling this function. Otherwise, ERROR result will be returned.
- Baud rate value stored in USART_InitStruct BaudRate field, should be valid (different from 0).

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.c`
