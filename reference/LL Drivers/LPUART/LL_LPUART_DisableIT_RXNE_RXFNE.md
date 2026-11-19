---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: cf21d3373766
---
# LL_LPUART_DisableIT_RXNE_RXFNE

**Disable RX Not Empty and RX FIFO Not Empty Interrupt**

```c
void LL_LPUART_DisableIT_RXNE_RXFNE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `RXNEIE_RXFNEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
