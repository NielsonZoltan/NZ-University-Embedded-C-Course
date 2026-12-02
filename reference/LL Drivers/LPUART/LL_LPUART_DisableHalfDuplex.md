---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 9afcd57db328
---
# LL_LPUART_DisableHalfDuplex

**Disable Single Wire Half-Duplex mode**

```c
void LL_LPUART_DisableHalfDuplex(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.HDSEL]] (`CR3` `HDSEL`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
