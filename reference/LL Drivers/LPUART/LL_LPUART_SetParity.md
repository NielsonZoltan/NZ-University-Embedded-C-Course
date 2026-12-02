---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: b2130eec55ea
---
# LL_LPUART_SetParity

**Configure Parity (enabled/disabled and parity mode if enabled)**

```c
void LL_LPUART_SetParity(USART_TypeDef *LPUARTx, uint32_t Parity);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Parity`: This parameter can be one of the following values: LL_LPUART_PARITY_NONE LL_LPUART_PARITY_EVEN LL_LPUART_PARITY_ODD

## Returns
None

## Notes from ST
- This function selects if hardware parity control (generation and detection) is enabled or disabled. When the parity control is enabled (Odd or Even), computed parity bit is inserted at the MSB position (depending on data width) and parity is checked on the received data.

## Registers it touches
- [[LPUART1_CR1.PCE]] (`CR1` `PCE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
