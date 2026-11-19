---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 7c241ca84d6f
---
# LL_LPUART_GetNodeAddressLen

**Return Length of Node Address used in Address Detection mode (7-bit or 4-bit)**

```c
uint32_t LL_LPUART_GetNodeAddressLen(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR2.ADDM7]] (`CR2` `ADDM7`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
