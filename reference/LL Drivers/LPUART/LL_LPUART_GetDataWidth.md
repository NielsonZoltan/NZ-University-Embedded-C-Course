---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: e53290a88d07
---
# LL_LPUART_GetDataWidth

**Return Word length (i.e. nb of data bits, excluding start and stop bits)**

```c
uint32_t LL_LPUART_GetDataWidth(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `M`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
