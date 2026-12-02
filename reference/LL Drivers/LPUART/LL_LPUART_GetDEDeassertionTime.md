---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 98c80f52c06f
---
# LL_LPUART_GetDEDeassertionTime

**Return DEDT (Driver Enable De-Assertion Time)**

```c
uint32_t LL_LPUART_GetDEDeassertionTime(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Time value expressed on 5 bits ([4:0] bits) : c

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `DEDT`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
