---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 191d539e9bb2
---
# LL_LPUART_EnableIT_TC

**Enable Transmission Complete Interrupt**

```c
void LL_LPUART_EnableIT_TC(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.TCIE]] (`CR1` `TCIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
