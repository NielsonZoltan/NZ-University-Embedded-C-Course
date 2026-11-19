---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 2ea865edfd7e
---
# LL_LPUART_GetRXPinLevel

**Retrieve RX pin active level logic configuration**

```c
uint32_t LL_LPUART_GetRXPinLevel(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR2.RXINV]] (`CR2` `RXINV`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
