---
tags: [reference, function, ll, module-usart]
status: stub
gen: 64b93bc0f74c
---
# LL_USART_Disable

**USART Disable (all USART prescalers and outputs are disabled)**

```c
void LL_USART_Disable(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- When USART is disabled, USART prescalers and outputs are stopped immediately, and current operations are discarded. The configuration of the USART is kept, but all the status flags, in the USARTx_ISR are set to their default values.

## Registers it touches
- [[USART1_CR1.UE]] (`CR1` `UE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
