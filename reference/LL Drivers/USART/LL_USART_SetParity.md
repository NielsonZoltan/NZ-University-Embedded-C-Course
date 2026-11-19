---
tags: [reference, function, ll, module-usart]
status: stub
gen: 34570ba6472e
---
# LL_USART_SetParity

**Configure Parity (enabled/disabled and parity mode if enabled).**

```c
void LL_USART_SetParity(USART_TypeDef *USARTx, uint32_t Parity);
```

## Parameters
- `USARTx`: USART Instance
- `Parity`: This parameter can be one of the following values: LL_USART_PARITY_NONE LL_USART_PARITY_EVEN LL_USART_PARITY_ODD

## Returns
None

## Notes from ST
- This function selects if hardware parity control (generation and detection) is enabled or disabled. When the parity control is enabled (Odd or Even), computed parity bit is inserted at the MSB position (9th or 8th bit depending on data width) and parity is checked on the received data.

## Registers it touches
- [[USART1_CR1.PCE]] (`CR1` `PCE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
