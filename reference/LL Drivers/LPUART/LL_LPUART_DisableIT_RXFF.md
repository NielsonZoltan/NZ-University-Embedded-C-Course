---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 54907edb7330
---
# LL_LPUART_DisableIT_RXFF

**Disable RX FIFO Full Interrupt**

```c
void LL_LPUART_DisableIT_RXFF(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `RXFFIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
