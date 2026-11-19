---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 6fac6367f0af
---
# LL_LPUART_Init

**Initialize LPUART registers according to the specified parameters in LPUART_InitStruct.**

```c
ErrorStatus LL_LPUART_Init(USART_TypeDef *LPUARTx, const LL_LPUART_InitTypeDef *LPUART_InitStruct);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `LPUART_InitStruct`: pointer to a @ref LL_LPUART_InitTypeDef structure that contains the configuration information for the specified LPUART peripheral.

## Returns
An ErrorStatus enumeration value: - SUCCESS: LPUART registers are initialized according to LPUART_InitStruct content - ERROR: Problem occurred during LPUART Registers initialization

## Notes from ST
- As some bits in LPUART configuration registers can only be written when the LPUART is disabled (USART_CR1_UE bit =0), LPUART Peripheral should be in disabled state prior calling this function. Otherwise, ERROR result will be returned.
- Baud rate value stored in LPUART_InitStruct BaudRate field, should be valid (different from 0).

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.c`
