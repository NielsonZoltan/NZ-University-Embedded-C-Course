---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 11210b450498
---
# LL_LPUART_GetParity

**Return Parity configuration (enabled/disabled and parity mode if enabled)**

```c
uint32_t LL_LPUART_GetParity(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR1.PCE]] (`CR1` `PCE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
