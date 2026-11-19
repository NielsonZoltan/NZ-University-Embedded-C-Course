---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: a4474a615c89
---
# LL_LPUART_EnableIT_RXNE

**Enable RX Not Empty Interrupt**

```c
void LL_LPUART_EnableIT_RXNE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.RXNEIE]] (`CR1` `RXNEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
