---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 527bb8548a64
---
# LL_LPUART_GetWKUPType

**Return event type for Wake UP Interrupt Flag (WUS[1:0] bits)**

```c
uint32_t LL_LPUART_GetWKUPType(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR3.WUS]] (`CR3` `WUS`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
