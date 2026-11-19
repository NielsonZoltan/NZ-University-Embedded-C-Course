---
tags: [reference, function, ll, module-usart]
status: stub
gen: fc160d5244d3
---
# LL_USART_ClockInit

**Initialize USART Clock related settings according to the specified parameters in the USART_ClockInitStruct.**

```c
ErrorStatus LL_USART_ClockInit(USART_TypeDef *USARTx, const LL_USART_ClockInitTypeDef *USART_ClockInitStruct);
```

## Parameters
- `USARTx`: USART Instance
- `USART_ClockInitStruct`: pointer to a @ref LL_USART_ClockInitTypeDef structure that contains the Clock configuration information for the specified USART peripheral.

## Returns
An ErrorStatus enumeration value: - SUCCESS: USART registers related to Clock settings are initialized according to USART_ClockInitStruct content - ERROR: Problem occurred during USART Registers initialization

## Notes from ST
- As some bits in USART configuration registers can only be written when the USART is disabled (USART_CR1_UE bit =0), USART Peripheral should be in disabled state prior calling this function. Otherwise, ERROR result will be returned.

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.c`
